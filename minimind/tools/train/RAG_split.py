"""Randomly split a unique-position sample into disjoint JSONL sets."""
import argparse
from decimal import Decimal, InvalidOperation
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from RAG_common import VERSION, positive, unique_sample, check_paths, write_outputs, run


def percent(value):
    try: x=Decimal(value.rstrip('%'))
    except InvalidOperation: raise argparse.ArgumentTypeError('invalid percentage')
    if not x.is_finite() or not 0<=x<=100: raise argparse.ArgumentTypeError('percentage must be 0..100')
    return x


def counts(n,pcts):
    exact=[Decimal(n)*p/100 for p in pcts]
    result=[int(x) for x in exact]
    for i in sorted(range(3),key=lambda i:(-(exact[i]-result[i]),i))[:n-sum(result)]: result[i]+=1
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--in',dest='src',required=True); p.add_argument('--sample',type=positive,required=True)
    for name,default in [('train','70'),('validate','20'),('audit','10')]:
        p.add_argument('--'+name,required=True); p.add_argument('--pct_'+name,type=percent,default=Decimal(default))
    p.add_argument('--seed',type=int,default=42); p.add_argument('--version',action='version',version=VERSION)
    a=p.parse_args(); pcts=[a.pct_train,a.pct_validate,a.pct_audit]
    if sum(pcts)!=100: p.error('percentages must sum to exactly 100')
    check_paths(a.src,[a.train,a.validate,a.audit]); sample=unique_sample(a.src,a.sample,a.seed)
    if len(sample)!=a.sample: raise ValueError(f'only {len(sample)} distinct positions, requested {a.sample}')
    sizes=counts(a.sample,pcts); rows=[row for _,row in sample]; start=0; outputs=[]
    for dest,n in zip([a.train,a.validate,a.audit],sizes):
        outputs.append((dest,rows[start:start+n])); start+=n
    write_outputs(outputs,'Split')
    print(f'TRAIN={sizes[0]} VALIDATE={sizes[1]} AUDIT={sizes[2]} seed={a.seed}',file=sys.stderr)

if __name__=='__main__': run(main)
