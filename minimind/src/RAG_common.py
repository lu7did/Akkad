"""MiniMind RAG data contract and bounded-memory sampling, v0.1.12."""
import argparse
import hashlib
import heapq
import json
import math
import os
import random
import re
import sys
import tempfile
import time
from pathlib import Path

VERSION = '0.1.12'
ROOT = Path(__file__).resolve().parents[1]
PIECES = 'PNBRQKpnbrqk'


def positive(value):
    n = int(value)
    if n <= 0:
        raise argparse.ArgumentTypeError('must be positive')
    return n


def fen_key(record):
    """Canonical four-field expanded FEN; preserve turn, castling and EP."""
    fen = record.get('fen')
    if fen is None:
        messages = record['conversations']
        if len(messages) != 2 or [m['role'] for m in messages] != ['user', 'assistant']:
            raise ValueError('expected user/assistant conversation')
        fen = messages[0]['content']
    fields = fen.split()
    if len(fields) not in (4, 6):
        raise ValueError('expected four or six FEN fields')
    layout, turn, castle, ep = fields[:4]
    if '/' in layout:
        ranks = layout.split('/')
        if len(ranks) != 8 or any(not re.fullmatch('[1-8'+PIECES+']+', r) for r in ranks):
            raise ValueError('invalid FEN ranks')
        ranks = [''.join('.'*int(c) if c.isdigit() else c for c in r) for r in ranks]
        if any(len(r) != 8 for r in ranks):
            raise ValueError('invalid FEN rank length')
        layout = ''.join(ranks)
    if len(layout) != 64 or any(c not in PIECES+'.' for c in layout):
        raise ValueError('invalid expanded board')
    if turn not in ('w','b') or not re.fullmatch(r'-|K?Q?k?q?', castle) or not castle or not re.fullmatch(r'-|[a-h][36]', ep):
        raise ValueError('invalid turn, castling or en passant')
    return f'{layout} {turn} {castle} {ep}'


def board_from_key(key):
    import chess
    layout, turn, castle, ep = key.split()
    ranks = [re.sub(r'\.+', lambda m: str(len(m.group())), layout[i:i+8]) for i in range(0,64,8)]
    b = chess.Board('/'.join(ranks)+f' {turn} {castle} {ep} 0 1')
    if not b.is_valid():
        raise ValueError('invalid chess position')
    return b


class Progress:
    def __init__(self, name, total):
        self.name, self.total = name, total
        self.start = time.monotonic()
        self.last = -1.0
    def update(self, done, force=False):
        now = time.monotonic()
        if not force and now-self.last < .25:
            return
        self.last = now
        fraction = min(1, done/max(1,self.total))
        if self.total == 0:
            fraction = 1
        filled = int(24*fraction)
        elapsed = now-self.start
        remaining = max(0, self.total-done)*elapsed/done if done else None
        eta = '--:--' if remaining is None else f'{int(remaining)//3600:02d}:{int(remaining)//60%60:02d}'
        bar = '▓'*filled+' '*(24-filled)
        line = f'{self.name:<7} [{bar}] {fraction*100:3.0f}% {done:>10}/{self.total:<10} [{eta}]'
        try:
            print('\r'+line, end='\n' if force else '', flush=True, file=sys.stderr)
        except UnicodeEncodeError:
            print('\r'+line.replace('▓','#'), end='\n' if force else '', flush=True, file=sys.stderr)


def records(path, label='Scan'):
    """Streaming JSONL validation with byte-based scan progress."""
    total = Path(path).stat().st_size
    bar = Progress(label,total)
    with open(path,'rb') as f:
        offset = 0
        for line_no, raw in enumerate(f,1):
            offset += len(raw)
            bar.update(offset)
            if not raw.strip():
                continue
            try:
                row = json.loads(raw)
                if not isinstance(row,dict):
                    raise ValueError('expected JSON object')
                key = fen_key(row)
            except (ValueError, KeyError, TypeError, AttributeError) as exc:
                raise ValueError(f'{path}:{line_no}: {exc}') from exc
            yield key,row
    bar.update(total,True)


def unique_sample(path, n, seed):
    """Bottom-k keyed hash sampling: uniform over distinct FENs, O(n) RAM.
    Repeated FENs use their first retained record; no duplicate can enter sample.
    """
    heap, retained = [], set()
    salt = str(seed).encode()+b'\0'
    for key,row in records(path):
        if key in retained:
            continue
        rank = int.from_bytes(hashlib.blake2b(salt+key.encode(),digest_size=16).digest(),'big')
        item = (-rank,key,row)
        if len(heap)<n:
            heapq.heappush(heap,item); retained.add(key)
        elif rank < -heap[0][0]:
            old = heapq.heapreplace(heap,item); retained.remove(old[1]); retained.add(key)
    result = [(key,row) for _,key,row in heap]
    random.Random(seed).shuffle(result)
    return result


def classify(board):
    import chess
    phase = min(24,sum(w*(len(board.pieces(p,chess.WHITE))+len(board.pieces(p,chess.BLACK))) for p,w in [(chess.KNIGHT,1),(chess.BISHOP,1),(chess.ROOK,2),(chess.QUEEN,4)]))
    delta = sum(w*(len(board.pieces(p,board.turn))-len(board.pieces(p,not board.turn))) for p,w in [(chess.PAWN,100),(chess.KNIGHT,320),(chess.BISHOP,330),(chess.ROOK,500),(chess.QUEEN,900)])
    moves = list(board.legal_moves)
    if not moves or board.is_insufficient_material():
        return None
    tactical = sum(bool(board.is_capture(m) or board.gives_check(m) or m.promotion is not None) for m in moves)
    check = board.is_check()
    complexity = 'forced' if check or len(moves)<=5 else 'tactical' if tactical/len(moves)>=.30 else 'combinatorial' if len(moves)>=36 else 'quiet'
    return dict(phase='high' if phase>=18 else 'medium' if phase>=7 else 'low', phase_factor=phase, material_state='losing' if delta<=-300 else 'inferior' if delta<=-100 else 'balanced' if delta<100 else 'superior' if delta<300 else 'winning', material_delta=delta, complexity=complexity, legal_moves=len(moves), tactical_moves=tactical, tactical_density=tactical/len(moves), in_check=check)


def quotas(sizes,n,balance):
    """Capacity-constrained hybrid allocation with exact largest remainders."""
    if not 0<=balance<=1 or n<0 or n>sum(sizes.values()):
        raise ValueError('invalid quota request')
    out = dict.fromkeys(sizes,0)
    remaining=n
    while remaining:
        active=[k for k in sorted(sizes) if out[k]<sizes[k]]
        capacity=sum(sizes[k]-out[k] for k in active)
        ideal={k:remaining*((1-balance)*(sizes[k]-out[k])/capacity+balance/len(active)) for k in active}
        allocation={k:min(sizes[k]-out[k],int(ideal[k])) for k in active}
        for k,v in allocation.items(): out[k]+=v
        remaining-=sum(allocation.values())
        for k in sorted(active,key=lambda k:(-(ideal[k]-int(ideal[k])),k)):
            if not remaining: break
            if out[k]<sizes[k]: out[k]+=1; remaining-=1
    return out


def check_paths(source,outputs):
    paths=[Path(p).resolve() for p in [source,*outputs]]
    if len(set(paths))!=len(paths):
        raise ValueError('input and output paths must be distinct')
    for i,p in enumerate(paths):
        for q in paths[:i]:
            if p.exists() and q.exists() and os.path.samefile(p,q):
                raise ValueError('input and output must not refer to the same file')


def write_outputs(outputs,label):
    """Stage all outputs before replacing existing files; no append."""
    staged=[]
    total=sum(len(rows) for _,rows in outputs)
    bar=Progress(label,total); done=0
    try:
        for dest,rows in outputs:
            dest=Path(dest); dest.parent.mkdir(parents=True,exist_ok=True)
            with tempfile.NamedTemporaryFile('w',encoding='utf-8',newline='\n',dir=dest.parent,prefix='.'+dest.name+'.',suffix='.tmp',delete=False) as f:
                staged.append((Path(f.name),dest))
                for row in rows:
                    f.write(json.dumps(row,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n')
                    done+=1; bar.update(done)
                f.flush(); os.fsync(f.fileno())
        for tmp,dest in staged: os.replace(tmp,dest)
        bar.update(done,True)
    finally:
        for tmp,_ in staged: tmp.unlink(missing_ok=True)


def run(main):
    try: main()
    except (OSError,ValueError,ImportError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr); raise SystemExit(1)
    except KeyboardInterrupt:
        print('\nCancelled.',file=sys.stderr); raise SystemExit(130)
