"""Kraken: shared paths, progress, manifests and chess records."""
import argparse, hashlib, json, math, os, random, sys, time, shutil, sqlite3
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/'data'; RAW=DATA/'raw'; ASSETS=ROOT/'assets'/'kraken'; CK=ASSETS/'checkpoints'; HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'src'))
# Data/checkpoint plan schema unchanged by the v0.1.33 telemetry-only release.
VERSION='0.1.32'
T78='T78-aug2022-bestmove-12tb7p.binpack'
KAGGLE='https://www.kaggle.com/api/v1/datasets/download/linrock/nn-bc24c101ada0-test78-aug2022-bestmove-12tb7p'
ORIGINAL=[('woodpecker','ethanjtang/GAMBIT-lichess-puzzle-positions','training-puzzle-positions.txt',13341057),('beaver','ethanjtang/GAMBIT-stockfish18-selfplay','sf18_selfplay_unique-position-bestmove-pairs.txt',54681)]

from kraken_progress import Progress, duration

def atomic_json(p,obj):
    p=Path(p); p.parent.mkdir(parents=True,exist_ok=True); q=p.with_suffix(p.suffix+'.part'); q.write_text(json.dumps(obj,indent=2,ensure_ascii=True,allow_nan=False)+'\n',encoding='utf-8'); os.replace(q,p)
def read_json(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def digest(p,label='SHA256'):
    p=Path(p); h=hashlib.sha256(); n=0; bar=Progress(label+' '+p.name,p.stat().st_size,'bytes')
    with p.open('rb') as f:
        for b in iter(lambda:f.read(4*1024*1024),b''): h.update(b); n+=len(b); bar.update(n)
    if n==0: bar.done()
    return h.hexdigest()
def metadata(p,hash_=None):
    p=Path(p); return dict(path=str(p.resolve()),bytes=p.stat().st_size,sha256=hash_ or digest(p))
def check_meta(m):
    p=Path(m['path']);
    if not p.is_file() or p.stat().st_size!=m['bytes'] or digest(p)!=m['sha256']: raise RuntimeError('Missing/changed artifact: '+str(p))
    return p

def round_int(n): return int(Decimal(str(n)).quantize(Decimal('1'),rounding=ROUND_HALF_UP))
def quotas(n,new_fraction,val_fraction):
    if n<2 or not 0<new_fraction<1 or not 0<val_fraction<1: raise ValueError('positions >=2 and fractions strictly between 0 and 1 required')
    new=round_int(Decimal(n)*Decimal(str(new_fraction))); old=n-new
    val=round_int(Decimal(n)*Decimal(str(val_fraction))); vn=round_int(Decimal(val)*Decimal(new)/Decimal(n)); vo=val-vn
    if min(old,new,vo,vn,old-vo,new-vn)<1: raise ValueError('each source/split must have at least one record; increase positions')
    return {'chimera':{'train':old-vo,'val':vo,'total':old},'binpack':{'train':new-vn,'val':vn,'total':new},'total':n,'train':n-val,'val':val}
def parser(desc):
    p=argparse.ArgumentParser(description=desc); p.add_argument('--positions',type=int,default=10_000_000); p.add_argument('--new-fraction',type=float,default=.7); p.add_argument('--val-fraction',type=float,default=.2); p.add_argument('--seed',type=int,default=42); return p
def plan(a): return dict(version=VERSION,seed=a.seed,quotas=quotas(a.positions,a.new_fraction,a.val_fraction))
def ensure_dirs():
    if ASSETS.resolve()==(ROOT/'assets'/'chimera').resolve() or (ROOT/'assets'/'chimera').resolve() in CK.resolve().parents:
        raise RuntimeError('Kraken destination overlaps immutable Chimera assets')
    for d in (DATA,RAW,ASSETS,CK): d.mkdir(parents=True,exist_ok=True)
def stage_manifest(name,p,inputs,extra=None):
    m=dict(plan=p,inputs=inputs,**(extra or {})); atomic_json(DATA/(name+'.json'),m); return m
def require_stage(name,p):
    m=read_json(DATA/(name+'.json'))
    if m['plan']!=p: raise RuntimeError(f'{name}: incompatible parameters; rerun previous MON')
    return m

def canonical_key(board): return ' '.join(board.fen(en_passant='legal').split()[:4])
def keyhash(key): return hashlib.blake2b(key.encode('ascii'),digest_size=16).digest()
def priority(key,seed): return int.from_bytes(hashlib.blake2b(f'{seed}|{key}'.encode('ascii'),digest_size=8).digest(),'big')>>1

def text_record(r): return '<|position-start|>\nFEN: '+r['fen']+'\nBest move (UCI): '+r['uci']+'\nBest move (SAN): '+r['san']+'\n<|position-end|>\n\n'
def original_assets():
    from backend import ASSETS as CHIMERA, WEIGHTS, WEIGHTS_SHA,META_SHA,MODEL_BLOB,UPSTREAM,git_blob,vocab
    for p,expected in ((CHIMERA/WEIGHTS,WEIGHTS_SHA),(CHIMERA/'meta.pkl',META_SHA)):
        if not p.is_file() or digest(p,'Protect Chimera')!=expected: raise RuntimeError('Chimera asset absent or altered: '+str(p)+'; use existing run_setup.ps1 separately')
    if git_blob((UPSTREAM/'model.py').read_bytes())!=MODEL_BLOB: raise RuntimeError('Upstream model differs from pinned nanoGPT')
    return CHIMERA/WEIGHTS,CHIMERA/'meta.pkl',vocab(CHIMERA/'meta.pkl')[0]

def make_record(fen,uci,source,stoi,score=None,result=None,ply=None):
    import chess
    from backend import prompt
    b=chess.Board(fen)
    if not b.is_valid(): raise ValueError('invalid standard position')
    m=b.parse_uci(uci) # python-chess normalizes standard castling king-to-rook too
    if m not in b.legal_moves: raise ValueError('illegal move')
    r=dict(fen=b.fen(en_passant='fen'),uci=b.uci(m,chess960=False),san=b.san(m),source=source,score=score,score_pov='side_to_move' if score is not None else None,score_unit='binpack_raw_i16' if score is not None else None,result=result,ply=ply)
    if len(prompt(r['fen'])+r['uci']+'\n')-1>128: raise ValueError('prompt context exceeds 128')
    if any(c not in stoi for c in text_record(r)): raise ValueError('record outside original tokenizer')
    return canonical_key(b),r

def records(path):
    with open(path,'r',encoding='utf-8') as f:
        for line in f:
            yield json.loads(line)
def jsonline(f,r): f.write(json.dumps(r,separators=(',',':'),ensure_ascii=True,allow_nan=False)+'\n')
def replace_file(tmp,final): os.replace(tmp,final)
def open_db(p):
    p=Path(p); p.unlink(missing_ok=True); db=sqlite3.connect(p); db.execute('PRAGMA journal_mode=OFF'); db.execute('PRAGMA synchronous=OFF'); db.execute('PRAGMA temp_store=FILE'); db.execute('CREATE TABLE items (key TEXT PRIMARY KEY, priority INTEGER NOT NULL, source TEXT NOT NULL, row TEXT NOT NULL) WITHOUT ROWID'); db.execute('CREATE INDEX ordering ON items(source,priority,key)'); return db

def insert(db,key,r,seed):
    return db.execute('INSERT OR IGNORE INTO items VALUES (?,?,?,?)',(key,priority(key,seed),r['source'],json.dumps(r,separators=(',',':')))).rowcount

def export(db,paths,seed,output,counts):
    # SQL orders by a deterministic hash, independently of source file/game ordering.
    tmp=output.with_suffix('.part'); total=sum(counts.values()); bar=Progress('Export '+output.name,total); n=0
    with tmp.open('w',encoding='utf-8',newline='\n') as f:
        for source,count in counts.items():
            q=db.execute('SELECT row FROM items WHERE source=? ORDER BY priority,key LIMIT ?', (source,count)); k=0
            for (row,) in q: f.write(row+'\n'); k+=1; n+=1; bar.update(n)
            if k!=count: raise RuntimeError(f'{source}: only {k} unique eligible positions of {count}; no silent change in ratio')
    replace_file(tmp,output)

def bk_keys():
    import chess
    from bk_cases import EPD
    return {canonical_key(chess.Board.from_epd(s)[0]) for s in EPD.splitlines()}


def original_download():
    # Download manifests are independent of sample size/split settings.
    return read_json(DATA/'kraken_chimera_download.json')

def known_exclusions():
    import chess
    keys=bk_keys(); files=original_download().get('validation',{})
    if not files: raise RuntimeError('Original held-out puzzle files missing; rerun MON 2')
    total=sum(m['bytes'] for m in files.values()); bar=Progress('Index original held-out puzzles and BK',total,'bytes'); n=0
    for m in files.values():
        path=Path(m['path']); h=hashlib.sha256()
        with path.open('rb') as f:
            for raw in f:
                n+=len(raw); h.update(raw)
                if raw.startswith(b'FEN: '): keys.add(canonical_key(chess.Board(raw[5:].decode('utf-8').strip())))
                bar.update(n)
        if h.hexdigest()!=m['sha256']: raise RuntimeError('Changed validation source: '+str(path))
    print(f'Excluded {len(keys):,} unique held-out/BK FEN keys',flush=True)
    return keys
