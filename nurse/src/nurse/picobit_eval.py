"""picoBit residual NNUE, Nurse evaluator (White-perspective cp).

Consumes the five weights.npz payloads produced by picoBit MON 2..6.
No PyTorch, trainer imports, random initialization or network fallback.
"""
from __future__ import annotations

import hashlib
import io
import json
import math
from pathlib import Path

import numpy as np

MODES = ('fp32', 'int16', 'int8', 'int4', 'bit')
DIMS = {'w1': (64, 781), 'w2': (64, 64), 'outw': (1, 64)}
COMMON = {'b1', 'b2', 'outbias', 'alpha', 'beta', 'clip'}
FP32_KEYS = COMMON | set(DIMS)
QUANT_KEYS = COMMON | {name + suffix for name in DIMS for suffix in ('_packed', '_scale')}


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _json(path):
    obj = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(obj, dict):
        raise ValueError(f'picoBit requires a JSON object: {path}')
    return obj


def _valid_array(z, name, dtype, shape):
    a = z[name]
    if a.dtype != np.dtype(dtype) or a.shape != shape or not np.isfinite(a).all():
        raise ValueError(f'picoBit invalid {name}: expected {dtype} {shape}; found {a.dtype} {a.shape}')
    a = a.copy()
    a.flags.writeable = False
    return a


def _mode(z):
    files = set(z.files)
    if len(files) != len(z.files):
        raise ValueError('picoBit duplicate NPZ array names')
    if files == FP32_KEYS:
        return 'fp32'
    if files != QUANT_KEYS:
        raise ValueError('picoBit incompatible NPZ: use MON 2..6 weights.npz')
    w = z['w1_packed']
    for mode, dtype, shape in (
        ('int16', 'int16', (64, 781)),
        ('int8', 'int8', (64, 781)),
        ('int4', 'uint8', (64, 391)),
        ('bit', 'uint8', (64, 98)),
    ):
        if w.dtype == np.dtype(dtype) and w.shape == shape:
            return mode
    raise ValueError(f'picoBit cannot identify quantization from {w.dtype} {w.shape}')


def _unpack(packed, width, mode):
    if mode == 'bit':
        # Export uses LSB first, 1 -> +1, 0 -> -1.
        raw = np.unpackbits(packed, axis=1, bitorder='little')
        if np.any(raw[:, width:]):
            raise ValueError('picoBit nonzero BIT padding')
        return (2 * raw[:, :width].astype(np.int8) - 1).astype(np.int8)
    if mode == 'int4':
        # Low nibble first, signed two's complement. Symmetric range [-7,+7].
        raw = np.empty((packed.shape[0], packed.shape[1] * 2), np.int8)
        raw[:, 0::2] = packed & 15
        raw[:, 1::2] = packed >> 4
        if np.any(raw[:, width:]):
            raise ValueError('picoBit nonzero INT4 padding')
        q = raw[:, :width]
        return np.where(q >= 8, q - 16, q).astype(np.int8)
    return packed.copy()


def _check_provenance(source, digest, mode):
    """Validate original sidecars when present; standalone payloads still work."""
    candidate = source.parent / 'candidate.json'
    if not candidate.is_file():
        return None
    m = _json(candidate)
    if m.get('version') != 1 or m.get('mode') != mode or m.get('payload_sha256') != digest:
        raise ValueError('picoBit candidate.json does not match this weights.npz')
    plan_hash = m.get('plan_sha256')
    if not isinstance(plan_hash, str) or len(plan_hash) != 64:
        raise ValueError('picoBit candidate plan hash missing or invalid')
    plan = source.parent.parent / 'plan.json'
    if plan.is_file():
        data = plan.read_bytes()
        if _sha(data) != plan_hash:
            raise ValueError('picoBit plan.json does not match candidate')
        info = json.loads(data.decode('utf-8-sig'))
        if info.get('schema') != 'picobit-quantization-batch-v1' or mode not in info.get('modes', []):
            raise ValueError('picoBit incompatible quantization plan')
        # The training corpus/optimizer are not needed at runtime. If the
        # original manifest is available, check it and the bundled Sargon.
        manifest = plan.parent.parent / 'manifest.json'
        if manifest.is_file():
            raw = manifest.read_bytes()
            if _sha(raw) != info.get('manifest_sha256'):
                raise ValueError('picoBit source training manifest changed')
            train_info = json.loads(raw.decode('utf-8-sig'))
            expected = train_info.get('sargon_sha256')
            if expected:
                kernel = Path(__file__).with_name('_picobit_sargon.py').read_bytes()
                lf = kernel.replace(b'\r\n', b'\n')
                supported = {_sha(kernel), _sha(lf), _sha(lf.replace(b'\n', b'\r\n'))}
                if expected not in supported:
                    raise ValueError('picoBit Sargon kernel differs from the training manifest')
    return plan_hash


class PicoBitEvaluator:
    """The five modes share the same trained 781 -> 64 -> 64 -> 1 topology."""
    name = 'picoBit'
    trainable = False

    def __init__(self, network):
        if not network:
            raise ValueError('picoBit requires evaluator.network with weights.npz')
        self.source = str(Path(network).expanduser().resolve(strict=True))
        source = Path(self.source)
        if source.suffix.lower() != '.npz':
            raise ValueError('picoBit requires the exported weights.npz, not .pt or .h')
        data = source.read_bytes()
        self.sha256 = _sha(data)
        with np.load(io.BytesIO(data), allow_pickle=False) as z:
            self.mode = _mode(z)
            self.b1 = _valid_array(z, 'b1', 'float32', (64,))
            self.b2 = _valid_array(z, 'b2', 'float32', (64,))
            self.outbias = np.float32(_valid_array(z, 'outbias', 'float32', ()).item())
            self.alpha, self.beta, self.clip = (
                float(_valid_array(z, k, 'float64', ()).item()) for k in ('alpha', 'beta', 'clip'))
            if self.clip <= 0:
                raise ValueError('picoBit invalid clip')
            self.scales = {}
            self.weights = {}
            if self.mode == 'fp32':
                for key, (r, c) in DIMS.items():
                    self.weights[key] = _valid_array(z, key, 'float32', (c,) if key == 'outw' else (r, c))
            else:
                for key, (r, c) in DIMS.items():
                    cols = (c + 1)//2 if self.mode == 'int4' else (c + 7)//8 if self.mode == 'bit' else c
                    dtype = {'int16': 'int16', 'int8': 'int8', 'int4': 'uint8', 'bit': 'uint8'}[self.mode]
                    packed = _valid_array(z, key+'_packed', dtype, (r, cols))
                    scale = _valid_array(z, key+'_scale', 'float32', (r,))
                    if np.any(scale < 0) or (self.mode != 'bit' and np.any(scale == 0)):
                        raise ValueError(f'picoBit invalid scale {key}')
                    q = _unpack(packed, c, self.mode)
                    if self.mode != 'bit':
                        limit = {'int16':32767, 'int8':127, 'int4':7}[self.mode]
                        if np.any(q.astype(np.int32) < -limit) or np.any(q.astype(np.int32) > limit):
                            raise ValueError(f'picoBit invalid symmetric weight code {key}')
                    q.flags.writeable = False
                    self.weights[key] = q
                    self.scales[key] = scale
        self.plan_sha256 = _check_provenance(source, self.sha256, self.mode)
        if self.mode != 'fp32':
            # Exact integer FC1 sum; cache decoded codes for CPU search. Hidden
            # activations remain FP32, as in the exporter's reference inference.
            self._q2_float = self.weights['w2'].astype(np.float32)
            self._out_float = self.weights['outw'].astype(np.float32)
            self._q2_float.flags.writeable = False
            self._out_float.flags.writeable = False

    @staticmethod
    def features(board):
        """Exactly the training feature ordering: chess color/turn, rights, EP."""
        x = np.zeros(781, dtype=np.float32)
        for square, piece in board.piece_map().items():
            plane = (0 if piece.color else 6) + piece.piece_type - 1
            x[plane*64 + square] = 1
        x[768] = float(board.turn)
        for idx, (color, side) in enumerate(((True,True),(True,False),(False,True),(False,False))):
            x[769+idx] = float(board.has_kingside_castling_rights(color) if side else
                               board.has_queenside_castling_rights(color))
        if board.ep_square is not None:
            x[773 + (board.ep_square % 8)] = 1
        return x

    def residual(self, x):
        x = np.asarray(x, dtype=np.float32)
        if x.shape != (781,) or not np.all((x == 0) | (x == 1)):
            raise ValueError('picoBit requires 781 binary features')
        if self.mode == 'fp32':
            a1 = np.clip(x[None, :] @ self.weights['w1'].T + self.b1, 0, 1)
            a2 = np.clip(a1 @ self.weights['w2'].T + self.b2, 0, 1)
            ans = (a2 @ self.weights['outw'] + self.outbias)[0]
        else:
            active = np.flatnonzero(x)
            # Binary input: summing selected integer columns is equivalent to
            # dense x @ q1.T and avoids dequantizing the large first layer.
            acc = self.weights['w1'][:, active].sum(axis=1, dtype=np.int32)
            a1 = np.clip(acc.astype(np.float32)*self.scales['w1'] + self.b1, 0, 1)[None, :]
            a2 = np.clip((a1 @ self._q2_float.T)*self.scales['w2'] + self.b2, 0, 1)
            ans = ((a2 @ self._out_float.T).reshape(-1)*self.scales['outw'][0] + self.outbias)[0]
        if not np.isfinite(ans):
            raise ValueError('picoBit produced nonfinite residual')
        return float(ans)

    def evaluate(self, board):
        from ._picobit_sargon import evaluate_sargon
        s = evaluate_sargon(board)
        # Match train.measures: clip calibrated Sargon, then add residual.
        calibrated = min(self.clip, max(-self.clip, self.alpha*s + self.beta))
        score = calibrated + self.residual(self.features(board))
        if not math.isfinite(score):
            raise ValueError('picoBit produced nonfinite score')
        return int(round(score))

    def evaluate_with_hint(self, board, *, incremental=False, previous_state=None):
        return self.evaluate(board), None

    def close(self):
        pass


def make_picobit(network=None, **_kwargs):
    from .telemetry import log
    evaluator = PicoBitEvaluator(network)
    log(f'picoBit mode={evaluator.mode.upper()} weights={evaluator.source} sha256={evaluator.sha256}')
    return evaluator
