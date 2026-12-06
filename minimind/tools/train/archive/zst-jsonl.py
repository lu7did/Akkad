import argparse,io,os
from pathlib import Path
import chess.pgn,zstandard
from common import ChessTokenizer,Progress,write_record,same_path,VERSION

def main():
    p=argparse.ArgumentParser(); p.add_argument('--in',dest='src',required=True); p.add_argument('--out',required=True); p.add_argument('--min-elo',type=int,default=2000); p.add_argument('--min-plies',type=int,default=10); p.add_argument('--version',action='version',version=VERSION); a=p.parse_args()
    same_path(a.src,a.out); tok=ChessTokenizer(); n=ok=0; dst=Path(a.out); dst.parent.mkdir(parents=True,exist_ok=True); tmp=dst.with_name(dst.name+'.tmp'); total=os.path.getsize(a.src); bar=Progress('PGN/ZST bytes',total)
    try:
        with open(a.src,'rb') as raw, zstandard.ZstdDecompressor().stream_reader(raw,read_across_frames=True) as stream, io.TextIOWrapper(stream,encoding='utf-8',errors='replace') as text, tmp.open('w',encoding='utf-8') as out:
            while True:
                g=chess.pgn.read_game(text)
                if g is None: break
                n+=1; bar.show(min(raw.tell(),max(0,total-1)),f'games={ok:,}')
                if g.errors or g.headers.get('Variant','Standard')!='Standard' or g.board().fen()!=chess.Board().fen() or g.headers.get('Result') not in ('1-0','0-1','1/2-1/2'): continue
                try:
                    if min(int(g.headers.get(k,0)) for k in ('WhiteElo','BlackElo'))<a.min_elo: continue
                except ValueError: continue
                moves=[m.uci() for m in g.mainline_moves()]
                if len(moves)<a.min_plies: continue
                write_record(out,tok,moves); ok+=1
        if not ok: raise ValueError('No valid complete games')
        os.replace(tmp,dst); bar.show(total,f'games={ok:,}',True); print(f'Scanned={n:,} saved={ok:,} rejected={n-ok:,} vocab={tok.vocab_size}')
    finally:
        tmp.unlink(missing_ok=True)
if __name__=='__main__': main()
