from kraken_common import *
import numpy as np

def main():
    a=parser('Tokenize full KinGPT record using the unchanged original vocabulary').parse_args(); p=plan(a); q=p['quotas']; _,meta,stoi=original_assets(); audit=require_stage('kraken_corpus_audit',p)
    if not audit['passed']: raise RuntimeError('Corpus audit did not pass')
    path=check_meta(audit['inputs']['consolidated']); names={s:DATA/(s+'.bin') for s in ('train','val')}; tmp={s:fp.with_suffix('.bin.part') for s,fp in names.items()}; counts={s:0 for s in names}; tokens={s:0 for s in names}; bar=Progress('Tokenize original format',q['total']);
    # Translate ASCII directly to original uint16 token IDs (no new vocabulary).
    table=np.full(256,65535,dtype='<u2');
    for c,i in stoi.items(): table[ord(c)]=i
    with tmp['train'].open('wb') as tr,tmp['val'].open('wb') as va:
        files={'train':tr,'val':va}; buffers={s:bytearray() for s in names}
        for i,r in enumerate(records(path),1):
            s=r['split']; b=text_record(r).encode('ascii'); ids=table[np.frombuffer(b,dtype=np.uint8)]
            if np.any(ids==65535): raise ValueError('Unknown token')
            buffers[s].extend(ids.tobytes()); tokens[s]+=len(ids); counts[s]+=1
            if len(buffers[s])>=4*1024*1024: files[s].write(buffers[s]); buffers[s].clear()
            bar.update(i)
        for s in names: files[s].write(buffers[s])
    if counts!={s:q[s] for s in names}: raise ValueError('Wrong split counts')
    for s in names: replace_file(tmp[s],names[s])
    stage_manifest('kraken_prepare',p,{s:metadata(names[s]) for s in names},{'records':counts,'tokens':tokens,'dtype':'uint16-le','tokenizer_sha256':digest(meta),'format':'KinGPT full record, blank line separator, original causal LM objective'})
if __name__=='__main__': main()
