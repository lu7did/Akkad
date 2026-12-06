"""Shared FEN and argument utilities from Akkad RAG."""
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

