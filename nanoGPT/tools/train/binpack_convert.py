from kraken_common import *
from collections import Counter
import subprocess, struct

def chunk_offsets(path):
    total=path.stat().st_size; bar=Progress('Index '+path.name,total,'bytes'); offsets=[]
    with path.open('rb') as f:
        pos=0
        while pos<total:
            h=f.read(8)
            if len(h)!=8 or h[:4]!=b'BINP': raise ValueError(f'Invalid binpack header at byte {pos}')
            n=struct.unpack('<I',h[4:])[0]
            if not n or pos+8+n>total: raise ValueError(f'Incomplete binpack chunk at {pos}')
            offsets.append(pos); pos+=8+n; f.seek(pos); bar.update(pos)
    return offsets

def build_decoder():
    # All build products/logs in data; source stays under tools/train.
    target=DATA/'kraken_build'; log=DATA/'kraken_cargo.log'; bar=Progress('Build Rust decoder',1,'build')
    with log.open('w',encoding='utf-8') as f:
        # Cargo emits its own dependency/build progress (duration not known in advance).
        p=subprocess.Popen(['cargo','build','--release','--manifest-path',str(HERE/'binpack/Cargo.toml'),'--target-dir',str(target)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
        for line in p.stdout:
            f.write(line); f.flush(); bar.update(0,'Cargo output: kraken_cargo.log')
        if p.wait(): raise RuntimeError('Rust build failed; see '+str(log))
    bar.done(); exe=target/'release'/('kraken-binpack.exe' if os.name=='nt' else 'kraken-binpack')
    if not exe.is_file(): raise RuntimeError('Rust executable not found')
    return exe

def main():
    a=parser('Decode a random chunk sample of the single selected binpack').parse_args(); p=plan(a); ensure_dirs(); _,_,stoi=original_assets()
    m=read_json(DATA/'kraken_binpack_download.json'); path=check_meta(m['inputs']['binpack']); cm=require_stage('kraken_chimera_convert',p); original=check_meta(cm['inputs']['original']); excluded=known_exclusions(); quota=p['quotas']['binpack']['total']; exe=build_decoder()
    offsets=chunk_offsets(path); random.Random(a.seed).shuffle(offsets); dbpath=DATA/'kraken_binpack_sample.sqlite'; db=open_db(dbpath); stats=Counter(); proc=None
    try:
        # Original source has precedence; prevent duplicates across splits and sources.
        import chess
        bar=Progress('Index original exclusions',p['quotas']['chimera']['total'])
        for i,r in enumerate(records(original),1):
            key=canonical_key(chess.Board(r['fen'])); db.execute('INSERT OR IGNORE INTO items VALUES (?,?,?,?)',(key,0,'excluded',''))
            if i%10000==0: db.commit(); bar.update(i)
        db.commit(); bar.done()
        bar=Progress('Convert '+path.name,quota); log=DATA/'kraken_decoder.log'
        with log.open('w',encoding='utf-8') as err:
            proc=subprocess.Popen([str(exe),str(path)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err,text=True,encoding='utf-8',bufsize=1)
            for offset in offsets:
                proc.stdin.write(str(offset)+'\n'); proc.stdin.flush(); stats['chunks']+=1
                for line in proc.stdout:
                    if line.rstrip('\n')=='END': break
                    fen,uci,score,ply,result=line.rstrip('\n').split('\t'); stats['decoded']+=1
                    if stats['unique']>=quota: continue # drain the last chunk before quitting
                    score,ply,result=int(score),int(ply),int(result)
                    if score==-32768 or score==32767 or result not in (-1,0,1): stats['invalid_score_or_result']+=1; continue
                    try: key,r=make_record(fen,uci,'binpack',stoi,score,result,ply)
                    except (ValueError,KeyError): stats['invalid_position_or_move']+=1; continue
                    if key in excluded: stats['bk_excluded']+=1; continue
                    if insert(db,key,r,a.seed+1): stats['unique']+=1
                    else: stats['duplicate']+=1
                    if stats['decoded']%1000==0: bar.update(stats['unique'],f'decoded={stats["decoded"]:,} chunks={stats["chunks"]:,}/{len(offsets):,}')
                else: raise RuntimeError('Decoder terminated before END; see '+str(log))
                db.commit();
                if stats['unique']<quota: bar.update(stats['unique'])
                if stats['unique']==quota: break
            proc.stdin.write('quit\n'); proc.stdin.flush(); proc.stdin.close()
            if proc.wait()!=0: raise RuntimeError('Binpack decoder failed; see '+str(log))
        if stats['unique']!=quota: raise RuntimeError(f'Only {stats["unique"]} eligible unique binpack rows of {quota}; no substitution of source')
        bar.done(f'decoded={stats["decoded"]:,} chunks={stats["chunks"]:,}'); out=DATA/'binpack_positions.jsonl'; export(db,[],a.seed,out,{'binpack':quota}); stage_manifest('kraken_binpack_convert',p,{'binpack':metadata(out)},{'statistics':dict(stats),'raw_binpack':m['inputs']['binpack'],'sampling':'seeded random chunk order; unique FEN4; first quota legal records; not uniform independent positions'})
    finally:
        if proc is not None and proc.poll() is None: proc.kill(); proc.wait()
        db.close(); dbpath.unlink(missing_ok=True)
if __name__=='__main__': main()
