"""Local UCI retrieval and legal emergency fallback (v0.1.13)."""
import argparse
import json
import shutil
import sys
import time
from pathlib import Path
from RAG_common import board_from_key, fen_key, positive

VERSION = '0.1.19'


def engine_path(value):
    p = Path(value).expanduser()
    if p.is_file():
        return str(p.resolve())
    found = shutil.which(str(value))
    if found:
        return found
    raise ValueError(f'UCI engine executable not found: {value}')


def parse_board(fen):
    import chess
    key = fen_key({'fen': fen})
    if len(fen.split()) == 6 and '/' in fen.split()[0]:
        board = chess.Board(fen)
        if not board.is_valid():
            raise ValueError('invalid chess position')
        return board
    return board_from_key(key)


def score_fields(score, turn):
    """Never encode mate as arbitrary centipawns; POV is root side to move."""
    pov = score.pov(turn)
    return {'cp': pov.score(), 'mate': pov.mate()}


def candidate_rows(infos, board):
    if isinstance(infos, dict):
        infos = [infos]
    rows, seen = [], set()
    for info in sorted(infos, key=lambda x: x.get('multipv', 1)):
        pv = info.get('pv', [])
        if not pv or pv[0] not in board.legal_moves or 'score' not in info:
            continue
        move = pv[0].uci()
        if move in seen:
            continue
        seen.add(move)
        rows.append(dict(move=move, rank=len(rows)+1, **score_fields(info['score'], board.turn),
                         depth=info.get('depth'), nodes=info.get('nodes'),
                         pv=[m.uci() for m in pv], lowerbound=bool(info.get('lowerbound',False)),
                         upperbound=bool(info.get('upperbound',False))))
    return rows


class StockfishRetriever:
    """Reusable process; timeout is milliseconds, depth is a maximum."""
    def __init__(self, engine, depth=8, timeout=1000, *, threads=None, hash_mb=None):
        self.path = engine_path(engine)
        self.depth, self.timeout = positive(depth), positive(timeout)
        self.engine = None
        self.options = {}
        if threads is not None: self.options['Threads'] = positive(threads)
        if hash_mb is not None: self.options['Hash'] = positive(hash_mb)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def close(self):
        if self.engine is not None:
            try:
                self.engine.quit()
            except Exception:
                self.engine.close()
            finally:
                self.engine = None

    def analyse(self, board, k=5, root_moves=None, nodes=None, mate=None):
        import chess.engine
        k = positive(k)
        legal = list(board.legal_moves)
        roots = legal if root_moves is None else list(dict.fromkeys(root_moves))
        if any(m not in legal for m in roots):
            raise ValueError('illegal root move')
        if not roots:
            return []
        if self.engine is None:
            self.engine = chess.engine.SimpleEngine.popen_uci(self.path, timeout=max(1., self.timeout/1000))
            self._configured = False
        try:
            if self.options and not getattr(self, "_configured", False):
                self.engine.configure(self.options)
                self._configured = True
            infos = self.engine.analyse(board, chess.engine.Limit(depth=self.depth, time=self.timeout/1000, nodes=nodes, mate=mate),
                                        multipv=min(k,len(roots)), root_moves=roots if root_moves is not None else None)
            rows = candidate_rows(infos, board)
            if not rows:
                raise RuntimeError('engine returned no scored legal moves')
            return rows[:k]
        except Exception:
            self.engine.close()
            self.engine = None
            raise

    def retrieve(self, board, k=5, fallback=True):
        start = time.monotonic()
        error = None
        try:
            rows = self.analyse(board,k)
            source = 'stockfish'
        except Exception as exc:
            if not fallback:
                raise
            error = str(exc)
            rows = emergency_candidates(board,k)
            source = 'legal_fallback'
        return dict(source=source, perspective='side_to_move', turn='w' if board.turn else 'b',
                    requested_depth=self.depth, timeout_ms=self.timeout, elapsed_ms=round((time.monotonic()-start)*1000,3),
                    candidates=rows, error=error)


def emergency_candidates(board,k):
    """Deterministic legal fallback; no invented engine evaluation."""
    moves = sorted(board.legal_moves, key=lambda m: (not board.is_capture(m), not bool(m.promotion), m.uci()))
    return [dict(move=m.uci(), rank=i+1, cp=None, mate=None, depth=None, nodes=None, pv=[m.uci()])
            for i,m in enumerate(moves[:positive(k)])]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fen', required=True); p.add_argument('--engine'); p.add_argument('--configure')
    p.add_argument('--k','--K',type=positive); p.add_argument('--depth',type=positive,default=8)
    p.add_argument('--timeout',type=positive,default=1000); p.add_argument('--strict',action='store_true')
    a=p.parse_args()
    try:
        board=parse_board(a.fen)
        if a.configure:
            from RAG_providers import ProviderChain, load_config
            if a.strict: raise ValueError('--strict is reserved for direct Stockfish analysis')
            chain=ProviderChain(load_config(a.configure,a.engine,a.depth,a.timeout))
            try: result=chain.retrieve(board,a.k,deadline=time.monotonic()+a.timeout/1000)
            finally: chain.close()
            print(json.dumps(result,allow_nan=False)); return 0
        if not a.engine: raise ValueError('--engine or --configure is required')
        a.k=a.k or 5
        try:
            with StockfishRetriever(a.engine,a.depth,a.timeout) as provider:
                result=provider.retrieve(board,a.k,not a.strict)
        except ValueError as exc:
            if a.strict: raise
            result=dict(source='legal_fallback', perspective='side_to_move',turn='w' if board.turn else 'b',
                        candidates=emergency_candidates(board,a.k),error=str(exc),requested_depth=a.depth,timeout_ms=a.timeout)
        print(json.dumps(result,allow_nan=False))
    except Exception as exc:
        print(f'ERROR: {exc}',file=sys.stderr); return 1
    return 0

if __name__=='__main__': sys.exit(main())
