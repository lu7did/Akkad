"""External decision policies; never add rank or CP to the language prompt."""
import math

def distribution(logits):
    if not logits or any(not math.isfinite(x) for x in logits.values()): raise ValueError('invalid logits')
    peak=max(logits.values()); exp={m:math.exp(v-peak) for m,v in logits.items()}; total=sum(exp.values())
    return {m:v/total for m,v in exp.items()}

def score(c):
    if c.get('lowerbound') or c.get('upperbound'): return None
    if c.get('mate') is not None:
        m=c['mate']; return ('win' if m>0 else 'loss',int(m)) if m else None
    cp=c.get('cp'); return ('cp',float(cp)) if cp is not None and math.isfinite(cp) else None

def choose(rows,ll,mode='fusion',alpha=.5,margin=50,temperature=100):
    if mode not in ('retriever','kingpt','selector','fusion','verifier'): raise ValueError('unknown mode')
    if not 0<=alpha<=1 or margin<0 or temperature<=0: raise ValueError('invalid policy parameters')
    moves=[r['move'] for r in rows]
    if not moves or len(set(moves))!=len(moves): raise ValueError('invalid candidate list')
    first=moves[0]; values={m:score(r) for m,r in zip(moves,rows)}; neural=distribution({m:ll[m] for m in moves}) if mode!='retriever' else {}
    if mode=='retriever' or (mode=='fusion' and alpha==0): return dict(move=first,order=moves,neural=neural,final={},prior={},eligible=moves,reason='provider_first')
    if mode in ('selector','kingpt') or (mode=='fusion' and alpha==1):
        order=sorted(moves,key=lambda m:(-ll[m],m)); return dict(move=order[0],order=order,neural=neural,final=neural,prior={},eligible=moves,reason='language_probability')
    # Missing/inexact scores must not become fake centipawns. Preserve provider first.
    if any(v is None for v in values.values()): return dict(move=first,order=moves,neural=neural,final={},prior={},eligible=[first],reason='missing_or_bounded_provider_score')
    # Preserve mate class; shortest favorable / longest unfavorable mate is admissible.
    # For mixed finite CP and losing mates, never select a known losing mate.
    bestclass='win' if any(v[0]=='win' for v in values.values()) else 'cp' if any(v[0]=='cp' for v in values.values()) else 'loss'
    eligible=[m for m in moves if values[m][0]==bestclass]
    if bestclass!='cp':
        distance=min(abs(values[m][1]) for m in eligible) if bestclass=='win' else max(abs(values[m][1]) for m in eligible)
        eligible=[m for m in eligible if abs(values[m][1])==distance]; prior={m:0. for m in eligible}
    else:
        best=max(values[m][1] for m in eligible)
        if mode=='verifier': eligible=[m for m in eligible if best-values[m][1]<=margin]
        prior={m:(values[m][1]-best)/temperature for m in eligible}
    final=distribution({m:ll[m] if mode=='verifier' else alpha*ll[m]+(1-alpha)*prior[m] for m in eligible})
    order=sorted(eligible,key=lambda m:(-final[m],moves.index(m)))+[m for m in moves if m not in eligible]
    return dict(move=order[0],order=order,neural=neural,final=final,prior=distribution(prior),eligible=eligible,reason='mate_guard' if bestclass!='cp' else mode)
