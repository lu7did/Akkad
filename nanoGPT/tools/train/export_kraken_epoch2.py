"""One-off export of the backed-up Kraken epoch 2 recovery checkpoint.
Run from nanoGPT/tools/train with the normal training Python environment.
Does not modify the trainer, recovery checkpoints, or final Kraken assets.
"""
import argparse
import math
import os
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from kraken_common import ASSETS, atomic_json, metadata, original_assets, read_json, check_meta
from backend import EXPECTED_CONFIG, META_SHA, MODEL_BLOB, REVISION, WEIGHTS_SHA
from train import load_model, save_pt, atomic_copy, assert_finite


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--backup', type=Path, required=True)
    a = p.parse_args()
    backup = a.backup.resolve()
    source = backup / 'recovery-a.pt'
    r = read_json(backup / 'recovery-a.json')
    state = read_json(backup / 'kraken_training.json')
    info = metadata(source)
    if info['sha256'] != r['file']['sha256'] or info['bytes'] != r['file']['bytes']:
        raise RuntimeError('Backup checkpoint integrity mismatch')
    c = r['cursor']
    if (r['version'], r['slot'], r['epoch'], r['generation'], c['phase'], c['next_step']) != (1, 'a', 2, 57, 'verify', 135087):
        raise RuntimeError('Unexpected recovery checkpoint; expected epoch 2, slot A, generation 57, phase verify')
    if (state['history'][-1]['epoch'] != 1 or r['parent_sha'] != state['latest']['sha256']
            or r['config'] != state['config'] or r['config']['parent'] != WEIGHTS_SHA
            or r['config']['model_blob'] != MODEL_BLOB):
        raise RuntimeError('Recovery parent or configuration mismatch')
    if c['done'] != r['config']['tokens']['train'] - 1 or not math.isfinite(c['loss_sum']):
        raise RuntimeError('Training cursor is not complete or loss is not finite')
    model, ck = load_model(source, 'cpu')
    expected = {k:r[k] for k in ('version', 'slot', 'generation', 'parent_sha', 'cursor')}
    if ck['epoch'] != 2 or ck['recovery'] != expected or ck['kraken_config'] != r['config']:
        raise RuntimeError('Checkpoint metadata mismatch')
    assert_finite(model.state_dict(), 'model')
    del ck
    _, meta, _ = original_assets()
    root = ASSETS / 'preview'
    root.mkdir(parents=True, exist_ok=True)
    dest = root / f"epoch-002-{info['sha256'][:12]}"
    provenance = dict(kind='kraken-finetune', preview=True, revision=REVISION,
                      model_blob=MODEL_BLOB, parent_weights=WEIGHTS_SHA,
                      best_epoch=2, source_checkpoint_sha256=info['sha256'],
                      generation=57, phase='verify', trained=True, verified=False, validated=False)
    if dest.exists():
        m = read_json(dest / 'manifest.json')
        if any(m.get(k) != v for k, v in provenance.items()):
            raise RuntimeError(f'Existing preview provenance differs; not overwritten: {dest}')
        for name in ('kraken.pt', 'meta.pkl'):
            entry = m['files'][name]
            if Path(entry['path']).resolve() != (dest / name).resolve():
                raise RuntimeError('Existing preview path mismatch')
            check_meta(entry)
        if m['files']['meta.pkl']['sha256'] != META_SHA:
            raise RuntimeError('Existing preview vocabulary mismatch')
    else:
        stage = Path(tempfile.mkdtemp(prefix='.preview-', dir=root))
        try:
            weights = save_pt(stage / 'kraken.pt', dict(model=model.state_dict(), model_args=EXPECTED_CONFIG,
                              epoch=2, parent_weights=WEIGHTS_SHA, kind='kraken-finetune'))
            atomic_copy(meta, stage / 'meta.pkl')
            vocabulary = metadata(stage / 'meta.pkl')
            if vocabulary['sha256'] != META_SHA:
                raise RuntimeError('Vocabulary mismatch')
            files = {'kraken.pt': weights, 'meta.pkl': vocabulary}
            for name, entry in files.items():
                entry['path'] = str((dest / name).resolve())
            atomic_json(stage / 'manifest.json', dict(**provenance, files=files))
            if dest.exists():
                raise RuntimeError('Preview destination appeared concurrently; no overwrite')
            os.rename(stage, dest)
        finally:
            if stage.exists():
                shutil.rmtree(stage)
    print('Epoch 2 / generation 57: trained, NOT verified or validated')
    print(f'WEIGHTS: {dest / "kraken.pt"}')
    print(f'--assets "{dest.resolve().as_posix()}"')


if __name__ == '__main__':
    main()
