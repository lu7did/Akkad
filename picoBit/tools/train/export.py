"""Exportar una NNUE residual a C/C++: FP32 o pesos cuantizados INT16/INT8/INT4/BIT."""
from __future__ import annotations
import argparse
import json
import hashlib
import math
import os
import tempfile
from pathlib import Path
import chess
import numpy as np
from train import INPUT_DIM, VERSION, checkpoint_read, fen_to_features, predict_np, measures, evaluate_sargon
from quantization import (EXPORT_VERSION, MODES, BITS, quantize_params, infer_quantized,
                          generate_quantized_header, storage_info)


def _np(t):
    return t.detach().cpu().numpy().astype(np.float32, copy=True)


def _fold(weights, bn):
    factor = _np(bn.weight) / np.sqrt(_np(bn.running_var) + np.float32(bn.eps))
    return (_np(weights) * factor[:, None]).astype(np.float32), (
        _np(bn.bias) - factor * _np(bn.running_mean)).astype(np.float32)


def derive_params(model, ck):
    if ck.get('format') != 'picobit-residual-nnue-fp32-v1':
        raise ValueError('Se requiere checkpoint NNUE FP32 v1')
    w1, b1 = _fold(model.fc1.weight, model.bn1)
    w2, b2 = _fold(model.fc2.weight, model.bn2)
    return {'w1': w1, 'b1': b1, 'w2': w2, 'b2': b2,
            'outw': _np(model.fc_out.weight).reshape(-1),
            'outbias': float(_np(model.fc_out.bias)[0]),
            'alpha': float(ck['config']['alpha']),
            'beta': float(ck['config']['beta']),
            'clip': float(ck['config']['clip_cp'])}


def infer_fp32(x, p):
    x = np.asarray(x, dtype=np.float32)
    if x.ndim == 1:
        x = x[None, :]
    if x.shape[1] != INPUT_DIM:
        raise ValueError('Entrada incompatible: se esperan 781 features')
    a1 = np.clip(x @ p['w1'].T + p['b1'], 0, 1)
    a2 = np.clip(a1 @ p['w2'].T + p['b2'], 0, 1)
    return (a2 @ p['outw'] + np.float32(p['outbias'])).astype(np.float32)


def _f32(v):
    s = format(float(np.float32(v)), '.9g')
    if '.' not in s and 'e' not in s:
        s += '.0'
    return s + 'f'


def _array(name, arr):
    arr = np.asarray(arr, dtype=np.float32)
    if arr.ndim == 2:
        lines = ['    {' + ', '.join(_f32(v) for v in row) + '},' for row in arr]
        return f'static const float {name}[{arr.shape[0]}][{arr.shape[1]}] = {{\n' + '\n'.join(lines) + '\n};\n'
    lines = ['    ' + ', '.join(_f32(v) for v in arr[k:k+12]) + ',' for k in range(0, len(arr), 12)]
    return f'static const float {name}[{len(arr)}] = {{\n' + '\n'.join(lines) + '\n};\n'


def generate_header(p):
    text = [f'/* picoBit NNUE FP32 v{VERSION}: 781 -> 64 -> 64 -> 1; BN folded. */',
            '#ifndef PICOBIT_RESIDUAL_NNUE_FP32_V1_H',
            '#define PICOBIT_RESIDUAL_NNUE_FP32_V1_H',
            '#include <stddef.h>', '#include <stdint.h>',
            '#define PB_INPUT 781', '#define PB_HIDDEN 64', '#define PB_WEIGHT_BITS 32', 'typedef float pb_acc_t;',
            f'static const double pb_alpha = {p["alpha"]:.17g};',
            f'static const double pb_beta = {p["beta"]:.17g};',
            f'static const double pb_clip_cp = {p["clip"]:.17g};',
            f'static const float pb_outbias = {_f32(p["outbias"])};']
    for name in ('w1', 'b1', 'w2', 'b2', 'outw'):
        text.append(_array('pb_' + name, p[name]))
    text.append(r'''
/* FC1: accumulator initialization and sparse feature updates.
 * The engine supplies all feature changes (including state bits) itself. */
static inline void pb_fc1_init(float acc[PB_HIDDEN],const uint16_t *active,size_t count){
    for(unsigned j=0;j<PB_HIDDEN;j++)acc[j]=pb_b1[j];
    for(size_t k=0;k<count;k++){
        unsigned i=active[k]; if(i>=PB_INPUT)continue;
        for(unsigned j=0;j<PB_HIDDEN;j++)acc[j]+=pb_w1[j][i];
    }
}
static inline void pb_fc1_delta(float acc[PB_HIDDEN],uint16_t feature,int delta){
    if(feature>=PB_INPUT||(delta!=1&&delta!=-1))return;
    for(unsigned j=0;j<PB_HIDDEN;j++)acc[j]+=(float)delta*pb_w1[j][feature];
}
static inline float pb_cliprelu(float x){return x<0.0f?0.0f:(x>1.0f?1.0f:x);}
static inline float pb_residual_from_acc(const float acc[PB_HIDDEN]){
    float a1[PB_HIDDEN],a2[PB_HIDDEN];
    for(unsigned i=0;i<PB_HIDDEN;i++)a1[i]=pb_cliprelu(acc[i]);
    for(unsigned j=0;j<PB_HIDDEN;j++){
        float sum=pb_b2[j];
        for(unsigned i=0;i<PB_HIDDEN;i++)sum+=pb_w2[j][i]*a1[i];
        a2[j]=pb_cliprelu(sum);
    }
    float out=pb_outbias;
    for(unsigned i=0;i<PB_HIDDEN;i++)out+=pb_outw[i]*a2[i];
    return out;
}
static inline double pb_calibrated_sargon(double s){
    double y=pb_alpha*s+pb_beta;
    if(y>pb_clip_cp)y=pb_clip_cp;
    if(y<-pb_clip_cp)y=-pb_clip_cp;
    return y;
}
static inline double pb_eval(double s,const float acc[PB_HIDDEN]){
    return pb_calibrated_sargon(s)+(double)pb_residual_from_acc(acc);
}
#endif
''')
    return '\n'.join(text)


def error_stats(reference, got):
    ref=np.asarray(reference, dtype=np.float64)
    pred=np.asarray(got, dtype=np.float64)
    if ref.shape != pred.shape or ref.ndim != 1 or not len(ref):
        raise ValueError('Predicciones incompatibles')
    if not np.all(np.isfinite(ref)) or not np.all(np.isfinite(pred)):
        raise FloatingPointError('Predicciones no finitas; exportación abortada')
    error=np.abs(ref-pred)
    return {'max_abs_residual_cp': float(error.max()),
            'mae_residual_cp': float(error.mean()),
            'rmse_residual_cp': float(np.sqrt(np.mean(error**2))),
            'p95_abs_residual_cp': float(np.percentile(error,95))}


def sha256(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest() if hasattr(hashlib,'file_digest') else _sha256_stream(f)


def _sha256_stream(f):
    h=hashlib.sha256()
    for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()


def atomic_text(path,text):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix=path.name+'.',suffix='.part',dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf-8',newline='\n') as f:
            f.write(text); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)


def validation_inputs(args, ck):
    """Use the same held-out FEN and Stockfish labels as the original training."""
    if args.manifest:
        info=json.loads(Path(args.manifest).read_text(encoding='utf-8'))
        if info.get('format') != 'picobit-residual-nnue-fp32-manifest-v1':
            raise ValueError('Manifiesto no corresponde a NNUE FP32')
        for key in ('sargon_sha256','alpha','beta','clip_cp','input_dim','hidden'):
            if key in info and info[key] != ck['config'].get(key):
                raise ValueError('Manifiesto y checkpoint incompatibles: '+key)
        all_fens=info['validation_fen']
        fens=all_fens if args.check_count == 0 else all_fens[:args.check_count]
        if not fens:
            raise ValueError('No hay entradas de prueba')
        boards=[chess.Board(fen) for fen in fens]
        x=np.stack([fen_to_features(board) for board in boards]).astype(np.float32)
        rows=None
        if 'validation_stockfish_white_cp' in info:
            labels=info['validation_stockfish_white_cp']
            if len(labels) != len(all_fens):
                raise ValueError('Longitudes FEN y Stockfish incompatibles')
            labels=labels[:len(fens)]
            if not np.all(np.isfinite(np.asarray(labels,dtype=np.float64))):
                raise ValueError('Etiquetas Stockfish no finitas')
            if ck['config'].get('sargon_sha256') != sha256(Path(__file__).with_name('sargon.py')):
                raise ValueError('sargon.py difiere del utilizado durante el entrenamiento')
            rows=[dict(sf_cp=float(sf),sargon=evaluate_sargon(board)) for board,sf in zip(boards,labels)]
        return x, rows, 'held_out_manifest'
    rng=np.random.default_rng(29)
    x=np.zeros((args.check_count, INPUT_DIM),np.float32)
    for row in x:
        row[rng.choice(768,size=28,replace=False)]=1
        row[768]=rng.integers(0,2)
    return x,None,'synthetic_features_not_chess_validation'


def main(argv=None):
    ap=argparse.ArgumentParser(description=f'picoBit export.py v{EXPORT_VERSION}: cuantización posterior al entrenamiento')
    ap.add_argument('--in',dest='model',required=True)
    ap.add_argument('--out',required=True)
    ap.add_argument('--manifest',default=None)
    ap.add_argument('--quant',type=str.lower,choices=MODES,default='fp32',
                    help='Peso almacenado: FP32, INT16, INT8, INT4 empaquetado, BIT +/-1 empaquetado')
    ap.add_argument('--check-count',type=int,default=64,help='0: toda la validación (requiere --manifest)')
    ap.add_argument('--max-export-error-cp',type=float,default=0.05)
    ap.add_argument('--allow-excess-error',action='store_true',
                    help='Sólo cuantizados: emitir candidato EXPERIMENTAL aun si supera el umbral numérico')
    args=ap.parse_args(argv)
    if (Path(args.out).suffix.lower() != '.h' or args.check_count < 0 or
        (args.check_count == 0 and not args.manifest) or
        not math.isfinite(args.max_export_error_cp) or args.max_export_error_cp <= 0):
        ap.error('Requiere --out .h, --check-count >=1 (o 0 con --manifest) y tolerancia positiva finita')
    if args.allow_excess_error and args.quant == 'fp32':
        ap.error('--allow-excess-error no se aplica a FP32')
    target=Path(args.out)
    protected={Path(args.model).resolve()}
    if args.manifest: protected.add(Path(args.manifest).resolve())
    if target.resolve() in protected or target.with_suffix('.export.json').resolve() in protected:
        ap.error('No se permite sobrescribir el checkpoint o manifiesto')
    model,ck=checkpoint_read(args.model)
    p=derive_params(model,ck)
    x,rows,source=validation_inputs(args,ck)
    reference=predict_np(model,x,'cpu',128)
    fp32=infer_fp32(x,p)
    folding=error_stats(reference,fp32)
    quant=None if args.quant == 'fp32' else quantize_params(p,args.quant)
    got=fp32 if quant is None else infer_quantized(x,p,quant)
    e=error_stats(reference,got)
    qe=error_stats(fp32,got)
    report={'format':'picobit-nnue-fp32-export-v1' if quant is None else 'picobit-nnue-quantized-export-v1',
            'export_version':EXPORT_VERSION,'trainer_version':VERSION,
            'checkpoint':str(Path(args.model).resolve()),'checkpoint_sha256':sha256(args.model),
            'checkpoint_epoch':ck.get('epoch'),
            'checkpoint_validation_mae_cp':ck.get('validation_combined_mae_cp'),
            'mode':args.quant,'weight_bits':32 if quant is None else BITS[args.quant],
            'checked':len(x),'validation_source':source,
            'manifest':str(Path(args.manifest).resolve()) if args.manifest else None,
            'max_export_error_cp':args.max_export_error_cp,**e,
            'fp32_folding_error':folding,'quantization_error_vs_folded_fp32':qe,
            'storage':storage_info(p,quant),
            'activation': 'fp32_clipped_relu', 'weight_scale':'none' if quant is None else 'per_output_neuron_fp32',
            'fc1_accumulator':'float32' if quant is None else 'int32'}
    if rows is not None:
        baseline=measures(rows,reference,p['alpha'],p['beta'],p['clip'])
        candidate=measures(rows,got,p['alpha'],p['beta'],p['clip'])
        report['stockfish_validation']={'sargon':baseline['sargon_cal'],
            'reference_fp32':baseline['sargon_plus_nnue'],'exported':candidate['sargon_plus_nnue'],
            'delta_mae_cp':candidate['sargon_plus_nnue']['mae_cp']-baseline['sargon_plus_nnue']['mae_cp']}
    # Independently guard BN folding in quantized modes. The explicit experimental
    # override can waive the quantization tolerance, never an invalid FP32 fold.
    folding_limit=args.max_export_error_cp if quant is None else 0.05
    fold_ok=folding['max_abs_residual_cp'] <= folding_limit
    within=e['max_abs_residual_cp'] <= args.max_export_error_cp
    can_export=fold_ok and (within or args.allow_excess_error)
    report['fp32_folding_limit_cp']=folding_limit
    report['within_tolerance']=within and fold_ok
    report['experimental_override']=bool(can_export and not within)
    report['status']='accepted_numeric' if can_export and within else ('experimental' if can_export else 'rejected')
    report['header_written']=False
    report_path=target.with_suffix('.export.json')
    if not can_export:
        atomic_text(report_path,json.dumps(report,indent=2,allow_nan=False)+'\n')
        raise RuntimeError(f'EXPORTACIÓN ABORTADA: error {e["max_abs_residual_cp"]:.6g} cp; '
                           f'plegado FP32 {folding["max_abs_residual_cp"]:.6g} cp; informe={report_path}. '
                           'No se modificó una cabecera existente.')
    header=generate_header(p) if quant is None else generate_quantized_header(p,quant)
    if report['experimental_override']:
        header='/* EXPERIMENTAL: excede tolerancia numérica; NO apto para promoción automática. */\n'+header
    atomic_text(target,header)
    report['header_written']=True
    report['header_sha256']=sha256(target)
    atomic_text(report_path,json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(f'✅ NNUE {args.quant.upper()} .h={target} n={len(x)} máximoΔ={e["max_abs_residual_cp"]:.7f}cp '
          f'MAEΔ={e["mae_residual_cp"]:.7f}cp pesos={report["storage"]["weight_payload_bytes"]} bytes')
    if rows is not None:
        sf=report['stockfish_validation']
        print(f'Validación Stockfish FP32={sf["reference_fp32"]["mae_cp"]:.6f}cp '
              f'{args.quant.upper()}={sf["exported"]["mae_cp"]:.6f}cp deltaMAE={sf["delta_mae_cp"]:+.6f}cp')
    if report['experimental_override']:
        print('⚠️ EXPERIMENTAL: se excedió la tolerancia de exportación; no promover sin evaluación.')
    print('⚠️ Cabecera C/C++ de referencia; medir potencia de juego y rendimiento en el dispositivo antes de promover.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
