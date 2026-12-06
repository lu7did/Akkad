#!/usr/bin/env python3
"""Prepare independent FEN -> UCI examples for MiniMind SFT."""
import argparse
import contextlib
import glob
import io
import json
import logging
import os
from pathlib import Path
import random
import re
import sys
import time
from collections import Counter

VERSION = '0.1.6'
RESULTS = {'1-0', '0-1', '1/2-1/2'}
TAG = re.compile(r'\[\s*([A-Za-z0-9_]+)\s+"((?:[^"\\]|\\.)*)"\s*\]')
LEX = re.compile(r'\s+|\{[^}]*\}|;[^\n]*|(?m:^%[^\n]*)|1/2-1/2|1-0|0-1|\*|\(|\)|\$\d+|[!?]{1,2}|\d+\.{1,3}|\.{3}|(?:[Oo0]-[Oo0](?:-[Oo0])?|[KQRBN]?[a-h]?[1-8]?x?[a-h][1-8](?:=?[QRBNqrbn])?)[+#]?')
MOVE = re.compile(r'(?:[Oo0]-[Oo0](?:-[Oo0])?|[KQRBN]?[a-h]?[1-8]?x?[a-h][1-8](?:=?[QRBNqrbn])?)[+#]?')


def parse_args():
    p = argparse.ArgumentParser(description='PGN / PGN.zst -> MiniMind SFT JSONL (v'+VERSION+')')
    p.add_argument('--in', dest='source', required=True, help='PGN, .zst, directory (recursive), or quoted glob')
    p.add_argument('--out', required=True, help='JSONL output; validate and append if present')
    p.add_argument('--movemin', type=int, default=10, help='Minimum individual half-moves (plies), default 10')
    p.add_argument('--seed', type=int, default=42, help='Random seed for choosing one side per drawn game')
    p.add_argument('--version', action='version', version=VERSION)
    a = p.parse_args()
    if a.movemin < 1:
        p.error('--movemin must be >= 1')
    return a


def inputs(spec):
    p = Path(spec).expanduser()
    matches = [p] if p.exists() else [Path(x) for x in glob.glob(str(p), recursive=True)]
    found = set()
    for match in matches:
        for f in (match.rglob('*') if match.is_dir() else [match]):
            if f.is_file() and f.suffix.lower() in {'.pgn', '.zst'}:
                found.add(f.resolve())
    if not found:
        raise ValueError('No PGN or ZST files match: '+spec)
    return sorted(found, key=lambda x: str(x).casefold())


@contextlib.contextmanager
def open_pgn(path):
    with path.open('rb') as raw:
        if path.suffix.lower() == '.zst':
            import zstandard
            with zstandard.ZstdDecompressor().stream_reader(raw, read_across_frames=True) as reader:
                with io.TextIOWrapper(reader, encoding='utf-8-sig', errors='surrogateescape') as text:
                    yield text
        else:
            with io.TextIOWrapper(raw, encoding='utf-8-sig', errors='surrogateescape') as text:
                yield text


class Capture:
    def __init__(self, stream):
        self.stream = stream
        self.lines = []
    def readline(self):
        line = self.stream.readline()
        self.lines.append(line)
        return line


def lexical_check(lines, game):
    """Reject unrecognized PGN text that the permissive chess parser may skip."""
    headers = {}
    body = []
    started = False
    for line in lines:
        s = line.strip()
        if not started and (not s or s.startswith(('%', ';'))):
            continue
        if not started and s.startswith('['):
            m = TAG.fullmatch(s)
            if not m or m[1] in headers:
                return False
            headers[m[1]] = m[2]
        else:
            started = True
            body.append(line)
    text = ''.join(body)
    depth = count = 0
    result = None
    pos = 0
    while pos < len(text):
        m = LEX.match(text, pos)
        if not m:
            return False
        token = m[0]
        pos = m.end()
        if token.isspace() or token.startswith(('{',';','%')):
            continue
        if result is not None:
            return False
        if token == '(':
            depth += 1
        elif token == ')':
            depth -= 1
            if depth < 0:
                return False
        elif token in RESULTS or token == '*':
            if depth == 0:
                result = token
        elif depth == 0 and MOVE.fullmatch(token):
            count += 1
    return (depth == 0 and result in RESULTS and result == game.headers.get('Result')
            and headers.get('Result', result) == result
            and count == sum(1 for _ in game.mainline_moves()))


def games(path):
    with open_pgn(path) as stream:
        capture = Capture(stream)
        while True:
            capture.lines.clear()
            game = chess.pgn.read_game(capture)
            if game is None:
                return
            yield game, capture.lines


def expand_fen(board):
    placement, turn, castle, ep = board.fen(en_passant='fen').split()[:4]
    expanded = ''.join('.' * int(c) if c.isdigit() else c for c in placement if c != '/')
    if len(expanded) != 64:
        raise ValueError('Board does not contain 64 squares')
    return ' '.join((expanded, turn, castle, ep))


def examples(game, lines, minimum, rng):
    if game.errors or not lexical_check(lines, game):
        return 'malformed/incomplete', []
    if game.headers.get('Variant', 'Standard').lower() not in ('standard', 'chess', 'normal'):
        return 'variant', []
    moves = list(game.mainline_moves())
    if len(moves) < minimum:
        return 'short', []
    for key in ('WhiteElo', 'BlackElo'):
        rating = game.headers.get(key, '').strip()
        if rating in ('', '?', '-', '0'):
            continue
        if not rating.isdecimal():
            return 'malformed rating', []
        if int(rating) <= 2000:
            return 'elo', []
    board = game.board()
    if not board.is_valid() or board.chess960:
        return 'invalid board', []
    result = game.headers['Result']
    side = chess.WHITE if result == '1-0' else chess.BLACK if result == '0-1' else rng.choice((chess.WHITE, chess.BLACK))
    rows = []
    for move in moves:
        if move not in board.legal_moves or board.is_game_over(claim_draw=False):
            return 'illegal move', []
        if board.turn == side:
            rows.append({'conversations': [{'role':'user','content':expand_fen(board)}, {'role':'assistant','content':move.uci()}]})
        board.push(move)
    outcome = board.outcome(claim_draw=False)
    if outcome and outcome.result() != result:
        return 'inconsistent result', []
    return 'accepted', rows


def validate_record(record):
    if not isinstance(record, dict) or set(record) != {'conversations'}:
        raise ValueError('Expected conversations object')
    conv = record['conversations']
    if not isinstance(conv, list) or len(conv) != 2:
        raise ValueError('Expected exactly two messages')
    for m, role in zip(conv, ('user','assistant')):
        if not isinstance(m, dict) or set(m) != {'role','content'} or m['role'] != role or not isinstance(m['content'], str):
            raise ValueError('Invalid conversation message')
    fields = conv[0]['content'].split(' ')
    if len(fields) != 4 or not re.fullmatch(r'[prnbqkPRNBQK.]{64}', fields[0]):
        raise ValueError('Invalid expanded FEN')
    cells, turn, castle, ep = fields
    if turn not in ('w','b') or not re.fullmatch(r'-|K?Q?k?q?', castle) or not castle or not re.fullmatch(r'-|[a-h][36]', ep):
        raise ValueError('Invalid FEN rights')
    ranks = [re.sub(r'\.+', lambda m: str(len(m[0])), cells[i:i+8]) for i in range(0,64,8)]
    board = chess.Board('/'.join(ranks)+' '+' '.join(fields[1:])+' 0 1')
    if not board.is_valid() or expand_fen(board) != conv[0]['content']:
        raise ValueError('Invalid or noncanonical position')
    if chess.Move.from_uci(conv[1]['content']) not in board.legal_moves:
        raise ValueError('Illegal UCI move')


def validate_existing(path):
    count = 0
    last = b''
    if path.exists():
        with path.open('rb') as f:
            for count, line in enumerate(f, 1):
                try:
                    validate_record(json.loads(line.decode('utf-8')))
                except (ValueError, TypeError, KeyError) as e:
                    raise ValueError(f'{path}: invalid JSONL line {count}: {e}') from e
                last = line
    return count, bool(last and not last.endswith(b'\n'))


class Progress:
    def __init__(self, total):
        self.total = total
        self.start = time.monotonic()
        self.last = 0.0
        self.drawn = False
        self.tty = sys.stderr.isatty()
        if self.tty and os.name == 'nt':
            import ctypes
            k = ctypes.windll.kernel32
            k.GetStdHandle.argtypes = [ctypes.c_ulong]
            k.GetStdHandle.restype = ctypes.c_void_p
            k.GetConsoleMode.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_ulong)]
            k.SetConsoleMode.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
            handle = k.GetStdHandle(ctypes.c_ulong(-12).value)
            mode = ctypes.c_ulong()
            self.tty = bool(k.GetConsoleMode(handle, ctypes.byref(mode)) and k.SetConsoleMode(handle, mode.value | 4))
    @staticmethod
    def line(label, n, total, extra=''):
        ratio = min(1, n/total) if total else (1 if total == 0 else 0)
        filled = int(ratio*32)
        bar = '■'*filled+' '*(32-filled)
        percent = f'{ratio*100:3.0f}%' if total is not None else ' --%'
        return f'{label} [{bar}] {percent} {{{n}/{total if total is not None else "?"}}}{extra}'
    def update(self, files, games_done, games_total, force=False, filename=""):
        now = time.monotonic()
        if not force and now-self.last < .2:
            return
        self.last = now
        if not self.tty:
            return
        eta = '--:--:--'
        if files:
            seconds = int((now-self.start)/files*(self.total-files))
            eta = f'{seconds//3600:02}:{seconds//60%60:02}:{seconds%60:02}'
        self.render(self.line('Files',files,self.total,' ['+eta+']'+(' '+filename if filename else '')), self.line('Games',games_done,games_total))
    def render(self, first, second):
        prefix = '\x1b[1A' if self.drawn else ''
        sys.stderr.write(prefix+'\r\x1b[2K'+first+'\n\r\x1b[2K'+second)
        sys.stderr.flush()
        self.drawn = True
    def finish(self):
        if self.drawn:
            sys.stderr.write('\n')
            sys.stderr.flush()


def run(args):
    files = inputs(args.source)
    out = Path(args.out).expanduser().resolve()
    if out in files:
        raise ValueError('Output cannot be an input file')
    if out.suffix.lower() != '.jsonl':
        raise ValueError('--out must have extension .jsonl')
    existing, needs_newline = validate_existing(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    rng = random.Random(args.seed)
    stats = Counter()
    progress = Progress(len(files))
    existed = out.exists()
    original_size = out.stat().st_size if existed else 0
    try:
        with out.open('ab') as target:
            for i, path in enumerate(files):
                # Count actual parser records, not Event headers (which are optional).
                total = 0
                progress.update(i, 0, None, True, filename=path.name)
                for _game, _lines in games(path):
                    total += 1
                    progress.update(i, total, None, filename=path.name)
                done = 0
                progress.update(i, done, total, True, filename=path.name)
                for game, lines in games(path):
                    reason, rows = examples(game, lines, args.movemin, rng)
                    stats[reason] += 1
                    if rows:
                        if needs_newline:
                            target.write(b'\n')
                            needs_newline = False
                        for row in rows:
                            target.write((json.dumps(row, ensure_ascii=True, separators=(',',':'))+'\n').encode('utf-8'))
                        stats['positions'] += len(rows)
                    done += 1
                    progress.update(i, done, total, filename=path.name)
                if done != total:
                    raise ValueError('Input changed during processing: '+str(path))
                progress.update(i+1, done, total, True, filename=path.name)
            target.flush()
            os.fsync(target.fileno())
    except BaseException:
        # Restore existing bytes on normal exceptions / Ctrl+C, no concurrent writer supported.
        if out.exists():
            if existed:
                with out.open('r+b') as target:
                    target.truncate(original_size)
            else:
                out.unlink()
        raise
    finally:
        progress.finish()
    print(f'Files={len(files)} | Games={sum(v for k,v in stats.items() if k != "positions")} | Accepted={stats["accepted"]} | Added={stats["positions"]} | Total JSONL={existing+stats["positions"]}', file=sys.stderr)
    print('Rejected: '+', '.join(f'{k}={v}' for k,v in sorted(stats.items()) if k not in ('positions','accepted')), file=sys.stderr)


if __name__ == '__main__':
    args = parse_args()
    try:
        import chess.pgn
        if any(p.suffix.lower()=='.zst' for p in inputs(args.source)):
            import zstandard
        # Parser errors are counted instead of disrupting the two progress rows.
        logging.getLogger('chess.pgn').disabled = True
        if hasattr(sys.stderr,'reconfigure'):
            sys.stderr.reconfigure(encoding='utf-8', errors='replace')
        run(args)
    except ImportError as e:
        print(f'ERROR: {e}. Install dependencies: python -m pip install python-chess zstandard', file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print('Cancelled; output restored.', file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f'ERROR: {e}', file=sys.stderr)
        sys.exit(1)
