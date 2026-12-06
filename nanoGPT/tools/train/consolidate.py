from kraken_common import *

def main():
    a=parser('Merge exact source quotas and assign disjoint stratified train/validation split').parse_args(); p=plan(a); q=p['quotas']; ensure_dirs()
    cm=require_stage('kraken_chimera_convert',p); bm=require_stage('kraken_binpack_convert',p); paths={'chimera':check_meta(cm['inputs']['original']),'binpack':check_meta(bm['inputs']['binpack'])}
    rng=random.Random(a.seed+2); streams={s:iter(records(path)) for s,path in paths.items()}; remaining={s:q[s]['total'] for s in streams}; vals={s:q[s]['val'] for s in streams}; out=DATA/'consolidated.jsonl'; tmp=out.with_suffix('.part'); bar=Progress('Consolidate 30/70 (configured)',q['total']); stats={s:{'train':0,'val':0} for s in streams}
    with tmp.open('w',encoding='utf-8',newline='\n') as f:
        for i in range(q['total']):
            s='chimera' if rng.randrange(sum(remaining.values()))<remaining['chimera'] else 'binpack'; r=next(streams[s]); split='val' if rng.randrange(remaining[s])<vals[s] else 'train'; vals[s]-=int(split=='val'); remaining[s]-=1; stats[s][split]+=1; r['split']=split; jsonline(f,r); bar.update(i+1)
        if any(next(it,None) is not None for it in streams.values()): raise RuntimeError('Excess records in a source')
    replace_file(tmp,out); stage_manifest('kraken_consolidate',p,{'consolidated':metadata(out)},{'counts':stats})
if __name__=='__main__': main()
