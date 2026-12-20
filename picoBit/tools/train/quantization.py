"""picoBit weight-only, symmetric per-output-neuron post-training quantization.

The original FP32 checkpoint is never modified. Quantized headers use an
int32 FC1 accumulator, FP32 scales/biases and FP32 hidden activations.
"""
from __future__ import annotations
import numpy as np

EXPORT_VERSION = '0.1.44'
MODES = ('fp32', 'int16', 'int8', 'int4', 'bit')
BITS = {'int16': 16, 'int8': 8, 'int4': 4, 'bit': 1}
LAYER_KEYS = ('w1', 'w2', 'outw')


def quantize_layer(weights, mode):
    """Return logical signed codes, per-row scales and actual packed storage."""
    if mode not in BITS:
        raise ValueError('Unknown integer quantization: ' + str(mode))
    w = np.asarray(weights, dtype=np.float32)
    if w.ndim == 1:
        w = w.reshape(1, -1)
    if w.ndim != 2 or min(w.shape) < 1 or not np.all(np.isfinite(w)):
        raise ValueError('Invalid weight matrix')
    if mode == 'bit':
        # Optimal L2 scalar for fixed signs, not a trained binary neural net.
        scale = np.mean(np.abs(w), axis=1, dtype=np.float64).astype(np.float32)
        q = np.where(w >= 0, 1, -1).astype(np.int8)
        packed = np.packbits((q > 0).astype(np.uint8), axis=1, bitorder='little')
    else:
        qmax = (1 << (BITS[mode] - 1)) - 1
        scale = (np.max(np.abs(w), axis=1).astype(np.float64) / qmax).astype(np.float32)
        # Entirely zero rows remain exactly zero; protect very small subnormal scales.
        zero = np.max(np.abs(w), axis=1) == 0
        scale[zero] = 1.0
        scale[(~zero) & (scale == 0)] = np.nextafter(np.float32(0), np.float32(1))
        q = np.clip(np.rint(w.astype(np.float64) / scale[:, None]), -qmax, qmax)
        q = q.astype(np.int16 if mode == 'int16' else np.int8)
        if mode == 'int4':
            nibbles = (q.astype(np.int16) & 15).astype(np.uint8)
            if w.shape[1] % 2:
                nibbles = np.pad(nibbles, ((0, 0), (0, 1)))
            packed = nibbles[:, 0::2] | (nibbles[:, 1::2] << 4)
        else:
            packed = q.copy()
    if not np.all(np.isfinite(scale)):
        raise ValueError('Nonfinite quantization scale')
    return {'q': q, 'scale': scale, 'packed': packed, 'columns': w.shape[1]}


def unpack_layer(packed, columns, mode):
    """Decode the serialized bytes exactly as the generated C header does."""
    if mode == 'bit':
        bits = np.unpackbits(packed, axis=1, count=columns, bitorder='little')
        return (2 * bits.astype(np.int8) - 1).astype(np.int8)
    if mode == 'int4':
        nibbles = np.empty((packed.shape[0], packed.shape[1] * 2), dtype=np.int8)
        nibbles[:, 0::2] = packed & 15
        nibbles[:, 1::2] = packed >> 4
        return np.where(nibbles[:, :columns] >= 8, nibbles[:, :columns] - 16,
                        nibbles[:, :columns]).astype(np.int8)
    return np.asarray(packed, dtype=np.int16 if mode == 'int16' else np.int8)


def quantize_params(p, mode):
    layers = {name: quantize_layer(p[name], mode) for name in LAYER_KEYS}
    # Verify actual packing independently; Python inference reads the packed data.
    for layer in layers.values():
        if not np.array_equal(layer['q'], unpack_layer(layer['packed'], layer['columns'], mode)):
            raise RuntimeError('Weight packing roundtrip mismatch')
    return dict(mode=mode, layers=layers)


def infer_quantized(x, p, quant):
    x = np.asarray(x, dtype=np.float32)
    if x.ndim == 1:
        x = x[None, :]
    if x.ndim != 2 or x.shape[1] != quant['layers']['w1']['columns'] or not np.all((x == 0) | (x == 1)):
        raise ValueError('Quantized FC1 requires binary features')
    layers = quant['layers']
    def q(name):
        z = layers[name]
        return unpack_layer(z['packed'], z['columns'], quant['mode'])
    def s(name): return layers[name]['scale']
    # int32 sum remains safe even with all 781 input features active:
    # 781 * 32767 < INT32_MAX. No incremental floating point drift.
    acc = x.astype(np.int32) @ q('w1').astype(np.int32).T
    a1 = np.clip(acc.astype(np.float32) * s('w1') + p['b1'], 0, 1)
    a2 = np.clip((a1 @ q('w2').astype(np.float32).T) * s('w2') + p['b2'], 0, 1)
    return ((a2 @ q('outw').astype(np.float32).T).reshape(-1) *
            s('outw')[0] + np.float32(p['outbias'])).astype(np.float32)


def storage_info(p, quant=None):
    n = (sum(np.asarray(p[name]).size for name in LAYER_KEYS) if quant is None else
         sum(z['packed'].shape[0]*z['columns'] for z in quant['layers'].values()))
    payload = n*4 if quant is None else sum(z['packed'].nbytes for z in quant['layers'].values())
    scales = 0 if quant is None else sum(z['scale'].nbytes for z in quant['layers'].values())
    bias = (np.asarray(p['b1']).size + np.asarray(p['b2']).size + 1)*4
    return dict(weight_count=int(n), weight_payload_bytes=int(payload),
                scale_bytes=int(scales), bias_bytes=int(bias), calibration_bytes=24,
                total_parameter_bytes=int(payload+scales+bias+24),
                weight_payload_reduction=float(1-payload/(n*4)))


def c_float(v):
    s = format(float(np.float32(v)), '.9g')
    if '.' not in s and 'e' not in s:
        s += '.0'
    return s+'f'


def c_array(name, a, ctype, formatter):
    a = np.asarray(a)
    if a.ndim == 2:
        lines = ['    {' + ', '.join(formatter(v) for v in row) + '},' for row in a]
        return f'static const {ctype} {name}[{a.shape[0]}][{a.shape[1]}] = {{\n' + '\n'.join(lines) + '\n};'
    lines = ['    ' + ', '.join(formatter(v) for v in a[i:i+16]) + ',' for i in range(0, len(a), 16)]
    return f'static const {ctype} {name}[{len(a)}] = {{\n' + '\n'.join(lines) + '\n};'


def generate_quantized_header(p, quant):
    mode = quant['mode']
    bits = BITS[mode]
    ctype = {'int16': 'int16_t', 'int8': 'int8_t', 'int4': 'uint8_t', 'bit': 'uint8_t'}[mode]
    code = [f'/* picoBit NNUE {mode.upper()} weight-only v{EXPORT_VERSION}: BN folded; FP32 activations. */',
            '#ifndef PICOBIT_RESIDUAL_NNUE_QUANTIZED_V1_H', '#define PICOBIT_RESIDUAL_NNUE_QUANTIZED_V1_H',
            '#include <stddef.h>', '#include <stdint.h>',
            '#define PB_INPUT 781', '#define PB_HIDDEN 64', f'#define PB_WEIGHT_BITS {bits}',
            'typedef int32_t pb_acc_t;',
            f'static const double pb_alpha = {p["alpha"]:.17g};',
            f'static const double pb_beta = {p["beta"]:.17g};',
            f'static const double pb_clip_cp = {p["clip"]:.17g};',
            f'static const float pb_outbias = {c_float(p["outbias"])};']
    for name in ('b1', 'b2'):
        code.append(c_array('pb_'+name, p[name], 'float', c_float))
    for name in LAYER_KEYS:
        layer = quant['layers'][name]
        packed = layer['packed'][0] if name == 'outw' else layer['packed']
        code.append(c_array('pb_'+name, packed, ctype, lambda v: str(int(v))))
        code.append(c_array('pb_scale_'+name, layer['scale'], 'float', c_float))
    if mode == 'int4':
        decode = 'unsigned v=(row[i>>1] >> ((i&1u)*4u)) & 15u; return v>=8u ? (int32_t)v-16 : (int32_t)v;'
    elif mode == 'bit':
        decode = 'return ((row[i>>3] >> (i&7u)) & 1u) ? 1 : -1;'
    else:
        decode = 'return (int32_t)row[i];'
    code.append(f'static inline int32_t pb_decode(const {ctype} *row,unsigned i){{ {decode} }}')
    code.append(r'''
/* Accumulator stores unscaled integer FC1 sums, indexed by output neuron.
 * Caller supplies each active feature once and valid incremental changes.
 * Bias and per-neuron scale are applied only when evaluating.
 */
static inline void pb_fc1_init(pb_acc_t acc[PB_HIDDEN],const uint16_t *active,size_t count){
    for(unsigned j=0;j<PB_HIDDEN;j++)acc[j]=0;
    for(size_t k=0;k<count;k++){
        unsigned i=active[k]; if(i>=PB_INPUT)continue;
        for(unsigned j=0;j<PB_HIDDEN;j++)acc[j]+=pb_decode(pb_w1[j],i);
    }
}
static inline void pb_fc1_delta(pb_acc_t acc[PB_HIDDEN],uint16_t feature,int delta){
    if(feature>=PB_INPUT||(delta!=1&&delta!=-1))return;
    for(unsigned j=0;j<PB_HIDDEN;j++)acc[j]+=delta*pb_decode(pb_w1[j],feature);
}
static inline float pb_cliprelu(float x){return x<0.0f?0.0f:(x>1.0f?1.0f:x);}
static inline float pb_residual_from_acc(const pb_acc_t acc[PB_HIDDEN]){
    float a1[PB_HIDDEN],a2[PB_HIDDEN];
    for(unsigned i=0;i<PB_HIDDEN;i++)a1[i]=pb_cliprelu((float)acc[i]*pb_scale_w1[i]+pb_b1[i]);
    for(unsigned j=0;j<PB_HIDDEN;j++){
        float sum=0.0f;
        for(unsigned i=0;i<PB_HIDDEN;i++)sum+=(float)pb_decode(pb_w2[j],i)*a1[i];
        a2[j]=pb_cliprelu(sum*pb_scale_w2[j]+pb_b2[j]);
    }
    float out=0.0f;
    for(unsigned i=0;i<PB_HIDDEN;i++)out+=(float)pb_decode(pb_outw,i)*a2[i];
    return out*pb_scale_outw[0]+pb_outbias;
}
static inline double pb_calibrated_sargon(double s){
    double y=pb_alpha*s+pb_beta;
    if(y>pb_clip_cp)y=pb_clip_cp;
    if(y<-pb_clip_cp)y=-pb_clip_cp;
    return y;
}
static inline double pb_eval(double s,const pb_acc_t acc[PB_HIDDEN]){
    return pb_calibrated_sargon(s)+(double)pb_residual_from_acc(acc);
}
#endif
''')
    return '\n'.join(code)
