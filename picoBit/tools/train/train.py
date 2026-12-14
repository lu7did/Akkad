"""picoBit v0.1.42: entrenamiento NNUE FP32 residual Sargon + Stockfish.

Requisitos: Python 3.10+, torch, numpy, python-chess. Base .pb = SQLite de picoAlpha.
No utiliza TensorFlow ni altera modelos productivos.
Formato: 12x64 piece-square + turno + 4 derechos enroque + 8 en-passant = 781.
POV de Sargon, Stockfish y salida final: blancas. Sargon sin convertir a cp antes de calibrar.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
import os
import random
import sqlite3
import sys
import time
from datetime import datetime
from pathlib import Path

import chess
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
from sargon import evaluate_sargon
from grokfast import GrokfastEMA, configuration as grokfast_configuration

VERSION = '0.1.42'
CHECKPOINT_EVERY = 10
RECOVERY_FORMAT = 'picobit-residual-recovery-v1'
DATASET_FORMAT = 'picobit-prepared-dataset-v1'
DATASET_FILE = 'prepared_dataset.pt'
RUN_KEYS = ('database', 'sample', 'validation', 'epoch', 'batch', 'lr', 'lrmin',
            'seed', 'clip', 'sigmoid_temperature', 'scan_limit', 'weight_decay',
            'all_positions', 'device')
INPUT_DIM = 781
FIRST = 64
SECOND = 64
PIECE_DIM = 768
DEFAULT_CLIP = 1500.0


def _console_columns():
    """Ancho efectivo de la consola: reservar 2 columnas evita auto-wrap en Windows.

    COLUMNS puede definir el ancho cuando stdout no es un TTY. Nunca se escribe
    un renglón de progreso más ancho que este límite.
    """
    import shutil
    return max(20, shutil.get_terminal_size(fallback=(100, 24)).columns - 2)


def _compact_line(line, width):
    """El ancho se calcula sobre caracteres visibles; no emitir LF ni ANSI."""
    return line[:width]


class ProgressBar:
    """Barra temporal de un único renglón, sin envolver ni desplazar texto."""
    _active_width = 0

    def __init__(self, label, total, interval=0.4, leave=True):
        self.label = str(label)
        self.total = max(1, int(total))
        self.interval = float(interval)
        self.leave = bool(leave)
        self.start = time.monotonic()
        self.last = 0.0
        self.finished = False
        self.update(0, force=True)

    @staticmethod
    def _duration(seconds):
        if seconds is None:
            return '--:--:--'
        seconds = max(0, int(seconds))
        return f'{seconds // 3600:02d}:{seconds // 60 % 60:02d}:{seconds % 60:02d}'

    def update(self, done, force=False):
        if self.finished:
            return
        done = max(0, min(int(done), self.total))
        now = time.monotonic()
        if not force and done < self.total and now - self.last < self.interval:
            return
        self.last = now
        elapsed = max(now - self.start, 1e-6)
        speed = done / elapsed
        eta = (self.total - done) / speed if done else None
        percent = 100.0 * done / self.total
        suffix = (f' {percent:.1f}% {done:,}/{self.total:,} '
                  f'{speed:,.1f}/s ETA={self._duration(eta)}')
        prefix = f'{self.label}: ['
        limit = _console_columns()
        bar_width = max(0, min(20, limit - len(prefix) - len(suffix) - 1))
        filled = round(bar_width * done / self.total) if bar_width else 0
        line = prefix + '█' * filled + '░' * (bar_width - filled) + ']' + suffix
        # Sólo si el terminal es demasiado estrecho para las métricas completas.
        line = _compact_line(line, limit)
        clear_tail = max(0, ProgressBar._active_width - len(line))
        sys.stdout.write('\r' + line + ' ' * clear_tail)
        sys.stdout.flush()
        ProgressBar._active_width = max(len(line), ProgressBar._active_width)
        if done == self.total:
            if self.leave:
                sys.stdout.write('\n')
            else:
                sys.stdout.write('\r' + ' ' * ProgressBar._active_width + '\r')
            sys.stdout.flush()
            ProgressBar._active_width = 0
            self.finished = True


class EpochProgress:
    """Una única línea física. Reduce la barra y compacta números para no envolver.

    S, S+B, SF: medias firmadas cp; MAE: media absoluta cp; Sig: BCE diagnostica.
    """
    _displayed_len = 0

    def __init__(self, epoch, epochs, stage, total, interval=0.20):
        self.epoch, self.epochs, self.stage = int(epoch), int(epochs), str(stage)
        self.total = int(total)
        self.start = time.monotonic()
        self.last = 0.0
        self.interval = interval
        self.finished = False
        self.display(0, 0, 0, 0, 0, 0, force=True)

    def display(self, done, sum_s, sum_combined, sum_sf, sum_abs, sum_sig, force=False):
        if self.finished:
            return
        now = time.monotonic()
        if not force and done < self.total and now - self.last < self.interval:
            return
        self.last = now
        done = min(max(0, int(done)), self.total)
        frac = done / self.total
        elapsed = max(now-self.start, 1e-9)
        eta = elapsed*(self.total-done)/done if done else None
        avg = max(1, done)
        value = lambda v, d=1: f'{v/avg:+.{d}f}' if done else '--'
        mae = f'{sum_abs/avg:.3f}' if done else '--'
        sig = f'{sum_sig/avg:.5f}' if done else '--'
        # Todos los campos solicitados tienen prioridad sobre la barra gráfica.
        # En el formato normal, sólo las barras son dinámicas en ancho.
        # Compactar el prefijo y las etiquetas evita el wrap de PowerShell.
        prefix = f'Epoch({self.epoch}/{self.epochs}) {self.stage} ['
        tail = (f'] {frac*100:.0f}% {done:,}/{self.total:,} '
                f'S({value(sum_s)}) S+B({value(sum_combined)}) '
                f'SF({value(sum_sf)}) MAE={mae} Sig({sig}) '
                f'ETA={ProgressBar._duration(eta)}')
        limit = _console_columns()
        bar_width = max(0, min(16, limit-len(prefix)-len(tail)))
        if bar_width == 0:
            # Mismo contenido, encabezado y precisión más compactos.
            prefix = f'E{self.epoch}/{self.epochs} {self.stage} ['
            tail = (f'] {frac*100:.0f}% {done}/{self.total} '
                    f'S({value(sum_s,0)}) S+B({value(sum_combined,0)}) '
                    f'SF({value(sum_sf,0)}) MAE={mae} Sig({sig}) '
                    f'ETA={ProgressBar._duration(eta)}')
            bar_width = max(0, min(16, limit-len(prefix)-len(tail)))
        nfilled = min(bar_width, int(frac*bar_width + 0.5))
        line = prefix + '█'*nfilled + '░'*(bar_width-nfilled) + tail
        line = _compact_line(line, limit)
        pad = max(0, EpochProgress._displayed_len - len(line))
        sys.stdout.write('\r' + line + ' '*pad)
        sys.stdout.flush()
        EpochProgress._displayed_len = max(EpochProgress._displayed_len, len(line))
        if done == self.total:
            # Un solo LF al FINAL de la etapa; nunca al actualizar la barra.
            sys.stdout.write('\n')
            sys.stdout.flush()
            EpochProgress._displayed_len = 0
            self.finished = True

    @classmethod
    def clear(cls):
        if cls._displayed_len:
            # El borrado también respeta ancho físico; no usar secuencias ANSI.
            sys.stdout.write('\r' + ' '*min(cls._displayed_len,_console_columns()) + '\r')
            sys.stdout.flush()
            cls._displayed_len = 0


def sigmoid_elements_np(pred_cp, target_cp, temperature):
    """BCEWithLogits por ejemplo como metrica historica; NO es objetivo de entrenamiento."""
    logit = np.asarray(pred_cp, dtype=np.float64) / temperature
    prob = 1/(1+np.exp(-np.clip(np.asarray(target_cp,dtype=np.float64)/temperature,-80,80)))
    return np.maximum(logit, 0) - logit*prob + np.log1p(np.exp(-np.abs(logit)))


def epoch_inference(model, matrix, target, rows, alpha, beta, clip, device, batch,
                    epoch, epochs, stage, temperature):
    """Inferencia y métricas en una sola pasada, con acumuladores exactos."""
    model.eval()
    n=len(matrix)
    progress = EpochProgress(epoch, epochs, stage, n)
    output=[]
    acc_s=acc_combo=acc_sf=acc_abs=acc_sig=0.0
    with torch.no_grad():
        for start in range(0,n,batch):
            stop=min(start+batch,n)
            prediction=model(torch.from_numpy(matrix[start:stop]).to(device)).cpu().numpy().reshape(-1)
            output.append(prediction)
            sr=np.asarray([r['sargon'] for r in rows[start:stop]],np.float64)
            sf=np.clip(np.asarray([r['sf_cp'] for r in rows[start:stop]],np.float64),-clip,clip)
            sc=np.clip(alpha*sr+beta,-clip,clip)
            combined=sc+prediction
            acc_s+=float(sc.sum())
            acc_combo+=float(combined.sum())
            acc_sf+=float(sf.sum())
            acc_abs+=float(np.abs(combined-sf).sum())
            acc_sig+=float(sigmoid_elements_np(prediction,target[start:stop],temperature).sum())
            progress.display(stop,acc_s,acc_combo,acc_sf,acc_abs,acc_sig,force=(stop==n))
    return np.concatenate(output)



class ResidualNNUE(nn.Module):
    """Red FP32 residual: 781 -> 64 -> 64 -> 1.

    Arquitectura, BN y activacion ClippedReLU [0,1] de v0.1.37.
    Unico cambio en forward: se retira la cuantizacion INT8 simulada
    de pesos y activaciones. Todos los parametros y operaciones son FP32.
    """
    def __init__(self, input_dim=INPUT_DIM, hidden=FIRST):
        super().__init__()
        if input_dim != INPUT_DIM or hidden != 64:
            raise ValueError('Arquitectura requerida: 781 -> 64 -> 64 -> 1')
        self.input_dim, self.hidden = input_dim, hidden
        self.fc1 = nn.Linear(input_dim, 64, bias=False)
        self.bn1 = nn.BatchNorm1d(64)
        self.fc2 = nn.Linear(64, 64, bias=False)
        self.bn2 = nn.BatchNorm1d(64)
        self.fc_out = nn.Linear(64, 1)
        nn.init.kaiming_normal_(self.fc1.weight, nonlinearity='linear')
        nn.init.kaiming_normal_(self.fc2.weight, nonlinearity='linear')

    def forward(self, x):
        a1 = torch.clamp(self.bn1(self.fc1(x)), 0.0, 1.0)
        a2 = torch.clamp(self.bn2(self.fc2(a1)), 0.0, 1.0)
        return self.fc_out(a2).squeeze(-1)


def fen_to_features(board):
    x = np.zeros(INPUT_DIM, dtype=np.float32)
    for square, piece in board.piece_map().items():
        plane = (0 if piece.color == chess.WHITE else 6) + piece.piece_type - 1
        x[plane * 64 + square] = 1
    x[768] = float(board.turn == chess.WHITE)
    for idx, (color, side) in enumerate(((chess.WHITE, True), (chess.WHITE, False),
                                         (chess.BLACK, True), (chess.BLACK, False))):
        x[769 + idx] = float(board.has_kingside_castling_rights(color) if side else
                              board.has_queenside_castling_rights(color))
    if board.ep_square is not None:
        x[773 + chess.square_file(board.ep_square)] = 1
    return x


def position_key(fen):
    return ' '.join(fen.split()[:4])


def is_quiet(board):
    """Definición operativa conservadora: no jaque, no capturas legales ni promociones.

    NO equivale a quiescence search ni garantiza ausencia de tácticas a futuro.
    """
    if board.is_check() or board.is_game_over(claim_draw=True):
        return False
    for move in board.legal_moves:
        if board.is_capture(move) or move.promotion is not None:
            return False
    return True


def load_rows(database, scan_limit=0, quiet_only=True, sample=0, seed=42):
    """Muestreo aleatorio de IDs ANTES de ejecutar ajedrez/Sargon.

    Orden de candidatos reproducible: IDs SQLite ordenados, luego shuffle(seed).
    Si un candidato resulta inválido, repetido o no tranquilo, se examina el
    siguiente ID sin repetir hasta completar `sample` aceptadas o agotar el pool.

    --sample=0 preserva el antiguo modo exhaustivo (explícito, potencialmente
    lento); --scan-limit limita el conjunto de IDs de menor ID, no los aceptados.
    """
    path = Path(database).resolve()
    if not path.is_file():
        raise FileNotFoundError(path)
    conn = sqlite3.connect(f'file:{path.as_posix()}?mode=ro', uri=True)
    stats = {'scanned': 0, 'invalid_fen': 0, 'not_quiet': 0,
             'mate_or_missing_cp': 0, 'duplicate_state': 0, 'accepted': 0,
             'candidates_pool': 0, 'sample_requested': int(sample),
             'sampling_method': 'seeded-shuffled-sqlite-id-then-accept-with-replacement-of-rejected'}
    found = {}
    try:
        cols = {r[1] for r in conn.execute('PRAGMA table_info(positions)')}
        needed = {'id', 'fen', 'teacher_cp', 'teacher_mate', 'teacher_at'}
        if not needed.issubset(cols):
            raise ValueError(f'Esquema SQLite incompatible; faltan {sorted(needed-cols)}')
        print('⚙️ 1/5 SQLite: preparando universo de IDs con teacher...', flush=True)
        total_db = int(conn.execute(
            'SELECT COUNT(*) FROM positions WHERE teacher_at IS NOT NULL').fetchone()[0])
        pool_count = min(scan_limit, total_db) if scan_limit else total_db
        if pool_count < 2:
            raise ValueError('SQLite: menos de dos registros etiquetados disponibles')
        # Sólo se obtienen IDs; ninguna validación de tablero ni evaluación Sargon.
        # El orden por ID es estable; la aleatoriedad depende sólo de --seed.
        query = 'SELECT id FROM positions WHERE teacher_at IS NOT NULL ORDER BY id'
        args = ()
        if scan_limit:
            query += ' LIMIT ?'
            args = (scan_limit,)
        id_bar = ProgressBar('1/5 IDs SQLite', pool_count)
        candidate_ids = []
        for (pid,) in conn.execute(query, args):
            candidate_ids.append(int(pid))
            id_bar.update(len(candidate_ids))
        id_bar.update(pool_count, force=True)
        stats['candidates_pool'] = len(candidate_ids)
        if sample and sample > len(candidate_ids):
            raise ValueError(f'--sample={sample:,} > IDs disponibles={len(candidate_ids):,}')
        if sample:
            random.Random(seed).shuffle(candidate_ids)
            print(f'⚙️ 1/5 Muestra: objetivo={sample:,} posiciones únicas y elegibles; '
                  f'candidatos={len(candidate_ids):,}; seed={seed}. '
                  'Reemplazo automático de descartes.', flush=True)
        else:
            print('⚠️ --sample=0: modo exhaustivo; se procesarán todos los IDs.', flush=True)

        accepted_goal = sample if sample else len(candidate_ids)
        bar = ProgressBar('1/5 Filtrar muestra' if sample else '1/5 Filtrar todos', accepted_goal)
        # Consultas por lotes acotados: evita un SELECT costoso por candidato,
        # mantiene orden aleatorio original y sólo lee los registros necesarios.
        batch_size = 512
        for batch_start in range(0, len(candidate_ids), batch_size):
            batch = candidate_ids[batch_start:batch_start + batch_size]
            placeholders = ','.join('?' for _ in batch)
            data = {int(pid): (fen, cp, mate) for pid, fen, cp, mate in
                    conn.execute('SELECT id, fen, teacher_cp, teacher_mate '
                                 f'FROM positions WHERE id IN ({placeholders})', batch)}
            for pid in batch:
                stats['scanned'] += 1
                rec = data.get(pid)
                if rec is None:
                    stats['mate_or_missing_cp'] += 1
                    continue
                fen, cp, mate = rec
                if cp is None or mate is not None or not math.isfinite(float(cp)):
                    stats['mate_or_missing_cp'] += 1
                else:
                    try:
                        board = chess.Board(fen)
                        if not board.is_valid():
                            raise ValueError('FEN ilegal')
                    except (ValueError, TypeError):
                        stats['invalid_fen'] += 1
                    else:
                        if quiet_only and not is_quiet(board):
                            stats['not_quiet'] += 1
                        else:
                            k = position_key(fen)
                            if k in found:
                                stats['duplicate_state'] += 1
                            else:
                                white_cp = float(cp) * (1 if board.turn == chess.WHITE else -1)
                                found[k] = {'id': int(pid), 'fen': fen,
                                            'sf_cp': white_cp,
                                            'sargon': float(evaluate_sargon(board))}
                                if sample:
                                    bar.update(len(found))
                if not sample:
                    bar.update(stats['scanned'])
                if sample and len(found) >= sample:
                    break
            if sample and len(found) >= sample:
                break
        bar.update(accepted_goal, force=True)
        stats['accepted'] = len(found)
        print(f'✅ SQLite: elegibles={stats["accepted"]:,}/{accepted_goal:,}; '
              f'IDs examinados={stats["scanned"]:,}/{len(candidate_ids):,} '
              f'| descartes: quiet={stats["not_quiet"]:,} FEN={stats["invalid_fen"]:,} '
              f'CP/mate={stats["mate_or_missing_cp"]:,} repetidas={stats["duplicate_state"]:,}', flush=True)
        if sample and len(found) < sample:
            raise ValueError(f'No se pudo reunir --sample={sample:,}: '
                             f'sólo {len(found):,} posiciones elegibles distintas '
                             f'tras examinar {stats["scanned"]:,} IDs. '
                             'Reducir --sample, ampliar --scan-limit o usar '
                             '--all-positions explícitamente.')
        return list(found.values()), stats
    finally:
        conn.close()

def split_records(rows, sample, validation, seed):
    if len(rows) < 3:
        raise ValueError('Se requieren al menos tres posiciones elegibles')
    if sample < 0 or sample > len(rows):
        raise ValueError(f'--sample debe estar entre 0 y {len(rows)} (0=todas)')
    rng = random.Random(seed)
    selected = rng.sample(rows, sample if sample else len(rows))
    nval = round(len(selected) * validation / 100)
    if nval < 1 or nval >= len(selected):
        raise ValueError('Porcentaje de validación deja un conjunto vacío')
    return selected[nval:], selected[:nval]


def fit_calibration(train_rows, clip):
    s = np.asarray([r['sargon'] for r in train_rows], np.float64)
    t = np.clip([r['sf_cp'] for r in train_rows], -clip, clip).astype(np.float64)
    variance = float(np.var(s))
    if variance < 1e-10:
        raise ValueError('Sargon constante en entrenamiento: calibración no identificable')
    alpha = float(np.mean((s - s.mean()) * (t - t.mean())) / variance)
    beta = float(t.mean() - alpha * s.mean())
    return alpha, beta


def targets(rows, alpha, beta, clip):
    s = np.asarray([r['sargon'] for r in rows], np.float32)
    sf = np.clip(np.asarray([r['sf_cp'] for r in rows], np.float32), -clip, clip)
    sc = np.clip(alpha * s + beta, -clip, clip)
    # Exactamente el residuo requerido por la evaluacion y MAE: sin recorte adicional.
    residual = sf - sc
    return residual.astype(np.float32)


def feature_matrix(rows, label='4/5 vectores'):
    bar = ProgressBar(label, len(rows))
    values = []
    for i, r in enumerate(rows, 1):
        values.append(fen_to_features(chess.Board(r['fen'])))
        bar.update(i)
    return np.stack(values).astype(np.float32)


def cp_mae_loss(pred_cp, target_cp):
    """Objetivo de optimizacion: MAE del residuo en centipeones.

    Para cada posicion, |pred_residual - target_residual| es identico
    a |(S_cal + pred_residual) - SF_clipped|.
    """
    return F.l1_loss(pred_cp, target_cp)


def sigmoid_loss(pred_cp, target_cp, temperature):
    # Metrica diagnostica historica (NO optimiza pesos ni selecciona best.pt):
    # etiqueta continua sigmoid(residual_cp / T), prediccion sigmoid(logit_cp / T).
    probabilities = torch.sigmoid(target_cp / temperature)
    return F.binary_cross_entropy_with_logits(pred_cp / temperature, probabilities)


def predict_np(model, matrix, device, batch, progress_label=None):
    model.eval()
    outs = []
    bar = ProgressBar(progress_label, len(matrix), leave=False) if progress_label else None
    with torch.no_grad():
        for start in range(0, len(matrix), batch):
            x = torch.from_numpy(matrix[start:start+batch]).to(device)
            outs.append(model(x).cpu().numpy())
            if bar: bar.update(min(start + batch, len(matrix)))
    return np.concatenate(outs)


def measures(rows, predictions, alpha, beta, clip):
    sf = np.clip(np.asarray([r['sf_cp'] for r in rows], np.float64), -clip, clip)
    sc = np.clip(alpha * np.asarray([r['sargon'] for r in rows], np.float64) + beta, -clip, clip)
    combined = sc + np.asarray(predictions, np.float64)
    def calc(p):
        diff = p - sf
        tested = np.abs(sf) >= 100
        signs = np.mean(np.sign(sf[tested]) == np.sign(p[tested])) if tested.any() else None
        return {'mae_cp': float(np.mean(np.abs(diff))),
                'rmse_cp': float(np.sqrt(np.mean(diff**2))),
                'bias_cp': float(np.mean(diff)),
                'sign_accuracy_nonzero_100cp': None if signs is None else float(signs),
                'sign_tested': int(tested.sum())}
    return {'sargon_cal': calc(sc), 'sargon_plus_nnue': calc(combined)}


def checkpoint_read(path, device='cpu'):
    try:
        ck = torch.load(path, map_location=device, weights_only=True)
    except TypeError:
        raise RuntimeError('Se requiere PyTorch con soporte torch.load(weights_only=True)')
    if ck.get('format') != 'picobit-residual-nnue-fp32-v1':
        raise ValueError('Checkpoint incompatible con el modelo residual')
    conf = ck['config']
    if conf['input_dim'] != INPUT_DIM or conf['hidden'] != 64:
        raise ValueError('Arquitectura incompatible')
    model = ResidualNNUE(INPUT_DIM, 64).to(device)
    model.load_state_dict(ck['state_dict'], strict=True)
    model.eval()
    return model, ck


def atomic_torch_save(path, value, *, immutable=False):
    """Publish only a completely written checkpoint; never replace historical epochs."""
    path = Path(path)
    tmp = path.with_suffix(path.suffix + '.part')
    if immutable and path.exists():
        raise FileExistsError(path)
    try:
        with tmp.open('wb') as fh:
            torch.save(value, fh)
            fh.flush()
            os.fsync(fh.fileno())
        if immutable and path.exists():
            raise FileExistsError(path)
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()


def cpu_state(model):
    # clone is essential on CPU: later AdamW updates must not mutate the best snapshot.
    return {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}


def data_signature(train_rows, val_rows):
    h = hashlib.sha256()
    for name, rows in (('train', train_rows), ('validation', val_rows)):
        h.update((name + '\n').encode())
        for row in rows:
            h.update((json.dumps(row, sort_keys=True, allow_nan=False) + '\n').encode())
    return h.hexdigest()


def rng_capture(device, gen):
    state = {'torch': torch.get_rng_state(), 'shuffle': gen.get_state()}
    if device in ('cuda', 'xpu'):
        state['accelerator'] = getattr(torch, device).get_rng_state_all()
    elif device == 'mps':
        state['accelerator'] = torch.mps.get_rng_state()
    return state


def rng_restore(device, gen, state):
    torch.set_rng_state(state['torch'])
    gen.set_state(state['shuffle'])
    if device in ('cuda', 'xpu'):
        getattr(torch, device).set_rng_state_all(state['accelerator'])
    elif device == 'mps':
        torch.mps.set_rng_state(state['accelerator'])


def read_recovery(path):
    ck = torch.load(path, map_location='cpu', weights_only=True)
    if ck.get('format') != 'picobit-residual-nnue-fp32-v1' or ck.get('recovery_format') != RECOVERY_FORMAT:
        raise ValueError('Se requiere un checkpoint de recuperación epoch-*.pt v0.1.40 o posterior; best.pt sólo contiene pesos')
    if set(ck['run_args']) != set(RUN_KEYS) or not isinstance(ck['epoch'], int) or ck['epoch'] < 1:
        raise ValueError('Metadatos de recuperación inválidos')
    if not 1 <= ck['best_snapshot']['epoch'] <= ck['epoch']:
        raise ValueError('Mejor epoch incompatible con checkpoint')
    if not math.isfinite(ck['best_snapshot']['validation_combined_mae_cp']):
        raise ValueError('MAE de recuperación inválido')
    if ck['epoch'] > ck['run_args']['epoch']:
        raise ValueError('Epoch fuera del plan guardado')
    origin = ck.get('scheduler_origin_epoch', 0)
    if not isinstance(origin, int) or not 0 <= origin < ck['epoch']:
        raise ValueError('Origen del scheduler inválido')
    return ck


def file_sha256(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def recover_selected_rows(database, manifest_path, expected_signature):
    """Legacy v0.1.40 migration: retrieve the exact ordered split, no random sampling."""
    manifest = json.loads(Path(manifest_path).read_text(encoding='utf-8'))
    if manifest.get('data_sha256') != expected_signature:
        raise ValueError('Manifiesto de la corrida no coincide con el corpus del checkpoint')
    splits = [(manifest[k+'_ids'], manifest[k+'_fen']) for k in ('train', 'validation')]
    ids = [int(i) for part, _ in splits for i in part]
    if len(ids) != len(set(ids)) or any(not part or len(part) != len(fens) for part, fens in splits):
        raise ValueError('IDs/FEN del manifiesto inválidos')
    path = Path(database).resolve()
    if not path.is_file():
        raise FileNotFoundError(path)
    conn = sqlite3.connect(path.as_uri()+'?mode=ro', uri=True)
    records = {}
    try:
        conn.execute('BEGIN')
        for start in range(0, len(ids), 512):
            batch = ids[start:start+512]
            marks = ','.join('?' for _ in batch)
            for pid, fen, cp, mate in conn.execute(
                    f'SELECT id, fen, teacher_cp, teacher_mate FROM positions '
                    f'WHERE teacher_at IS NOT NULL AND id IN ({marks})', batch):
                records[int(pid)] = (fen, cp, mate)
    finally:
        conn.close()
    result = []
    bar = ProgressBar('1/5 Restaurar IDs originales', len(ids))
    done = 0
    for part, fens in splits:
        rows = []
        for pid, expected_fen in zip(part, fens):
            pid = int(pid)
            if pid not in records:
                raise ValueError(f'Corpus: ID {pid} no disponible')
            fen, cp, mate = records[pid]
            if fen != expected_fen or cp is None or mate is not None or not math.isfinite(float(cp)):
                raise ValueError(f'Corpus: registro original ID {pid} alterado')
            board = chess.Board(fen)
            if not board.is_valid():
                raise ValueError(f'Corpus: FEN inválido ID {pid}')
            rows.append(dict(id=pid, fen=fen,
                             sf_cp=float(cp)*(1 if board.turn == chess.WHITE else -1),
                             sargon=float(evaluate_sargon(board))))
            done += 1
            bar.update(done)
        result.append(rows)
    bar.update(done, force=True)
    if data_signature(*result) != expected_signature:
        raise ValueError('El corpus o sus etiquetas difieren del checkpoint; recuperación abortada')
    return result[0], result[1], manifest['selection']


def read_prepared(path, recovered):
    expected = recovered['prepared_dataset_sha256']
    if file_sha256(path) != expected:
        raise ValueError('SHA256 del dataset preparado incorrecto; recuperación abortada')
    data = torch.load(path, map_location='cpu', weights_only=True)
    if data.get('format') != DATASET_FORMAT:
        raise ValueError('Formato de dataset preparado incompatible')
    if data_signature(data['train_rows'], data['val_rows']) != recovered['data_sha256']:
        raise ValueError('Firma del corpus preparado incompatible')
    if data['alpha'] != recovered['config']['alpha'] or data['beta'] != recovered['config']['beta']:
        raise ValueError('Calibración del corpus preparado incompatible')
    for x, y, rows in ((data['xtr'], data['ytr'], data['train_rows']),
                       (data['xva'], data['yva'], data['val_rows'])):
        if (x.dtype != torch.float32 or y.dtype != torch.float32 or
                tuple(x.shape) != (len(rows), INPUT_DIM) or tuple(y.shape) != (len(rows),)):
            raise ValueError('Dimensiones/dtype del corpus preparado incompatibles')
    return data


def extension_scheduler(opt, args, old_epoch):
    """Keep AdamW moments, choose a new LR segment only at an explicit boundary."""
    if len(opt.param_groups) != 1:
        raise ValueError('Extensión requiere el único grupo AdamW de picoBit')
    group = opt.param_groups[0]
    previous_lr = float(group['lr'])
    if not math.isfinite(previous_lr) or previous_lr < 0:
        raise ValueError('LR recuperado inválido')
    mode = args.extend_lr or 'constant'
    explicit_lr = args.extend_learning_rate
    start = explicit_lr if explicit_lr is not None else (args.lr if mode == 'restart' else previous_lr)
    end = args.lrmin if mode == 'restart' else (start if mode == 'constant' else 0.0)
    group['lr'] = group['initial_lr'] = start
    schedule = torch.optim.lr_scheduler.CosineAnnealingLR(
        opt, T_max=args.epoch-old_epoch, eta_min=end)
    info = dict(mode=mode, from_epoch=old_epoch, to_epoch=args.epoch,
                previous_lr=previous_lr, start_lr=start, end_lr=end)
    return schedule, info


def main(argv=None):
    ap = argparse.ArgumentParser(description=f'picoBit train.py v{VERSION} — Sargon + NNUE FP32 residual')
    ap.add_argument('--in', dest='database', default=None, help='SQLite .pb de picoAlpha, teacher Stockfish')
    ap.add_argument('--sample', type=int, default=10000, help='Objetivo de posiciones elegibles únicas (default 10000); 0=barrido exhaustivo')
    ap.add_argument('--validation', type=float, default=20.0, help='Porcentaje validación, default 20')
    ap.add_argument('--out', default=None, help='Directorio de corrida (nuevo)')
    ap.add_argument('--resume', default=None, help='Checkpoint epoch-*.pt: continuar en una corrida nueva sin sobrescribir la anterior')
    ap.add_argument('--extend', type=int, default=None, help='Nueva epoch final absoluta; requiere --resume desde el checkpoint final')
    ap.add_argument('--extend-lr', choices=['constant','cosine','restart'], default=None,
                    help='Política LR de extensión (default constant; cosine hasta cero; restart LR original)')
    ap.add_argument('--extend-learning-rate', type=float, default=None,
                    help='LR constante explícito para el nuevo tramo (requiere --extend)')
    ap.add_argument('--extend-weight-decay', type=float, default=None,
                    help='Nuevo weight decay de AdamW (requiere --extend)')
    ap.add_argument('--grokfast', action=argparse.BooleanOptionalAction, default=None,
                    help='Activar/desactivar Grokfast-EMA en una extensión; se hereda al recuperar')
    ap.add_argument('--grokfast-alpha', type=float, default=None, help='EMA alpha (default 0.98)')
    ap.add_argument('--grokfast-beta', type=float, default=None, help='Amplificación beta (default 2.0)')
    ap.add_argument('--epoch', type=int, default=50)
    ap.add_argument('--batch', type=int, default=256)
    ap.add_argument('--lr', type=float, default=0.003)
    ap.add_argument('--lrmin', type=float, default=0.0,
                    help='Learning rate mínimo para CosineAnnealingLR (default 0.0)')
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--clip', type=float, default=DEFAULT_CLIP)
    ap.add_argument('--sigmoid-temperature', type=float, default=400.0,
                    help='Escala para Sig diagnostica; no interviene en optimizacion ni seleccion')
    ap.add_argument('--scan-limit', type=int, default=0, help='Limita el universo inicial a los primeros N IDs etiquetados; 0=todos')
    ap.add_argument('--weight-decay', type=float, default=1e-4, help='AdamW, default 0.0001; 0 desactiva regularización')
    ap.add_argument('--all-positions', action='store_true', help='Desactivar filtro quiet, decisión explícita')
    ap.add_argument('--device', default='auto', choices=['auto', 'cpu', 'cuda', 'xpu', 'mps'])
    ap.add_argument('--self-test', action='store_true', help='Validar modelo sin abrir base ni entrenar')
    args = ap.parse_args(argv)
    recovered = None
    if args.extend is not None and not args.resume:
        ap.error('--extend requiere --resume')
    if args.extend_lr is not None and args.extend is None:
        ap.error('--extend-lr requiere --extend')
    if args.extend is None and any(v is not None for v in (
            args.extend_learning_rate, args.extend_weight_decay, args.grokfast,
            args.grokfast_alpha, args.grokfast_beta)):
        ap.error('Los cambios de LR, weight decay y Grokfast requieren --extend')
    if args.extend_learning_rate is not None:
        if not math.isfinite(args.extend_learning_rate) or args.extend_learning_rate <= 0:
            ap.error('--extend-learning-rate debe ser positivo y finito')
        if args.extend_lr not in (None, 'constant'):
            ap.error('--extend-learning-rate requiere política constant')
    if args.extend_weight_decay is not None and (not math.isfinite(args.extend_weight_decay)
                                                or args.extend_weight_decay < 0):
        ap.error('--extend-weight-decay debe ser no negativo y finito')
    if args.resume:
        if args.self_test:
            ap.error('--resume no es compatible con --self-test')
        recovered = read_recovery(Path(args.resume).resolve())
        # Resume needs no repeated flags. Any explicit change is checked below.
        ap.set_defaults(**recovered['run_args'])
        args = ap.parse_args(argv)
    if (not all(math.isfinite(v) for v in (args.validation, args.lr, args.lrmin, args.clip,
                                          args.sigmoid_temperature, args.weight_decay)) or
        not 0 < args.validation < 100 or args.epoch < 1 or args.batch < 2 or
        args.lr <= 0 or not 0 <= args.lrmin <= args.lr or args.clip <= 0 or args.sigmoid_temperature <= 0 or
        args.scan_limit < 0 or args.sample < 0 or args.weight_decay < 0):
        ap.error('Parámetros inválidos: revisar porcentajes, tamaños, LR y clipping')
    saved_grokfast = recovered.get('grokfast_config') if recovered else None
    gf_config = grokfast_configuration(saved_grokfast, args.grokfast, args.grokfast_alpha, args.grokfast_beta)
    saved_ema = recovered.get('grokfast_state') if recovered else None
    if recovered and recovered.get('version') == VERSION and saved_grokfast is None:
        raise ValueError('Checkpoint v0.1.42 sin configuración Grokfast')
    if bool(saved_grokfast and saved_grokfast['enabled']) != (saved_ema is not None):
        raise ValueError('Checkpoint: configuración/estado Grokfast inconsistentes')
    if args.self_test:
        model = ResidualNNUE().train()
        pred = model(torch.zeros((4, INPUT_DIM)))
        cp_mae_loss(pred, torch.ones_like(pred)).backward()
        assert pred.shape == (4,) and all(v.grad is not None for v in model.parameters())
        print('✅ SELF-TEST: forward, backward, gradientes y dimensiones correctos')
        return 0
    if not args.database:
        ap.error('--in es obligatorio salvo con --self-test')
    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    if args.device == 'auto':
        device = 'cuda' if torch.cuda.is_available() else ('mps' if hasattr(torch.backends,'mps') and torch.backends.mps.is_available() else 'cpu')
    else:
        device = args.device
    root = Path(__file__).resolve().parents[2]
    out = Path(args.out).resolve() if args.out else root / 'data' / 'residual_nnue_fp32' / datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    if out.exists():
        raise FileExistsError(f'La corrida ya existe: {out}')
    run_args = {key: getattr(args, key) for key in RUN_KEYS}
    run_args['database'] = str(Path(args.database).resolve())
    run_args['device'] = device
    if recovered:
        for key in RUN_KEYS:
            if key != 'database' and run_args[key] != recovered['run_args'][key]:
                raise ValueError(f'--resume: parámetro {key} distinto; no se altera el plan original')
        if args.extend is not None:
            if recovered['epoch'] != args.epoch:
                raise ValueError('--extend requiere el checkpoint final del plan original')
            if args.extend <= args.epoch:
                raise ValueError('--extend debe ser mayor que la epoch final original')
            args.epoch = args.extend
            run_args['epoch'] = args.epoch
            if args.extend_weight_decay is not None:
                args.weight_decay = args.extend_weight_decay
                run_args['weight_decay'] = args.weight_decay
        elif recovered['epoch'] >= args.epoch:
            raise ValueError('Checkpoint final: no quedan epochs; usar --extend para ampliar el plan')
    print(f'⚙️ picoBit NNUE FP32 residual v{VERSION} | device={device} | fuente={args.database}', flush=True)
    print(f'⚙️ AdamW weight_decay={args.weight_decay:.9g} | checkpoint cada {CHECKPOINT_EVERY} epochs | out={out}', flush=True)
    print(f'[GROKFAST] enabled={gf_config["enabled"]} alpha={gf_config["alpha"]:.9g} '
          f'beta={gf_config["beta"]:.9g}', flush=True)
    if recovered:
        print(f'[RESUME] checkpoint E{recovered["epoch"]}; preparando corpus para E{recovered["epoch"]+1}/{args.epoch}', flush=True)
    cached = None
    if recovered and 'prepared_dataset_sha256' in recovered:
        if run_args['database'] != recovered['run_args']['database']:
            raise ValueError('El dataset congelado conserva su procedencia; omitir --in en esta recuperación')
        cache_path = Path(args.resume).resolve().parent / DATASET_FILE
        print(f'[DATASET] Restaurando corpus congelado: {cache_path}', flush=True)
        cached = read_prepared(cache_path, recovered)
        train_rows, val_rows, selection = cached['train_rows'], cached['val_rows'], cached['selection']
        signature = recovered['data_sha256']
        alpha, beta = cached['alpha'], cached['beta']
        xtr, xva = cached['xtr'].numpy(), cached['xva'].numpy()
        ytr, yva = cached['ytr'].numpy(), cached['yva'].numpy()
        database_bytes = cached['database_bytes']
        print(f'[DATASET] SHA256 verificado | TRAIN={len(train_rows):,} VALID={len(val_rows):,}; sin remuestreo ni recalibración', flush=True)
    else:
        legacy_manifest = Path(args.resume).resolve().parent / 'manifest.json' if recovered else None
        if legacy_manifest is not None and legacy_manifest.is_file():
            print('[DATASET] Migración v0.1.40: recuperando IDs TRAIN/VALID exactos del manifiesto', flush=True)
            train_rows, val_rows, selection = recover_selected_rows(args.database, legacy_manifest, recovered['data_sha256'])
        else:
            if recovered:
                print('[DATASET] Sin manifiesto legado: reconstrucción determinista y verificación de firma', flush=True)
            print('⚙️ Etapa 1/5: muestreo temprano de IDs y filtrado SÓLO de candidatos...', flush=True)
            rows, selection = load_rows(args.database, args.scan_limit, not args.all_positions, args.sample, args.seed)
            print(f'📊 Elegibles={len(rows)} descartes={selection}', flush=True)
            print('⚙️ Etapa 2/5: partición entrenamiento/validación sin solapamientos...', flush=True)
            split_bar = ProgressBar('2/5 Selección', len(rows))
            train_rows, val_rows = split_records(rows, args.sample, args.validation, args.seed)
            split_bar.update(len(rows), force=True)
            del rows
        signature = data_signature(train_rows, val_rows)
        if recovered and signature != recovered['data_sha256']:
            raise ValueError('El corpus o su partición difieren del checkpoint; recuperación abortada')
        print('⚙️ Etapa 3/5: calibración lineal de Sargon SOLO con entrenamiento...', flush=True)
        cal_bar = ProgressBar('3/5 Calibrar', len(train_rows))
        alpha, beta = fit_calibration(train_rows, args.clip)
        cal_bar.update(len(train_rows), force=True)
        print(f'⚙️ Calibración sólo TRAIN: alpha={alpha:.9g} cp/punto_Sargon beta={beta:.5f} cp', flush=True)
        train_keys = {position_key(r['fen']) for r in train_rows}
        valid_keys = {position_key(r['fen']) for r in val_rows}
        if train_keys & valid_keys:
            raise RuntimeError('PARTICIÓN INVÁLIDA: entrenamiento y validación comparten posiciones')
        print(f'✅ Partición fija y sin solapamientos: TRAIN={len(train_rows):,} '
              f'({100*len(train_rows)/(len(train_rows)+len(val_rows)):.2f}%) '
              f'VALID={len(val_rows):,} ({100*len(val_rows)/(len(train_rows)+len(val_rows)):.2f}%) '
              f'quiet={not args.all_positions}', flush=True)
        print(f'✅ Calibración congelada: S_cal=({alpha:.9g})*Sargon+({beta:.5f}) cp; '
              'ajustada exclusivamente con TRAIN; VALID no intervino', flush=True)
        print('⚙️ Etapa 4/5: construcción de vectores binarios de entrada...', flush=True)
        xtr = feature_matrix(train_rows, '4/5 Vector train')
        xva = feature_matrix(val_rows, '4/5 Vector valid')
        ytr, yva = targets(train_rows, alpha, beta, args.clip), targets(val_rows, alpha, beta, args.clip)
        print(f'✅ Tensores preparados: train={xtr.shape}, valid={xva.shape}', flush=True)
        database_bytes = Path(args.database).resolve().stat().st_size
    print('⚙️ Etapa 5/5: restauración de red y optimizador...' if recovered else
          '⚙️ Etapa 5/5: inicialización de red y entrenamiento...', flush=True)
    model = ResidualNNUE().to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=args.weight_decay)
    schedule = torch.optim.lr_scheduler.CosineAnnealingLR(
        opt, T_max=args.epoch, eta_min=args.lrmin)
    if not recovered:
        print(f'⚙️ Learning rate: inicial={args.lr:.9g} mínimo={args.lrmin:.9g} '
              f'scheduler=CosineAnnealingLR T_max={args.epoch}', flush=True)
    dbpath = Path(args.database).resolve()
    sargon_sha256 = hashlib.sha256((Path(__file__).with_name('sargon.py')).read_bytes()).hexdigest()
    manifest = {
        'format': 'picobit-residual-nnue-fp32-manifest-v1', 'version': VERSION,
        'database': str(dbpath), 'database_bytes': database_bytes,
        'teacher_cp_pov': 'side-to-move', 'model_pov': 'white',
        'sargon_scale': 'original_user_points', 'sargon_function': 'evaluate_sargon',
        'sargon_sha256':sargon_sha256,
        'seed': args.seed, 'train_ids': [r['id'] for r in train_rows],
        'validation_ids': [r['id'] for r in val_rows],
        'train_fen': [r['fen'] for r in train_rows],
        'validation_fen': [r['fen'] for r in val_rows],
        'validation_stockfish_white_cp': [r['sf_cp'] for r in val_rows],
        'selection': selection, 'filter': 'quiet no-check no-immediate-legal-capture/promotion' if not args.all_positions else 'all-valid-nonterminal',
        'alpha': alpha, 'beta': beta, 'clip_cp': args.clip,
        'sigmoid_temperature_cp': args.sigmoid_temperature,
        'training_objective': 'MAE_cp',
        'checkpoint_selection': 'min_validation_combined_mae_cp',
        'residual_target': 'clip(SF,-C,C)-clip(alpha*S+beta,-C,C); no further clipping',
        'input_dim': INPUT_DIM, 'hidden': 64, 'model_type': 'NNUE-FP32',
        'hyperparameters': {'epoch':args.epoch, 'batch':args.batch, 'lr':args.lr,
                            'lrmin':args.lrmin,
                            'weight_decay':args.weight_decay, 'validation_pct':args.validation},
    }
    config = {'input_dim': INPUT_DIM, 'hidden':64, 'clip_cp':args.clip,
              'sigmoid_temperature_cp':args.sigmoid_temperature,
              'alpha':alpha, 'beta':beta, 'sargon_sha256':sargon_sha256,
              'encoding':'piece-square 768; turn 1; castling 4; enpassant 8',
              'fc1':'fp32', 'fc2':'fp32',
              'activation':'clipped-ReLU-0..1-fp32',
              'bn':'BatchNorm before clipped-ReLU; affine folding on export',
              'out':'fp32 cp residual; fp32 export',
              'loss':'MAE_cp(predicted_residual_cp, target_residual_cp)',
              'checkpoint_selection':'min_validation_combined_mae_cp',
              'sigmoid_metric':'BCEWithLogits diagnostic only, not optimized'}
    best = float('inf')
    best_epoch = 0
    best_snapshot = None
    best_metrics = None
    first_epoch = 1
    scheduler_origin_epoch = 0
    schedule_extension = None
    gen = torch.Generator().manual_seed(args.seed)
    if recovered:
        if recovered['config'] != config:
            raise ValueError('Configuración del modelo/calibración incompatible; recuperación abortada')
        model.load_state_dict(recovered['state_dict'], strict=True)
        opt.load_state_dict(recovered['optimizer_state_dict'])
        schedule.load_state_dict(recovered['scheduler_state_dict'])
        rng_restore(device, gen, recovered['rng'])
        first_epoch = recovered['epoch'] + 1
        best_snapshot = recovered['best_snapshot']
        best_metrics = recovered['best_metrics']
        best = best_snapshot['validation_combined_mae_cp']
        best_epoch = best_snapshot['epoch']
        scheduler_origin_epoch = recovered.get('scheduler_origin_epoch', 0)
        schedule_extension = recovered.get('schedule_extension')
        if schedule.T_max != recovered['run_args']['epoch'] - scheduler_origin_epoch:
            raise ValueError('Horizonte del scheduler no corresponde al plan recuperado')
        if schedule.last_epoch + scheduler_origin_epoch != first_epoch - 1:
            raise ValueError('Scheduler no corresponde al epoch recuperado')
        if any(g['weight_decay'] != recovered['run_args']['weight_decay'] for g in opt.param_groups):
            raise ValueError('Weight decay del optimizador no coincide')
        if opt.param_groups[0]['lr'] != schedule.get_last_lr()[0]:
            raise ValueError('LR del optimizador y scheduler no coinciden')
        if args.extend is not None:
            scheduler_origin_epoch = recovered['epoch']
            previous_wd = opt.param_groups[0]['weight_decay']
            for group in opt.param_groups:
                group['weight_decay'] = args.weight_decay
            schedule, schedule_extension = extension_scheduler(opt, args, scheduler_origin_epoch)
            schedule_extension.update(previous_weight_decay=previous_wd, weight_decay=args.weight_decay,
                                      grokfast=gf_config.copy())
            print(f'[EXTEND] weight_decay={previous_wd:.9g} -> {args.weight_decay:.9g}', flush=True)
            print(f'[EXTEND] {scheduler_origin_epoch} -> {args.epoch} | mode={schedule_extension["mode"]} | '
                  f'lr={schedule_extension["start_lr"]:.9g} -> {schedule_extension["end_lr"]:.9g}', flush=True)
        print(f'[RESUME] epoch={first_epoch-1} -> {first_epoch} | best={best_epoch} | lr={opt.param_groups[0]["lr"]:.9g}', flush=True)
    # Restore EMA after model/optimizer restoration; never start it over on resume.
    grokfast = GrokfastEMA(model, gf_config, saved_ema) if gf_config['enabled'] else None
    del saved_ema
    if grokfast:
        print(f'[GROKFAST] EMA updates restored={grokfast.updates}', flush=True)
    # New run even on recovery: immutable source and original history stay intact.
    out.mkdir(parents=True)
    # Store the exact ordered records and tensors once per run. No SQLite scan on v0.1.41 resume.
    if cached is None:
        cached = dict(format=DATASET_FORMAT, train_rows=train_rows, val_rows=val_rows,
                      selection=selection, alpha=alpha, beta=beta, database_bytes=database_bytes,
                      xtr=torch.from_numpy(xtr), xva=torch.from_numpy(xva),
                      ytr=torch.from_numpy(ytr), yva=torch.from_numpy(yva))
    atomic_torch_save(out / DATASET_FILE, cached, immutable=True)
    prepared_dataset_sha256 = file_sha256(out / DATASET_FILE)
    print(f'[DATASET] Guardado: {out / DATASET_FILE} | SHA256={prepared_dataset_sha256}', flush=True)
    del cached
    manifest.update({'data_sha256': signature, 'checkpoint_every': CHECKPOINT_EVERY,
                     'resume_from': str(Path(args.resume).resolve()) if recovered else None,
                     'first_epoch': first_epoch, 'run_args': run_args,
                     'scheduler_origin_epoch': scheduler_origin_epoch, 'schedule_extension': schedule_extension,
                     'prepared_dataset': DATASET_FILE, 'prepared_dataset_sha256': prepared_dataset_sha256,
                     'grokfast_config': gf_config, 'effective_lr_at_start': opt.param_groups[0]['lr']})
    (out/'manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding='utf-8')
    if recovered:
        atomic_torch_save(out/'best.pt', best_snapshot)
        (out/'best_metrics.json').write_text(json.dumps(best_metrics, indent=2), encoding='utf-8')
        del recovered
    xtr_cpu = torch.from_numpy(xtr)
    ytr_cpu = torch.from_numpy(ytr)
    history = out/'history.jsonl'
    steps_per_epoch = sum(min(args.batch, len(xtr_cpu)-k) >= 2
                          for k in range(0, len(xtr_cpu), args.batch))
    skipped_singleton = 1 if len(xtr_cpu) % args.batch == 1 else 0
    trained_per_epoch = len(xtr_cpu) - skipped_singleton
    if skipped_singleton:
        print('⚠️ Un último lote de 1 posición se omite en backpropagación por BatchNorm; '
              'sí se incluye en la verificación posterior.', flush=True)
    print(f'⚙️ Protocolo por época: entrenar {trained_per_epoch:,} ejemplos '
          f'({steps_per_epoch} actualizaciones); verificar {len(xtr):,} ejemplos TRAIN '
          f'con pesos nuevos; validar {len(xva):,} ejemplos VALID nunca usados '
          'en gradientes ni calibración.', flush=True)
    # Medias de la etapa Train = predicciones en cada lote ANTES del paso del
    # optimizador. Verif/Valid = red final de la epoca (sin actualizaciones).
    train_sc = np.clip(alpha*np.asarray([r['sargon'] for r in train_rows], np.float64)+beta,
                       -args.clip,args.clip)
    train_sf = np.clip(np.asarray([r['sf_cp'] for r in train_rows],np.float64),-args.clip,args.clip)
    for epoch in range(first_epoch, args.epoch+1):
        # 1) Entrenamiento: contadores y metricas acumuladas de lotes efectivos.
        model.train()
        permutation = torch.randperm(len(xtr_cpu), generator=gen)
        total_loss = 0.0
        processed_train = 0
        optimizer_steps = 0
        gradient_metrics = {}
        acc_s=acc_combo=acc_sf=acc_abs=acc_sig=0.0
        progress=EpochProgress(epoch,args.epoch,'Train',trained_per_epoch)
        for start in range(0, len(xtr_cpu), args.batch):
            ids = permutation[start:start+args.batch]
            if len(ids) < 2:
                continue
            xb, yb = xtr_cpu[ids].to(device), ytr_cpu[ids].to(device)
            opt.zero_grad(set_to_none=True)
            preds = model(xb)
            loss = cp_mae_loss(preds, yb)
            if not torch.isfinite(loss):
                raise FloatingPointError(f'Loss no finita epoch {epoch}')
            # Telemetria del lote, calculada con la misma prediccion de forward.
            pred_np=preds.detach().cpu().numpy().reshape(-1)
            loc=ids.numpy()
            sc=train_sc[loc]
            sf=train_sf[loc]
            combo=sc+pred_np
            acc_s+=float(sc.sum())
            acc_combo+=float(combo.sum())
            acc_sf+=float(sf.sum())
            acc_abs+=float(np.abs(combo-sf).sum())
            acc_sig+=float(sigmoid_elements_np(pred_np,ytr[loc],args.sigmoid_temperature).sum())
            loss.backward()
            if grokfast:
                gradient_metrics = grokfast.apply(measure=(optimizer_steps + 1 == steps_per_epoch))
            opt.step()
            total_loss += loss.item() * len(ids)
            processed_train += len(ids)
            optimizer_steps += 1
            progress.display(processed_train,acc_s,acc_combo,acc_sf,acc_abs,acc_sig,
                             force=(processed_train==trained_per_epoch))
        if processed_train != trained_per_epoch or optimizer_steps != steps_per_epoch:
            raise RuntimeError(f'E{epoch}: avance de entrenamiento incompleto: '
                               f'{processed_train}/{trained_per_epoch} ejemplos, '
                               f'{optimizer_steps}/{steps_per_epoch} updates')
        schedule.step()
        # 2) Verificar TRAIN con el modelo ya actualizado, sin gradientes.
        pred_train = epoch_inference(model, xtr, ytr, train_rows, alpha, beta,
                                     args.clip, device, args.batch, epoch,
                                     args.epoch, 'Verif', args.sigmoid_temperature)
        train_sigmoid = float(sigmoid_loss(torch.from_numpy(pred_train),
                                           torch.from_numpy(ytr),
                                           args.sigmoid_temperature).item())
        train_metrics = measures(train_rows, pred_train, alpha, beta, args.clip)
        # 3) Validar el conjunto independiente.
        pred_valid = epoch_inference(model, xva, yva, val_rows, alpha, beta,
                                     args.clip, device, args.batch, epoch,
                                     args.epoch, 'Valid', args.sigmoid_temperature)
        val_sigmoid = float(sigmoid_loss(torch.from_numpy(pred_valid),
                                         torch.from_numpy(yva),
                                         args.sigmoid_temperature).item())
        valid_metrics = measures(val_rows, pred_valid, alpha, beta, args.clip)
        rec = {
            'epoch': epoch, 'train_samples_processed': processed_train,
            'train_samples_total': len(xtr_cpu),
            'train_optimizer_steps': optimizer_steps,
            'train_batch_loss': total_loss / processed_train,
            'train_batch_mae_cp': total_loss / processed_train,
            'train_verified_count': len(pred_train),
            'train_verified_sigmoid_loss': train_sigmoid,
            'train_sargon_mae_cp': train_metrics['sargon_cal']['mae_cp'],
            'train_combined_mae_cp': train_metrics['sargon_plus_nnue']['mae_cp'],
            'validation_count': len(pred_valid),
            'validation_sigmoid_loss': val_sigmoid,
            'validation_selection_mae_cp': valid_metrics['sargon_plus_nnue']['mae_cp'],
            'validation_sargon_mae_cp': valid_metrics['sargon_cal']['mae_cp'],
            'validation_combined_mae_cp': valid_metrics['sargon_plus_nnue']['mae_cp'],
            'lr': opt.param_groups[0]['lr'],
            'weight_decay': args.weight_decay,
            'generalization_gap_cp': valid_metrics['sargon_plus_nnue']['mae_cp'] - train_metrics['sargon_plus_nnue']['mae_cp'],
            'weight_l2': math.sqrt(sum(float(p.detach().square().sum().item()) for p in model.parameters())),
        }
        rec.update(gradient_metrics)
        rec['grokfast_enabled'] = gf_config['enabled']
        if grokfast:
            rec.update(grokfast_alpha=gf_config['alpha'], grokfast_beta=gf_config['beta'],
                       grokfast_updates=grokfast.updates)
        rec['train_loss'] = rec['train_batch_loss']
        rec['mae_sargon_cp'] = rec['validation_sargon_mae_cp']
        rec['mae_combined_cp'] = rec['validation_combined_mae_cp']
        with history.open('a', encoding='utf-8') as fh:
            fh.write(json.dumps(rec, ensure_ascii=False)+'\n')
        val_mae = valid_metrics['sargon_plus_nnue']['mae_cp']
        if not math.isfinite(val_mae) or not math.isfinite(rec['weight_l2']):
            raise FloatingPointError(f'E{epoch}: validación/pesos no finitos; checkpoints previos conservados')
        improved = val_mae < best
        if improved:
            best = val_mae
            best_epoch = epoch
            best_snapshot = {'format': 'picobit-residual-nnue-fp32-v1', 'version': VERSION,
                             'config': config, 'state_dict': cpu_state(model),
                             'epoch': epoch, 'validation_sigmoid_loss': val_sigmoid,
                             'validation_combined_mae_cp': val_mae,
                             'selection_criterion': 'min_validation_combined_mae_cp'}
            best_metrics = {'train': train_metrics, 'validation': valid_metrics}
            atomic_torch_save(out/'best.pt', best_snapshot)
            (out/'best_metrics.json').write_text(json.dumps(best_metrics, indent=2), encoding='utf-8')
        if epoch % CHECKPOINT_EVERY == 0 or epoch == args.epoch:
            # Format is still directly accepted by checkpoint_read/export.py.
            snapshot = {'format': 'picobit-residual-nnue-fp32-v1', 'version': VERSION,
                        'config': config, 'state_dict': cpu_state(model),
                        'epoch': epoch, 'validation_sigmoid_loss': val_sigmoid,
                        'validation_combined_mae_cp': val_mae,
                        'selection_criterion': 'periodic_completed_epoch',
                        'recovery_format': RECOVERY_FORMAT, 'run_args': run_args,
                        'data_sha256': signature, 'prepared_dataset_sha256': prepared_dataset_sha256,
                        'scheduler_origin_epoch': scheduler_origin_epoch, 'schedule_extension': schedule_extension,
                        'optimizer_state_dict': opt.state_dict(),
                        'scheduler_state_dict': schedule.state_dict(), 'rng': rng_capture(device, gen),
                        'best_snapshot': best_snapshot, 'best_metrics': best_metrics,
                        'metrics': rec, 'grokfast_config': gf_config.copy(),
                        'grokfast_state': grokfast.state_dict() if grokfast else None}
            path = out / f'epoch-{epoch:06d}.pt'
            atomic_torch_save(path, snapshot, immutable=True)
            print(f'[CHECKPOINT] epoch={epoch} MAE={val_mae:.3f}cp path={path}', flush=True)
        # Tres barras: se actualizan EN EL MISMO RENGLÓN durante la etapa y
        # sólo al 100 % dejan UNA línea final (Train, Verif y Valid).
        # El resumen identifica el checkpoint y los errores de ambas bases.
        print(f'Epoch best={best_epoch} E{epoch}/{args.epoch} '
              f'updates={optimizer_steps} '
              f'TRAIN_S_MAE={train_metrics["sargon_cal"]["mae_cp"]:.3f}cp '
              f'TRAIN_S+B_MAE={train_metrics["sargon_plus_nnue"]["mae_cp"]:.3f}cp '
              f'VALID_S_MAE={valid_metrics["sargon_cal"]["mae_cp"]:.3f}cp '
              f'VALID_S+B_MAE={valid_metrics["sargon_plus_nnue"]["mae_cp"]:.3f}cp '
              f'VALID_Sig={val_sigmoid:.6f} bestMAE={best:.3f}cp '
              f'lr={opt.param_groups[0]["lr"]:.6g}'
              + (f' wd={args.weight_decay:.6g} gap={rec["generalization_gap_cp"]:.3f}cp '
                 f'W={rec["weight_l2"]:.6g} G={rec["gradient_l2"]:.6g} '
                 f'EMA={rec["grokfast_ema_l2"]:.6g} Gmod={rec["grokfast_applied_gradient_l2"]:.6g}'
                 if grokfast else '')
              + (' *' if improved else ''), flush=True)
    print(f'✅ Entrenamiento finalizado | checkpoint={out/"best.pt"}',flush=True)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as e:
        print(f'❌ picoBit train: {type(e).__name__}: {e}',file=sys.stderr)
        raise
