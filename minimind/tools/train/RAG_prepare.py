"""Sample positions uniformly without replacement from a JSONL."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from RAG_common import VERSION, positive, unique_sample, check_paths, write_outputs, run


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--in',dest='src',required=True); p.add_argument('--out',required=True)
    p.add_argument('--sample',type=positive,required=True); p.add_argument('--seed',type=int,default=42)
    p.add_argument('--version',action='version',version=VERSION); a=p.parse_args()
    check_paths(a.src,[a.out]); sample=unique_sample(a.src,a.sample,a.seed)
    if len(sample)!=a.sample: raise ValueError(f'only {len(sample)} distinct positions, requested {a.sample}')
    write_outputs([(a.out,[row for _,row in sample])],'Prepare')

if __name__=='__main__': run(main)
