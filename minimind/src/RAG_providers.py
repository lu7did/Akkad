"""Ordered, independently paced RAG providers. No provider can veto legality."""
import json, math, os, sys, time, threading, subprocess, queue
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from RAG_retriever import StockfishRetriever, emergency_candidates
from RAG_common import ROOT

TYPES = ('stockfish', 'chess-api', 'stockfish-online', 'sargon-plus')
URLS = {'chess-api':'https://chess-api.com/v1', 'stockfish-online':'https://stockfish.online/api/s/v2.php'}

def log(message):
    print('[RAG] '+message, file=sys.stderr, flush=True)

def integer(value):
    if isinstance(value,bool): raise ValueError('boolean score')
    n=float(value)
    if not math.isfinite(n) or n!=int(n): raise ValueError('invalid integer')
    return int(n)

def remote_rows(kind, body, fen, white, depth):
    """PicoPixie wire formats; both remote scores assumed White POV per baseline."""
    if not isinstance(body,dict): raise ValueError('expected JSON object')
    if kind=='chess-api':
        if body.get('type')!='bestmove' or body.get('fen')!=fen: raise ValueError('missing final response or FEN mismatch')
        move=body['move']; raw_cp=body.get('centipawns'); raw_eval=body.get('eval')
        actual_depth=integer(body['depth']) if body.get('depth') is not None else None
    else:
        if body.get('success') is not True: raise ValueError('unsuccessful API response')
        parts=body['bestmove'].split()
        if len(parts)<2 or parts[0]!='bestmove': raise ValueError('invalid bestmove')
        move=parts[1]; raw_cp=None; raw_eval=body.get('evaluation'); actual_depth=None
    mate=body.get('mate'); sign=1 if white else -1
    if mate is not None:
        mate=integer(mate)*sign; cp=None
        if mate==0: raise ValueError('invalid mate distance for nonterminal move')
    else:
        cp=integer(raw_cp) if raw_cp is not None else round(float(raw_eval)*100)
        cp*=sign
    return [dict(move=move,rank=1,cp=cp,mate=mate,depth=actual_depth,nodes=None,pv=[move])]

def http_rows(spec, board, k, depth, timeout):
    kind=spec['type']; url=spec.get('url',URLS[kind]); fen=board.fen(en_passant='fen')
    if urlsplit(url).scheme!='https': raise ValueError('HTTPS required')
    key=os.environ.get(spec.get('key_env',''),'') or spec.get('key','')
    query={}
    if key: query['key']=key
    headers={'Accept':'application/json','Accept-Encoding':'identity','User-Agent':'MiniMind-RAG/0.1.15'}
    data=None
    if kind=='chess-api':
        payload=dict(fen=fen,variants=min(k,5),depth=min(depth,18),maxThinkingTime=min(100,timeout,int(spec.get('thinking_time',100))),searchmoves='')
        data=json.dumps(payload).encode(); headers['Content-Type']='application/json'
    else: query.update(fen=fen,depth=min(depth,15))
    if query: url+=('&' if '?' in url else '?')+urlencode(query)
    with urlopen(Request(url,data=data,headers=headers),timeout=max(.001,timeout/1000)) as r:
        if r.status!=200: raise ValueError('unexpected HTTP status')
        raw=r.read(1048577)
    if len(raw)>1048576: raise ValueError('oversize response')
    return remote_rows(kind,json.loads(raw),fen,board.turn,depth)

def load_config(path, engine=None, depth=8, timeout=1000):
    if path is None:
        return {'k':5,'providers':[dict(type='stockfish',engine=engine,depth=depth,timeout=timeout,latency=0,throttle=0)] if engine else []}
    path=Path(path).resolve(); cfg=json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(cfg,dict) or not isinstance(cfg.get('providers'),list): raise ValueError('providers must be an array')
    k=integer(cfg.get('k',5))
    if not 1<=k<=16: raise ValueError('k must be 1..16')
    seen=set(); providers=[]
    for raw in cfg['providers']:
        s=dict(raw); kind=s.get('type')
        if kind not in TYPES or kind in seen: raise ValueError('unknown or repeated provider')
        seen.add(kind)
        for field,default in [('depth',depth),('timeout',timeout),('latency',0),('throttle',0)]:
            s[field]=integer(s.get(field,default))
            if s[field] < (1 if field in ('depth','timeout') else 0): raise ValueError('invalid '+field)
        for field in ('engine','network'):
            value=s.get(field)
            if value and not Path(value).is_absolute() and (field=='network' or '/' in value or '\\' in value or (path.parent/value).is_file()):
                s[field]=str((path.parent/value).resolve())
        if kind=='stockfish' and (not s.get('engine') or (s['engine']=='stockfish' and engine)): s['engine']=engine or 'stockfish'
        if kind=='sargon-plus':
            if not s.get('network'): raise ValueError('sargon-plus requires network (GRMP0001 Grumpy/Bashful)')
            s['qdepth']=integer(s.get('qdepth',2))
            if s['qdepth']<0: raise ValueError('invalid qdepth')
        if kind=='chess-api':
            s['thinking_time']=integer(s.get('thinking_time',100))
            if not 1<=s['thinking_time']<=100: raise ValueError('thinking_time must be 1..100')
        providers.append(s)
    return dict(k=k,providers=providers)

class ProviderChain:
    def __init__(self,config,clock=time.monotonic):
        self.k=config['k']; self.specs=config['providers']; self.clock=clock
        self.states=[dict(last=None,guard=0.,lock=threading.Lock(),engine=None) for _ in self.specs]
        self.closed=threading.Event()

    def call(self,s,state,board,k,depth,timeout,roots,nodes=None,mate=None):
        kind=s['type']
        if kind=='stockfish':
            obj=state['engine']
            if obj is None: obj=state['engine']=StockfishRetriever(s['engine'],depth,timeout)
            obj.depth=depth; obj.timeout=timeout
            # The python-chess protocol timeout applies in addition to search time.
            if obj.engine is not None: obj.engine.timeout=max(.001,timeout/1000)
            return obj.analyse(board,k,root_moves=roots,nodes=nodes,mate=mate)
        if kind=='sargon-plus':
            command=[sys.executable,str(Path(__file__).with_name('RAG_sargon.py')),'--fen',board.fen(en_passant='fen'),'--network',s['network'],'--depth',str(depth),'--timeout',str(timeout),'--k',str(k),'--qdepth',str(s.get('qdepth',2))]
            if roots is not None: command+=['--root-moves',*[m.uci() for m in roots]]
            p=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',timeout=max(.001,timeout/1000),check=True)
            return json.loads(p.stdout)
        return http_rows(s,board,k,depth,timeout)

    def _worker(self,s,state,board,k,depth,timeout,roots,out,nodes,mate):
        kind=s['type']
        try:
            rows=self.call(s,state,board,k,depth,timeout,roots,nodes,mate)
            if rows: state['guard']=0.
        except HTTPError as exc:
            if 400<=exc.code<500: state['guard']=self.clock()+s['throttle']/1000
            log(f'{kind} HTTP {exc.code}'); rows=None
        except Exception as exc:
            log(f'{kind} failed: {type(exc).__name__}'); rows=None
        finally:
            try:
                if self.closed.is_set() and state['engine'] is not None: state['engine'].close()
            finally: state['lock'].release()
            out.put(rows)

    def retrieve(self,board,k=None,deadline=None,stop=None,roots=None,depth_limit=None,nodes=None,mate=None):
        import chess
        started=self.clock(); k=self.k if k is None else k
        if not 1<=k<=16: raise ValueError('k must be 1..16')
        allowed=set(board.legal_moves) if roots is None else set(roots)&set(board.legal_moves)
        def result(source,rows):
            return dict(source=source,perspective='side_to_move',turn='w' if board.turn else 'b',candidates=rows,elapsed_ms=round((self.clock()-started)*1000,3))
        if not allowed: return result('terminal',[])
        for s,state in zip(self.specs,self.states):
            now=self.clock(); kind=s['type']
            if (nodes is not None or mate is not None) and kind!='stockfish':
                log(f'{kind} skipped: unsupported go limit'); continue
            if self.closed.is_set() or (stop is not None and stop.is_set()): break
            if deadline is not None and now>=deadline: break
            if not state['lock'].acquire(False):
                log(f'{kind} skipped: in flight'); continue
            if now<state['guard'] or (state['last'] is not None and now-state['last']<s['latency']/1000):
                state['lock'].release(); log(f'{kind} skipped: pacing'); continue
            timeout=s['timeout'] if deadline is None else min(s['timeout'],max(1,int((deadline-now)*1000)))
            depth=min(s['depth'],depth_limit) if depth_limit else s['depth']
            state['last']=now
            out=queue.Queue(maxsize=1)
            # Each slot owns its lock until its actual I/O ends, even after a caller timeout.
            thread=threading.Thread(target=self._worker,args=(s,state,board.copy(),k,depth,timeout,list(allowed) if roots is not None else None,out,nodes,mate),daemon=True)
            thread.start(); until=time.monotonic()+timeout/1000; rows=None
            while not self.closed.is_set() and not (stop is not None and stop.is_set()):
                remaining=until-time.monotonic()
                if remaining<=0: log(f'{kind} deadline'); break
                try: rows=out.get(timeout=min(.02,remaining)); break
                except queue.Empty: pass
            if rows:
                valid=[]; seen=set()
                for row in rows:
                    try: move=chess.Move.from_uci(row['move'])
                    except (ValueError,KeyError,TypeError): continue
                    if move in allowed and move not in seen:
                        seen.add(move); valid.append(dict(row,rank=len(valid)+1))
                if valid: return result(kind,valid[:k])
                log(f'{kind} returned no usable moves')
        rows=[r for r in emergency_candidates(board,max(k,board.legal_moves.count())) if r['move'] in {m.uci() for m in allowed}][:k]
        for i,r in enumerate(rows,1): r['rank']=i
        return result('legal_fallback',rows)

    def close(self):
        self.closed.set()
        for state in self.states:
            if state['lock'].acquire(False):
                try:
                    if state['engine'] is not None: state['engine'].close()
                finally: state['lock'].release()
            elif state['engine'] is not None and state['engine'].engine is not None:
                # close() on SimpleEngine is thread-safe and interrupts pending UCI calls.
                try: state['engine'].engine.close()
                except Exception: pass
