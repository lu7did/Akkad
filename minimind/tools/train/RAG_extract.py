"""Extract a stratified subset of unique, valid positions."""
import argparse
from collections import defaultdict
from pathlib import Path
import random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from RAG_common import (VERSION, positive, unique_sample, board_from_key, classify,
                        quotas, check_paths, write_outputs, Progress, run)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--in',dest='src',required=True); p.add_argument('--out',required=True)
    p.add_argument('--extract',type=positive,required=True)
    p.add_argument('--presample',type=positive,default=1_000_000)
    p.add_argument('--balance',type=float,default=.5); p.add_argument('--seed',type=int,default=42)
    p.add_argument('--dry-run',action='store_true'); p.add_argument('--version',action='version',version=VERSION)
    a=p.parse_args()
    if not 0<=a.balance<=1: p.error('--balance must be in [0,1]')
    if a.presample<a.extract: p.error('--presample must be >= --extract')
    check_paths(a.src,[a.out]); import chess
    sample=unique_sample(a.src,a.presample,a.seed)
    groups=defaultdict(list); invalid=terminal=0
    bar=Progress('Class',len(sample))
    for i,(key,row) in enumerate(sample,1):
        try: info=classify(board_from_key(key))
        except ValueError: invalid+=1; info=None
        else:
            if info is None: terminal+=1
        if info is not None:
            row=dict(row); row['stratum']=info
            groups[(info['phase'],info['material_state'],info['complexity'])].append(row)
        bar.update(i)
    bar.update(len(sample),True)
    sizes={k:len(v) for k,v in groups.items()}
    available=sum(sizes.values())
    if available<a.extract: raise ValueError(f'only {available} valid unique positions for --extract {a.extract}; increase --presample or reduce --extract (invalid={invalid}, terminal={terminal})')
    allocation=quotas(sizes,a.extract,a.balance)
    rng=random.Random(a.seed); selected=[]
    print(f'Presample={len(sample):,} eligible={available:,} invalid={invalid:,} terminal={terminal:,} balance={a.balance}',file=sys.stderr)
    for k in sorted(groups):
        print(f'{"/".join(k):35s} available={sizes[k]:8d} selected={allocation[k]:8d}',file=sys.stderr)
        selected.extend(rng.sample(groups[k],allocation[k]))
    rng.shuffle(selected)
    if not a.dry_run: write_outputs([(a.out,selected)],'Extract')
    print(f'{"DRY RUN" if a.dry_run else "Extracted"}: {len(selected):,} positions',file=sys.stderr)

if __name__=='__main__': run(main)
