"""Export the last committed best Kraken epoch for inference without altering MON 9/10."""
import argparse
import math
import os
import shutil
import tempfile
from pathlib import Path

from kraken_common import ASSETS, CK, DATA, atomic_json, digest, metadata, original_assets, read_json, check_meta
from backend import EXPECTED_CONFIG, META_SHA, MODEL_BLOB, REVISION, WEIGHTS_SHA
from train import atomic_copy, load_model, save_pt


def export_preview():
    # The trainer publishes this small state atomically after saving epoch-NNN.pt.
    # Do NOT read best.pt: on Windows a reader could prevent its atomic replacement.
    state_path = DATA / 'kraken_training.json'
    if not state_path.is_file():
        raise RuntimeError('No completed Kraken epoch yet (missing kraken_training.json).')
    state = read_json(state_path)
    epoch = state['best_epoch']
    cfg = state['config']
    if type(epoch) is not int or epoch < 1 or cfg.get('parent') != WEIGHTS_SHA or cfg.get('model_blob') != MODEL_BLOB:
        raise RuntimeError('Invalid Kraken training state or parent provenance')
    if not math.isfinite(state['best_loss']) or not any(r['epoch'] == epoch and r['validate_loss'] == state['best_loss'] for r in state['history']):
        raise RuntimeError('Best epoch is not in committed validation history')
    source = CK / f'epoch-{epoch:03d}.pt'
    if not source.is_file():
        raise RuntimeError(f'Completed epoch checkpoint is missing: {source}')
    # The epoch file is immutable within this run, even if a newer best is published.
    source_info = metadata(source)
    if state['history'][-1]['epoch'] == epoch and state['latest']['sha256'] != source_info['sha256']:
        raise RuntimeError('Latest epoch checksum differs from committed state')
    _, meta, _ = original_assets()
    root = ASSETS / 'preview'
    root.mkdir(parents=True, exist_ok=True)
    dest = root / f'epoch-{epoch:03d}-{source_info["sha256"][:12]}'
    if dest.exists():
        m = read_json(dest / 'manifest.json')
        if (m.get('kind') != 'kraken-finetune' or m.get('preview') is not True or m.get('revision') != REVISION
                or m.get('model_blob') != MODEL_BLOB or m.get('parent_weights') != WEIGHTS_SHA
                or m.get('source_checkpoint_sha256') != source_info['sha256'] or m.get('best_epoch') != epoch):
            raise RuntimeError('Existing preview provenance differs; no overwrite')
        for name in ('kraken.pt', 'meta.pkl'):
            info = m['files'][name]
            if Path(info['path']).resolve() != (dest / name).resolve():
                raise RuntimeError('Existing preview path mismatch')
            check_meta(info)
        if m['files']['meta.pkl']['sha256'] != META_SHA:
            raise RuntimeError('Existing preview vocabulary mismatch')
        print(f'Reuse preview epoch {epoch} (validate loss={state["best_loss"]:.6f})', flush=True)
        return dest
    model, ck = load_model(source, 'cpu')
    if (ck.get('epoch') != epoch or ck.get('best_epoch') != epoch or ck.get('best_loss') != state['best_loss']
            or ck.get('kraken_config') != cfg):
        raise RuntimeError('Epoch checkpoint does not match committed best state')
    # A staging directory makes the entire bundle visible only after successful export.
    stage = Path(tempfile.mkdtemp(prefix='.preview-', dir=root))
    try:
        weights = save_pt(stage / 'kraken.pt', dict(model={k:v.detach().cpu() for k,v in model.state_dict().items()}, model_args=EXPECTED_CONFIG,
                          epoch=epoch, parent_weights=WEIGHTS_SHA, kind='kraken-finetune'))
        del model, ck
        atomic_copy(meta, stage / 'meta.pkl')
        meta_info = metadata(stage / 'meta.pkl')
        if meta_info['sha256'] != META_SHA:
            raise RuntimeError('Vocabulary copy differs')
        for name, info in (('kraken.pt', weights), ('meta.pkl', meta_info)):
            info['path'] = str((dest / name).resolve())
        atomic_json(stage / 'manifest.json', dict(kind='kraken-finetune', preview=True, revision=REVISION, model_blob=MODEL_BLOB,
                    parent_weights=WEIGHTS_SHA, best_epoch=epoch, best_loss=state['best_loss'], source_checkpoint_sha256=source_info['sha256'],
                    files={'kraken.pt': weights, 'meta.pkl': meta_info}))
        # Same filesystem; never publish half-written weights or replace another preview.
        if dest.exists():
            raise RuntimeError('Preview already published by another process; retry to reuse it')
        os.rename(stage, dest)
    finally:
        if stage.exists():
            shutil.rmtree(stage)
    print(f'Exported preview epoch {epoch} (validate loss={state["best_loss"]:.6f}) on CPU', flush=True)
    return dest


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    dest = export_preview()
    print(f'--assets "{dest.resolve().as_posix()}"', flush=True)


if __name__ == '__main__':
    main()
