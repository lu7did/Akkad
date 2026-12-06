"""Streaming Stockfish binpack conversion with a Rust decoder."""
import argparse,subprocess,tempfile,os,shutil,sys
from pathlib import Path
import chess
from common import ChessTokenizer,write_record,same_path
VERSION="0.1.3"

def entries(f):
    record={}
    for line in f:
        line=line.strip()
        if line=='e':
            if not {'fen','move','ply','result'}<=record.keys(): raise ValueError('Incomplete plain record')
            yield record; record={}
        elif line:
            k,sep,v=line.partition(' ')
            if not sep: raise ValueError('Invalid plain record: '+line)
            record[k]=v
    if record: raise ValueError('Truncated plain record')

def convert(f,dst,min_plies):
    tok=ChessTokenizer(); board=None; moves=[]; lastply=None; saved=seen=discarded=0
    with dst.open('w',encoding='utf-8') as out:
        for r in entries(f):
            seen+=1; b=chess.Board(r['fen']); ply=int(r['ply']); result=int(r['result']); m=b.parse_uci(r['move'])
            if board is None or board.fen().split()[:5]!=b.fen().split()[:5] or ply!=lastply+1 or result!=expected:
                if moves: discarded+=1
                moves=[]; board=None
                if b.fen().split()[:5]==chess.Board().fen().split()[:5] and ply==0: board=b
            if board is not None:
                if m not in board.legal_moves: raise ValueError("Illegal continuation")
                moves.append(m.uci()); board.push(m); lastply=ply; expected=-result
                # Only provably complete games: no fabricated EOS at a discontinuity.
                if board.is_game_over(claim_draw=False):
                    if len(moves)>=min_plies: write_record(out,tok,moves); saved+=1
                    moves=[]; board=None
            if seen%10000==0: print(f'\rBINPACK records={seen:,} complete={saved:,} discarded={discarded:,}',end='',flush=True)
    print(f'\nRecords={seen:,} complete={saved:,} discarded_sequences={discarded+bool(moves):,}')
    return saved

def decoder(cargo):
    manifest=Path(__file__).resolve().parent/'binpack'/'Cargo.toml'
    exe=manifest.parent/'target'/'release'/('minimind-binpack.exe' if os.name=='nt' else 'minimind-binpack')
    tool=shutil.which(cargo)
    if not tool:
        candidate=Path.home()/'.cargo'/'bin'/('cargo.exe' if os.name=='nt' else 'cargo')
        if candidate.is_file(): tool=str(candidate)
    if not tool: raise RuntimeError('Cargo not found. Install Rust with rustup, then rerun MON 2.')
    env=os.environ.copy(); env.pop('CARGO_TARGET_DIR',None)
    cmd=[tool,'build','--release','--manifest-path',str(manifest),'--target-dir',str(manifest.parent/'target')]
    if (manifest.parent/'Cargo.lock').exists(): cmd.append('--locked')
    subprocess.run(cmd,check=True,env=env)
    if not exe.is_file(): raise RuntimeError(f'Decoder not found after build: {exe}')
    return exe

def main():
    p=argparse.ArgumentParser(); p.add_argument('--in',dest='src',required=True); p.add_argument('--out',required=True); p.add_argument('--cargo',default='cargo'); p.add_argument('--min-plies',type=int,default=10); p.add_argument('--version',action='version',version=VERSION); a=p.parse_args(); same_path(a.src,a.out)
    src=Path(a.src).resolve(); dst=Path(a.out).resolve()
    if not src.is_file(): p.error(f'Input not found: {src}')
    if a.min_plies<1: p.error('--min-plies must be positive')
    dst.parent.mkdir(parents=True,exist_ok=True)
    fd,name=tempfile.mkstemp(prefix=dst.name+'.',suffix='.tmp',dir=dst.parent); os.close(fd); tmp=Path(name)
    try:
        if src.suffix.lower()=='.plain':
            with src.open('r',encoding='utf-8') as f: saved=convert(f,tmp,a.min_plies)
        else:
            exe=decoder(a.cargo)
            with subprocess.Popen([str(exe),str(src)],stdout=subprocess.PIPE,text=True,encoding='utf-8') as proc:
                try:
                    saved=convert(proc.stdout,tmp,a.min_plies)
                    if proc.wait()!=0: raise RuntimeError('Rust decoder failed')
                finally:
                    if proc.poll() is None: proc.kill(); proc.wait()
        if not saved: raise ValueError('No reconstructable complete games. Existing JSONL preserved. Use PGN for training if binpack has no complete histories.')
        os.replace(tmp,dst)
    finally: tmp.unlink(missing_ok=True)
if __name__=='__main__':
    try: main()
    except (ValueError,RuntimeError,OSError,subprocess.SubprocessError) as e:
        print(f'ERROR: {e}',file=sys.stderr); sys.exit(1)
