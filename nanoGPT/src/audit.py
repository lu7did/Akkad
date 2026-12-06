"""Independent shallow Stockfish audit. Never contributes moves to production.

One reference search at a time, full allowed-domain MultiPV. Busy, partial,
failed and cancelled observations are recorded, not silently counted as misses.
The writer is separate from UCI and inference. JSON is appended atomically
under an interprocess lock so successive Nurse processes preserve observations.
"""
import json, math, os, queue, statistics, tempfile, threading, time, uuid
from contextlib import contextmanager
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime, timezone

SCHEMA=1
PATH=Path(__file__).resolve().parents[1]/'data'/'nanoGPT_audit.json'

def utc(): return datetime.now(timezone.utc).isoformat()

def dist(values):
    if not values: return {'n':0,'mean':None,'median':None,'p90':None,'min':None,'max':None,'histogram':{},'cdf_pct':{}}
    x=sorted(values)
    # Signed centipawn bins; negative differences are preserved, not clipped.
    bounds=[0,10,25,50,100,200,500]
    h=Counter()
    for v in x:
        if v<0: key='negative'
        elif v==0: key='0'
        else:
            key=next((f'({a},{b}]' for a,b in zip(bounds,bounds[1:]) if a<v<=b),'(500,+inf)')
        h[key]+=1
    return dict(n=len(x),mean=statistics.fmean(x),median=statistics.median(x),p90=x[math.ceil(.9*len(x))-1],min=x[0],max=x[-1],histogram=dict(h),cdf_pct={str(b):100*sum(v<=b for v in x)/len(x) for b in bounds})

def cp(row):
    return row.get('cp') if row.get('mate') is None and not row.get('lowerbound') and not row.get('upperbound') else None

def compare(roots,logp,ref,k):
    """Both rankings must cover exactly the same allowed move set.
    CP is always reference SF's side-to-move score; neural logp is not CP.
    """
    n=len(roots); domain=set(roots)
    if not n or len(domain)!=n or set(logp)!=domain or any(not math.isfinite(v) for v in logp.values()): raise ValueError('incomplete neural ranking')
    sf=[r['move'] for r in ref]
    if len(sf)!=n or set(sf)!=domain: raise ValueError('incomplete reference ranking')
    neural=sorted(logp,key=lambda m:(-logp[m],m)); sr={m:i for i,m in enumerate(sf,1)}; sfrows={r['move']:r for r in ref}
    high=max(logp.values()); z=sum(math.exp(v-high) for v in logp.values())
    bestcp=cp(ref[0]); pairs=[]
    for i,m in enumerate(neural,1):
        row=sfrows[m]; c=cp(row)
        pairs.append(dict(move=m,neural_rank=i,sf_rank=sr[m],rank_delta=sr[m]-i,logp=logp[m],probability_given_domain=math.exp(logp[m]-high)/z,cp=row.get('cp'),mate=row.get('mate'),depth=row.get('depth'),lowerbound=bool(row.get('lowerbound')),upperbound=bool(row.get('upperbound')),cp_gap_to_sf_best=bestcp-c if bestcp is not None and c is not None else None))
    # Compute every prefix without repeatedly constructing intersections.
    a=set(); b=set(); overlap=0; best_rank=n+1; curve=[]
    for i,(m,s) in enumerate(zip(neural,sf),1):
        a.add(m); b.add(s)
        if m==s: overlap+=1
        else: overlap+=int(m in b)+int(s in a)
        best_rank=min(best_rank,sr[m]); best=ref[best_rank-1]; c=cp(best)
        curve.append(dict(k=i,overlap=overlap,overlap_pct=100*overlap/i,sf_best_in_neural_top_k=best_rank==1,best_sf_rank_in_neural_top_k=best_rank,cp_gap_best_in_top_k=bestcp-c if bestcp is not None and c is not None else None))
    rho=1-6*sum(p['rank_delta']**2 for p in pairs)/(n*(n*n-1)) if n>1 else None
    selected=curve[k-1] if k else None
    return dict(n=n,k=k,sf_best=sf[0],neural_best=neural[0],sf_best_neural_rank=neural.index(sf[0])+1,neural_best_sf_rank=sr[neural[0]],spearman_ordinal=rho,selected_k=selected,curve=curve,moves=pairs,cp_gap_neural_top1=pairs[0]['cp_gap_to_sf_best'])

def summarize(records):
    status=Counter(r.get('status','unknown') for r in records); valid=[r for r in records if r.get('comparison') is not None]
    byk=defaultdict(list); selected=defaultdict(list); rank_gaps=Counter(); neural_best_ranks=Counter(); sf_best_ranks=Counter(); rhos=[]; gaps=[]; selected_gaps=[]; all_gaps=[]; by_rank=defaultdict(list); emitted_gaps=[]; emitted_sources=Counter()
    for r in records:
        emitted=(r.get('game') or {}).get('emitted') or {}
        emitted_sources[emitted.get('source','not_emitted_or_unavailable')]+=1
    for r in valid:
        c=r['comparison']
        for v in c['curve']: byk[v['k']].append(v)
        if c['selected_k']: selected[str(r['k_requested'])].append(c['selected_k'])
        neural_best_ranks[str(c['neural_best_sf_rank'])]+=1; sf_best_ranks[str(c['sf_best_neural_rank'])]+=1
        for m in c['moves']:
            rank_gaps[str(abs(m['rank_delta']))]+=1
            if m['cp_gap_to_sf_best'] is not None:
                all_gaps.append(m['cp_gap_to_sf_best']); by_rank[m['neural_rank']].append(m['cp_gap_to_sf_best'])
        emitted=(r.get('game') or {}).get('emitted') or {}
        move=next((m for m in c['moves'] if m['move']==emitted.get('move')),None)
        if move and move['cp_gap_to_sf_best'] is not None: emitted_gaps.append(move['cp_gap_to_sf_best'])
        if c['spearman_ordinal'] is not None: rhos.append(c['spearman_ordinal'])
        if c['cp_gap_neural_top1'] is not None: gaps.append(c['cp_gap_neural_top1'])
        if c['selected_k'] and c['selected_k']['cp_gap_best_in_top_k'] is not None: selected_gaps.append(c['selected_k']['cp_gap_best_in_top_k'])
    def stats(rows):
        return dict(n=len(rows),mean_overlap_pct=statistics.fmean(v['overlap_pct'] for v in rows),sf_best_coverage_pct=100*sum(v['sf_best_in_neural_top_k'] for v in rows)/len(rows),mean_effective_k=statistics.fmean(v['k'] for v in rows),cp_gap_best_in_top_k=dist([v['cp_gap_best_in_top_k'] for v in rows if v['cp_gap_best_in_top_k'] is not None]))
    return dict(total_positions=len(records),comparable_positions=len(valid),status=dict(status),by_k={str(k):stats(rows) for k,rows in sorted(byk.items())},by_requested_k={k:stats(rows) for k,rows in selected.items()},sf_best_neural_rank_histogram=dict(sf_best_ranks),neural_best_sf_rank_histogram=dict(neural_best_ranks),absolute_rank_gap_histogram=dict(rank_gaps),mean_spearman_ordinal=statistics.fmean(rhos) if rhos else None,cp_gap_neural_top1=dist(gaps),cp_gap_selected_top_k=dist(selected_gaps),cp_gap_all_moves=dist(all_gaps),cp_gap_by_neural_rank={str(k):dist(v) for k,v in sorted(by_rank.items())},cp_gap_emitted_move=dist(emitted_gaps),emitted_sources=dict(emitted_sources))

@contextmanager
def file_lock(path):
    # Keep the lock file, even on Windows: deleting a locked inode can split locks.
    with open(path,'a+b') as f:
        f.seek(0,2)
        if not f.tell(): f.write(b'\0'); f.flush()
        f.seek(0)
        if os.name=='nt':
            import msvcrt
            msvcrt.locking(f.fileno(),msvcrt.LK_LOCK,1)
            try: yield
            finally: f.seek(0); msvcrt.locking(f.fileno(),msvcrt.LK_UNLCK,1)
        else:
            import fcntl
            fcntl.flock(f,fcntl.LOCK_EX)
            try: yield
            finally: fcntl.flock(f,fcntl.LOCK_UN)

def append_record(path,session,config,record):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    with file_lock(path.with_suffix('.json.lock')):
        if path.exists():
            data=json.loads(path.read_text(encoding='utf-8'))
            if data.get('schema_version')!=SCHEMA or not isinstance(data.get('sessions'),dict): raise ValueError('unrecognized audit file; archive it before starting')
        else: data={'schema_version':SCHEMA,'sessions':{},'definitions':{'overlap_pct':'100 * |neural_top_k intersect sf_top_k| / k','sf_best_coverage_pct':'percent of positions where the SF rank-1 move is included','by_k':'only positions with at least k allowed moves','cp_gap':'shallow SF best score minus shallow SF score of selected candidate; CP only, no mates or bounds','spearman_ordinal':'rank correlation using deterministic total order, ties not averaged','reference':'full-domain shallow MultiPV; not an oracle or ELO measurement'}}
        s=data['sessions'].setdefault(session,{'config':config,'records':[]})
        s['records'].append(record); s['summary']=summarize(s['records'])
        # Pool only sessions with the same reference configuration and model identity.
        groups=defaultdict(list)
        for v in data['sessions'].values():
            key=json.dumps(v['config']['comparison_group'],sort_keys=True,separators=(',',':'))
            groups[key].extend(v['records'])
        data['summaries']=[dict(comparison_group=json.loads(k),summary=summarize(rows)) for k,rows in groups.items()]
        data['updated_utc']=utc()
        fd,tmp=tempfile.mkstemp(prefix=path.name+'.',suffix='.tmp',dir=path.parent)
        try:
            with os.fdopen(fd,'w',encoding='utf-8') as f:
                json.dump(data,f,ensure_ascii=False,allow_nan=False,separators=(',',':')); f.write('\n'); f.flush(); os.fsync(f.fileno())
            os.replace(tmp,path)
        finally:
            if os.path.exists(tmp): os.unlink(tmp)

class Auditor:
    def __init__(self,reference,depth,timeout,config,log,path=PATH):
        self.reference=reference; self.depth=depth; self.timeout=timeout; self.config=config; self.log=log; self.path=path
        self.session=str(uuid.uuid4()); self.lock=threading.Lock(); self.pending={}; self.busy=False; self.closed=False
        self.search_q=queue.Queue(); self.write_q=queue.Queue(); self.errors=0
        self.search_thread=threading.Thread(target=self._search,name='nanoGPT-audit-reference',daemon=True); self.writer=threading.Thread(target=self._write,name='nanoGPT-audit-writer',daemon=True)
        self.search_thread.start(); self.writer.start()
    def begin(self,board,roots,k_requested,k):
        fen=board.fen(en_passant='fen')
        from backend import prompt, EXPECTED_CONFIG
        record=dict(id=str(uuid.uuid4()),utc=utc(),fen=fen,allowed_moves=list(roots),legal_n=len(roots),k_requested=k_requested,k=k,reference_depth=self.depth,reference_timeout_ms=self.timeout,context_tokens_max=len(prompt(fen))+max(map(len,roots),default=0),context_limit=EXPECTED_CONFIG['block_size'])
        with self.lock:
            if self.closed: return None
            key=record['id']; self.pending[key]=dict(record=record,reference_done=False,game_done=False)
            if not roots: self._ref_done(key,dict(status='terminal',rows=[]))
            elif self.busy: self._ref_done(key,dict(status='busy',rows=[],error='previous audit still running'))
            else:
                self.busy=True; self.search_q.put((key,board.copy(),list(roots)))
            return key
    def _ready(self,key):
        item=self.pending[key]
        if item['reference_done'] and item['game_done']:
            self.write_q.put(item['record']); del self.pending[key]
    def _ref_done(self,key,ref):
        item=self.pending[key]; item['record']['reference']=ref; item['reference_done']=True; self._ready(key)
    def complete(self,key,game):
        if key is None: return
        with self.lock:
            if key not in self.pending: return
            item=self.pending[key]; item['record']['game']=game; item['game_done']=True; self._ready(key)
    def _search(self):
        while True:
            task=self.search_q.get()
            if task is None: return
            key,board,roots=task; t=time.monotonic()
            try:
                rows=self.reference.search(board,roots,len(roots),self.timeout,self.depth)
                complete=(len(rows)==len(roots) and {r['move'] for r in rows}==set(roots) and all((r.get('depth') or 0)>=self.depth for r in rows) and len({r.get('depth') for r in rows})==1)
                ref=dict(status='complete' if complete else 'partial',rows=rows,depths=sorted({r['depth'] for r in rows if r.get('depth') is not None}))
            except Exception as exc: ref=dict(status='error',rows=[],error=str(exc) or type(exc).__name__)
            ref['wall_ms']=(time.monotonic()-t)*1000
            with self.lock:
                self.busy=False; self._ref_done(key,ref)
    def _write(self):
        while True:
            r=self.write_q.get()
            if r is None: return
            ref=r['reference']; game=r['game']; r['comparison']=None; r['status']=ref['status']
            if ref['status']=='complete':
                try:
                    logp=game.get('all_logp')
                    if logp is None: r['status']='neural_missing'
                    else:
                        r['comparison']=compare(r['allowed_moves'],logp,ref['rows'],r['k']); r['status']='comparable'
                        emitted=(game.get('emitted') or {}).get('move')
                        match=next((m for m in r['comparison']['moves'] if m['move']==emitted),None)
                        r['comparison']['emitted_sf_rank']=match['sf_rank'] if match else None
                        r['comparison']['emitted_cp_gap']=match['cp_gap_to_sf_best'] if match else None
                except Exception as exc: r['status']='comparison_error'; r['error']=str(exc)
            try:
                append_record(self.path,self.session,self.config,r)
                self.log(f"audit id={r['id']} status={r['status']} k={r['k']} n={r['legal_n']}")
            except Exception as exc:
                self.errors+=1; self.log('AUDIT WRITE ERROR: '+str(exc))
    def close(self):
        with self.lock:
            if self.closed: return
            self.closed=True; self.search_q.put(None)
        self.search_thread.join()
        with self.lock:
            for key in list(self.pending):
                item=self.pending[key]
                if not item['game_done']:
                    item['record']['game']={'status':'shutdown_before_game_result'}; item['game_done']=True
                self._ready(key)
        self.write_q.put(None); self.writer.join()
        self.reference.close()
