from kraken_common import *
from collections import Counter

def main():
    a=parser('Audit each consolidated record; enforce legal and unique positions').parse_args(); p=plan(a); q=p['quotas']; _,_,stoi=original_assets(); m=require_stage('kraken_consolidate',p); path=check_meta(m['inputs']['consolidated']); banned=known_exclusions(); dbpath=DATA/'kraken_corpus_audit.sqlite'; db=open_db(dbpath); counts=Counter(); hist=Counter(); bar=Progress('Audit consolidated corpus',q['total'])
    try:
        for i,r in enumerate(records(path),1):
            source=r['source']; split=r['split']; group='binpack' if source=='binpack' else 'chimera'
            if source not in ('woodpecker','beaver','binpack') or split not in ('train','val'): raise ValueError('Unknown source or split')
            if source=='binpack':
                if r['score_pov']!='side_to_move' or r['score_unit']!='binpack_raw_i16' or not isinstance(r['score'],int): raise ValueError('Invalid score provenance')
            elif r['score'] is not None: raise ValueError('Original score must be null')
            key,v=make_record(r['fen'],r['uci'],source,stoi,r['score'],r['result'],r['ply'])
            if key in banned or r['san']!=v['san'] or r['uci']!=v['uci'] or r['fen']!=v['fen']: raise ValueError('Invalid canonical record or BK leakage')
            if not db.execute('INSERT OR IGNORE INTO items VALUES (?,?,?,?)',(key,0,'seen','')).rowcount: raise ValueError('Duplicate position across sources or splits: '+key)
            counts[(group,split)]+=1; hist[(source,split,'stm_'+r['fen'].split()[1])]+=1
            if source=='binpack':
                # No conversion to CP and no sign change; raw score is STM throughout.
                score=r['score']; bucket='negative' if score<0 else 'positive' if score>0 else 'zero'; hist[(source,split,'score_raw_'+bucket)]+=1
            if i%10000==0: db.commit()
            bar.update(i)
        if sum(counts.values())!=q['total'] or any(counts[(s,t)]!=q[s][t] for s in ('chimera','binpack') for t in ('train','val')): raise ValueError('Corpus quota mismatch')
        bar.done(); stage_manifest('kraken_corpus_audit',p,{'consolidated':m['inputs']['consolidated']},{'passed':True,'counts':{'/'.join(k):v for k,v in counts.items()},'distribution':{'/'.join(k):v for k,v in hist.items()},'duplicates':0,'bk_and_published_puzzle_positions_excluded':True,'score_pov':'side_to_move; raw, unused for training'})
    finally: db.close(); dbpath.unlink(missing_ok=True)
if __name__=='__main__': main()
