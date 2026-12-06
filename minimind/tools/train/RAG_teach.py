"""Enrich JSONL in place using Stockfish, with a durable resume journal."""
import argparse
import hashlib
import json
import os
import sys
import tempfile
import threading
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from RAG_common import ROOT, Progress, fen_key, positive
from RAG_retriever import StockfishRetriever, parse_board, engine_path


def fingerprint(path):
    h=hashlib.sha256(); count=0
    with open(path,'rb') as f:
        for raw in f:
            h.update(raw)
            if raw.strip(): count+=1
    return h.hexdigest(),count


def encode(obj):
    return json.dumps(obj,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n'


def teach_row(row, provider, k):
    key=fen_key(row)
    board=parse_board(row.get('fen',key))
    best=provider.analyse(board,k)
    if not best:
        raise ValueError('position has no legal moves')
    if len(best)!=min(k,board.legal_moves.count()):
        raise RuntimeError('incomplete teacher MultiPV response')
    # Existing retrieval candidates must also be evaluated, without replacing global best.
    retrieval=row.get('retrieval',[])
    if isinstance(retrieval,dict): retrieval=[retrieval]
    evaluated={r['move']:r for r in best}
    extra=[]
    import chess
    for source in retrieval:
        for candidate in source.get('candidates',[]):
            move=chess.Move.from_uci(candidate['move'])
            if move not in board.legal_moves:
                raise ValueError(f'illegal retrieval candidate: {move.uci()}')
            if move.uci() not in evaluated:
                values=provider.analyse(board,1,[move])
                if not values or values[0]['move']!=move.uci():
                    raise RuntimeError(f'no teacher score for {move.uci()}')
                value=dict(values[0],rank=None,analysis='restricted_root')
                extra.append(value); evaluated[move.uci()]=value
    # Do not imply global rank for separately analysed roots.
    return dict(source='stockfish',engine=provider.path, perspective='side_to_move',
                turn='w' if board.turn else 'b',requested_depth=provider.depth,
                timeout_ms=provider.timeout,best_move=best[0]['move'],
                candidates=[dict(r,analysis='multipv') for r in best]+extra)


def valid_teacher(row):
    t=row.get('teacher')
    return isinstance(t,dict) and bool(t.get('best_move')) and bool(t.get('candidates')) and t.get('perspective')=='side_to_move'


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--in',dest='src',required=True); p.add_argument('--engine',required=True)
    p.add_argument('--depth',type=positive,default=18); p.add_argument('--timeout',type=positive,default=20000)
    p.add_argument('--k','--K',type=positive,default=5); p.add_argument('--override',action='store_true')
    p.add_argument('--resume',action='store_true')
    p.add_argument('--threads',type=positive,default=4)
    p.add_argument('--hash',dest='hash_mb',type=positive,default=128)
    p.add_argument('--workers',type=positive,default=2)
    p.add_argument('--flush',type=positive,default=25)
    a=p.parse_args()
    path=Path(a.src).resolve()
    executable=engine_path(a.engine)
    digest,total=fingerprint(path)
    if not total: raise ValueError('empty input')
    data=ROOT/'data'; data.mkdir(parents=True,exist_ok=True)
    name=hashlib.sha256(str(path).encode()).hexdigest()[:16]
    journal=data/f'RAG_teach_{name}.resume.jsonl'
    header=dict(schema=1,input=str(path),sha256=digest,depth=a.depth,timeout=a.timeout,k=a.k,override=a.override,engine=executable)
    done=0
    if journal.exists() and a.resume:
        # Truncate only an incomplete last line after a crash; verify provenance.
        with open(journal,'r+b') as f:
            raw=f.readline()
            previous=json.loads(raw)
            if previous['input']!=str(path) or previous['sha256']!=digest:
                raise ValueError(f'resume journal does not match current input: {journal}')
            # Resume accepts completed scores even when current settings differ.
            while True:
                offset=f.tell(); raw=f.readline()
                if not raw: break
                if not raw.endswith(b'\n'):
                    f.truncate(offset); break
                entry=json.loads(raw)
                if not valid_teacher(entry): raise ValueError(f'invalid completed journal record {done+1}')
                done+=1
        if done>total: raise ValueError('journal longer than input')
    elif journal.exists():
        raise ValueError(f'pending journal {journal}; use --resume or explicitly remove it')
    else:
        with open(journal,'x',encoding='utf-8',newline='\n') as f:
            f.write(encode(header)); f.flush(); os.fsync(f.fileno())
    bar=Progress('Teach',total); bar.update(done)
    # One persistent UCI process per worker; only the main thread writes the journal.
    local=threading.local()
    providers=[]
    lock=threading.Lock()
    def evaluate(row):
        if not hasattr(local,'provider'):
            provider=StockfishRetriever(executable,a.depth,a.timeout,threads=a.threads,hash_mb=a.hash_mb)
            local.provider=provider
            with lock: providers.append(provider)
        row['teacher']=teach_row(row,local.provider,a.k)
        return row
    print(f'\nTeacher workers={a.workers} threads/worker={a.threads} hash/worker={a.hash_mb}MB flush={a.flush}',file=sys.stderr)
    pending=deque()
    written=done
    try:
        with open(path,encoding='utf-8') as src, open(journal,'a',encoding='utf-8',newline='\n') as out:
            def commit():
                nonlocal written
                row,future=pending.popleft()
                if future is not None: row=future.result()
                out.write(encode(row))
                out.flush()  # Visible to resume even between physical syncs.
                written+=1
                if (written-done)%a.flush==0: os.fsync(out.fileno())
                bar.update(written)
            pool=ThreadPoolExecutor(max_workers=a.workers)
            try:
                index=0
                for line in src:
                    if not line.strip(): continue
                    index+=1
                    if index<=done: continue
                    row=json.loads(line); fen_key(row)
                    needs=not valid_teacher(row) or (a.override and not a.resume)
                    pending.append((row,pool.submit(evaluate,row) if needs else None))
                    # Bound in-flight work and preserve the existing prefix journal format.
                    if len(pending)>=a.workers: commit()
                while pending: commit()
            finally:
                for _,future in pending:
                    if future is not None: future.cancel()
                try:
                    out.flush(); os.fsync(out.fileno())
                finally:
                    pool.shutdown(wait=True,cancel_futures=True)
    finally:
        for provider in providers: provider.close()
    # Recheck input before replacing; journal remains available on failure.
    if fingerprint(path)!=(digest,total): raise ValueError('input changed during teaching; original preserved')
    temp=None
    try:
        with tempfile.NamedTemporaryFile('wb',dir=path.parent,prefix='.'+path.name+'.',delete=False) as dst:
            temp=Path(dst.name)
            with open(journal,'rb') as f:
                next(f)
                for raw in f: dst.write(raw)
            dst.flush(); os.fsync(dst.fileno())
        os.replace(temp,path)
        journal.unlink()
    finally:
        if temp is not None: temp.unlink(missing_ok=True)
    bar.update(total,True)

if __name__=='__main__':
    try: main()
    except KeyboardInterrupt:
        print('\nInterrupted; use --resume to preserve completed evaluations.',file=sys.stderr); sys.exit(130)
    except Exception as exc:
        print(f'\nERROR: {exc}',file=sys.stderr); sys.exit(1)
