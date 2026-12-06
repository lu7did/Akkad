from kraken_common import *
from collections import Counter

def blocks(path):
    # Preserve all six FEN fields. Never infer a move from surrounding records.
    with path.open('rb') as f:
        block=None; offset=0
        for line in f:
            offset+=len(line); s=line.decode('utf-8').strip()
            if s=='<|position-start|>':
                if block is not None: raise ValueError('Nested position marker')
                block={}
            elif s=='<|position-end|>':
                if block is None or set(block)!= {'fen','uci','san'}: raise ValueError('Malformed original corpus block')
                yield offset,block; block=None
            elif block is not None:
                for prefix,k in (('FEN: ','fen'),('Best move (UCI): ','uci'),('Best move (SAN): ','san')):
                    if s.startswith(prefix):
                        if k in block: raise ValueError('Repeated original field')
                        block[k]=s[len(prefix):]; break
                else:
                    if s: raise ValueError('Unexpected original corpus line: '+s[:80])
            elif s: raise ValueError('Unexpected data outside original block: '+s[:80])
        if block is not None: raise ValueError('Truncated original corpus')

def source_counts(total):
    # Retain both published constituents in their original relative proportions.
    n=min(total-1,max(1,round_int(Decimal(total)*Decimal(ORIGINAL[1][3])/Decimal(sum(x[3] for x in ORIGINAL))))) if total>1 else 0
    return {'woodpecker':total-n,'beaver':n}
def main():
    a=parser('Sample original Chimera without changing tokenizer').parse_args(); p=plan(a); ensure_dirs(); _,_,stoi=original_assets(); m=original_download()
    counts=source_counts(p['quotas']['chimera']['total']); excluded=known_exclusions(); stats={}; dbpath=DATA/'kraken_chimera_sample.sqlite'; db=open_db(dbpath)
    try:
        # Deterministic hash sampling over the entire published corpus with slack for exclusions.
        for source,repo,name,expected in ORIGINAL:
            path=check_meta(m['inputs'][source]); quota=counts[source]; cap=min(1.0,(quota*1.30+100)/expected); lim=int(cap*(1<<63)); seen=Counter(); bar=Progress('Convert '+path.name,path.stat().st_size,'bytes')
            for offset,raw in blocks(path):
                seen['parsed']+=1; raw_key=' '.join(raw['fen'].split()[:4]); rank=priority(raw_key,a.seed)
                if rank<lim:
                    seen['sampled']+=1
                    try: key,r=make_record(raw['fen'],raw['uci'],source,stoi)
                    except (ValueError,KeyError) as e: seen['rejected']+=1
                    else:
                        if key in excluded: seen['bk_excluded']+=1
                        elif insert(db,key,r,a.seed): seen['unique']+=1
                        else: seen['duplicate']+=1
                if seen['parsed']%10000==0: db.commit(); bar.update(offset,f'parsed={seen["parsed"]:,} eligible={seen["unique"]:,}')
            db.commit(); bar.done(f'parsed={seen["parsed"]:,} eligible={seen["unique"]:,}'); stats[source]=dict(seen,expected_published=expected,quota=quota)
            if seen['unique']<quota: raise RuntimeError(f'{source}: only {seen["unique"]} eligible for {quota}; cannot meet quota; reduce requested positions or inspect source')
        out=DATA/'chimera_original.jsonl'; export(db,[],a.seed,out,counts)
        stage_manifest('kraken_chimera_convert',p,{'original':metadata(out)},{'statistics':stats,'source_counts':counts})
    finally: db.close(); dbpath.unlink(missing_ok=True)
if __name__=='__main__': main()
