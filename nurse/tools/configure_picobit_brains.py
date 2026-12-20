"""Register the five picoBit Nurse brains from one exported quantization plan."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile

NURSE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(NURSE_ROOT/'src'))

from nurse.picobit_eval import MODES, PicoBitEvaluator


def build_brains(run, *, depth=2, qdepth=2, tmax=15000, timeout=30000):
    if depth < 1 or qdepth < 0 or tmax < 1 or timeout < 1:
        raise ValueError('Depth >= 1, QDepth >= 0, tmax/timeout > 0 are required')
    root = Path(run).expanduser().resolve(strict=True) / 'quantization'
    if not (root/'plan.json').is_file():
        raise FileNotFoundError(f'Missing quantization plan: {root/"plan.json"}')
    out = {}
    plan_hashes = set()
    for mode in MODES:
        path = root/mode/'weights.npz'
        ev = PicoBitEvaluator(path)
        if ev.mode != mode or not ev.plan_sha256:
            raise ValueError(f'{path}: wrong format or missing candidate provenance')
        plan_hashes.add(ev.plan_sha256)
        out[f'picobit-{mode}'] = {
            'type':'nurse',
            'player':'sargon-plus',
            'evaluator':{'evaluator':'picoBit','network':path.resolve().as_posix()},
            'Depth':depth,'QDepth':qdepth,'tmax':tmax,'timeout':timeout,
        }
    if len(plan_hashes) != 1:
        raise ValueError('The five candidates do not belong to the same quantization plan')
    return out


def atomic_update(path, profiles):
    path = Path(path).resolve(strict=True)
    before = path.read_bytes()
    obj = json.loads(before.decode('utf-8-sig'))
    if not isinstance(obj,dict) or not isinstance(obj.get('brains'),dict):
        raise ValueError(f'Invalid brains.json: {path}')
    if all(obj['brains'].get(k)==v for k,v in profiles.items()):
        return False
    obj['brains'].update(profiles)
    payload=(json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode('utf-8')
    fd,tmp=tempfile.mkstemp(prefix=path.name+'.',suffix='.part',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f:
            f.write(payload); f.flush(); os.fsync(f.fileno())
        if path.read_bytes()!=before:
            raise RuntimeError('brains.json changed during registration; no profiles overwritten')
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)
    return True


def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--run',required=True,help='picoBit training run containing quantization/')
    ap.add_argument('--brains',default=str(NURSE_ROOT/'etc'/'brains'/'brains.json'))
    ap.add_argument('--depth',type=int,default=2)
    ap.add_argument('--qdepth',type=int,default=2)
    ap.add_argument('--tmax',type=int,default=15000)
    ap.add_argument('--timeout',type=int,default=30000)
    ap.add_argument('--dry-run',action='store_true')
    args=ap.parse_args(argv)
    profiles=build_brains(args.run,depth=args.depth,qdepth=args.qdepth,tmax=args.tmax,timeout=args.timeout)
    if args.dry_run:
        print(json.dumps(profiles,indent=2,ensure_ascii=False))
        return 0
    changed=atomic_update(args.brains,profiles)
    print('Registered picoBit brains' if changed else 'picoBit brains already registered')
    for name,profile in profiles.items():
        print(f'{name}: {profile["evaluator"]["network"]}')
    return 0


if __name__=='__main__':
    raise SystemExit(main())
