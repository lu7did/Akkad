"""Export the latest committed Kraken epoch, never the mutable best.pt."""
import argparse
import math
import os
from pathlib import Path
import shutil
import sys
import tempfile

# Run from nanoGPT/tools/train, even when this script lives in Downloads.
train_dir = Path.cwd().resolve()
if not (train_dir / 'kraken_common.py').is_file() or not (train_dir / 'train.py').is_file():
    raise SystemExit('Run from nanoGPT/tools/train in the active training environment.')
sys.path.insert(0, str(train_dir))
from kraken_common import ASSETS, CK, DATA, atomic_json, metadata, original_assets, read_json, check_meta
from backend import EXPECTED_CONFIG, META_SHA, MODEL_BLOB, REVISION, WEIGHTS_SHA
from train import atomic_copy, load_model, save_pt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-epoch', type=int, default=None)
    args = parser.parse_args()
    state = read_json(DATA / 'kraken_training.json')
    cfg = state['config']
    last = state['history'][-1]
    epoch, loss = last['epoch'], last['validate_loss']
    if type(epoch) is not int or epoch < 1 or not math.isfinite(loss):
        raise RuntimeError('Invalid committed epoch or loss')
    if args.expect_epoch is not None and args.expect_epoch != epoch:
        raise RuntimeError(f'Latest committed epoch is {epoch}, not {args.expect_epoch}; nothing exported')
    if cfg.get('parent') != WEIGHTS_SHA or cfg.get('model_blob') != MODEL_BLOB:
        raise RuntimeError('Training provenance mismatch')
    source = CK / f'epoch-{epoch:03d}.pt'
    info = state['latest']
    if Path(info['path']).resolve() != source.resolve():
        raise RuntimeError('Latest checkpoint path mismatch')
    check_meta(info)
    sha = info['sha256']
    _, meta, _ = original_assets()
    root = ASSETS / 'preview'
    root.mkdir(parents=True, exist_ok=True)
    dest = root / f'epoch-{epoch:03d}-{sha[:12]}'
    if dest.exists():
        m = read_json(dest / 'manifest.json')
        required = dict(kind='kraken-finetune', preview=True, revision=REVISION,
                        model_blob=MODEL_BLOB, parent_weights=WEIGHTS_SHA,
                        source_checkpoint_sha256=sha, best_epoch=epoch, best_loss=loss)
        if any(m.get(k) != v for k, v in required.items()):
            raise RuntimeError('Existing preview provenance mismatch; no overwrite')
        for name in ('kraken.pt', 'meta.pkl'):
            item = m['files'][name]
            if Path(item['path']).resolve() != (dest / name).resolve():
                raise RuntimeError('Existing preview path mismatch')
            check_meta(item)
        if m['files']['meta.pkl']['sha256'] != META_SHA:
            raise RuntimeError('Vocabulary mismatch')
    else:
        model, ck = load_model(source, 'cpu')
        if (ck.get('epoch') != epoch or ck.get('kraken_config') != cfg or
                ck.get('history') != state['history'] or
                ck.get('best_epoch') != state['best_epoch'] or ck.get('best_loss') != state['best_loss']):
            raise RuntimeError('Checkpoint metadata does not match committed state')
        stage = Path(tempfile.mkdtemp(prefix='.preview-', dir=root))
        try:
            weights = save_pt(stage / 'kraken.pt', dict(model={k: v.detach().cpu() for k, v in model.state_dict().items()},
                         model_args=EXPECTED_CONFIG, epoch=epoch, parent_weights=WEIGHTS_SHA, kind='kraken-finetune'))
            del model, ck
            atomic_copy(meta, stage / 'meta.pkl')
            meta_info = metadata(stage / 'meta.pkl')
            if meta_info['sha256'] != META_SHA:
                raise RuntimeError('Vocabulary mismatch')
            for name, item in (('kraken.pt', weights), ('meta.pkl', meta_info)):
                item['path'] = str((dest / name).resolve())
            # Legacy backend requires best_epoch to identify the exported model.
            # Keep the actual historical best distinct in additional metadata.
            atomic_json(stage / 'manifest.json', dict(kind='kraken-finetune', preview=True,
                revision=REVISION, model_blob=MODEL_BLOB, parent_weights=WEIGHTS_SHA,
                best_epoch=epoch, best_loss=loss, selected_epoch=epoch, selection='latest_committed',
                historical_best_epoch=state['best_epoch'], historical_best_loss=state['best_loss'],
                source_checkpoint_sha256=sha, files={'kraken.pt': weights, 'meta.pkl': meta_info}))
            if dest.exists():
                raise RuntimeError('Preview published by another process; retry')
            os.rename(stage, dest)
        finally:
            if stage.exists():
                shutil.rmtree(stage)
    print(f'Preview epoch {epoch} validate_loss={loss:.6f}; historical best epoch={state["best_epoch"]}', flush=True)
    print(f'--assets "{dest.resolve().as_posix()}"', flush=True)


if __name__ == '__main__':
    main()
