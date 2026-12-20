#!/usr/bin/env python3
"""fen_board.py — v1.3.0. Valida FEN, evalúa jugadas legales con UCI y dibuja el tablero."""
import argparse
import os
import sys
from pathlib import Path

VERSION = "1.3.0"


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--FEN', '--fen', dest='fen', required=True,
                        help='FEN completo de seis campos, entre comillas')
    parser.add_argument('--out', required=True, type=Path,
                        help='Archivo de salida .png, .jpg o .jpeg')
    parser.add_argument('--size', type=int, default=1200,
                        help='Ancho/alto de la imagen en píxeles (default: 1200)')
    parser.add_argument('--flip', action='store_true',
                        help='Mostrar negras abajo')
    parser.add_argument('--no-show', action='store_true',
                        help='Exportar sin abrir la imagen en pantalla')
    parser.add_argument('--engine', default='stockfish',
                        help='Ejecutable UCI, ruta completa o nombre en PATH (default: stockfish)')
    parser.add_argument('--depth', type=int, default=12,
                        help='Profundidad objetivo por jugada, en plies (default: 12)')
    parser.add_argument('--no-eval', action='store_true',
                        help='Listar jugadas sin evaluación; no requiere motor UCI')
    parser.add_argument('--version', action='version', version=VERSION)
    args = parser.parse_args()
    if args.depth < 1:
        parser.error('--depth debe ser mayor o igual a 1')
    if not 128 <= args.size <= 8192:
        parser.error('--size debe estar entre 128 y 8192')
    if args.out.suffix.lower() not in ('.png', '.jpg', '.jpeg'):
        parser.error('--out debe terminar en .png, .jpg o .jpeg')
    return args


def validate_fen(fen, chess):
    fields = fen.split()
    if len(fields) != 6:
        raise ValueError('El FEN debe tener exactamente seis campos.')
    # python-chess admite algunas abreviaciones; exigimos los seis campos FEN.
    placement, turn, castle, ep, halfmove, fullmove = fields
    if turn not in ('w', 'b'):
        raise ValueError('El turno debe ser w o b.')
    if castle != '-' and (not all(c in 'KQkq' for c in castle)
                          or castle != ''.join(c for c in 'KQkq' if c in castle)):
        raise ValueError('Derechos de enroque inválidos (usar KQkq o un subconjunto ordenado, o -).')
    if ep != '-' and (len(ep) != 2 or ep[0] not in 'abcdefgh' or ep[1] not in '36'):
        raise ValueError('Casilla de captura al paso inválida.')
    if not (halfmove.isascii() and halfmove.isdecimal() and fullmove.isascii()
            and fullmove.isdecimal() and int(fullmove) >= 1):
        raise ValueError('Contadores FEN inválidos (halfmove >= 0, fullmove >= 1).')
    if any(c not in 'prnbqkPRNBQK12345678/' for c in placement):
        raise ValueError('Caracteres inválidos en la distribución de piezas.')
    board = chess.Board(' '.join(fields))
    if not board.is_valid():
        status = board.status()
        names = [name.removeprefix('STATUS_') for name in dir(chess)
                 if name.startswith('STATUS_') and name != 'STATUS_VALID'
                 and isinstance(getattr(chess, name), int)
                 and status & getattr(chess, name)]
        raise ValueError('Posición inválida: ' + (', '.join(names) or str(status)))
    return board


def describe_position(board, chess):
    print('FEN:', board.fen(en_passant='fen'))
    print('Turno:', 'Blancas' if board.turn == chess.WHITE else 'Negras')
    print('Jaque:', 'Sí' if board.is_check() else 'No')
    print('Jaque mate:', 'Sí' if board.is_checkmate() else 'No')
    print('Ahogado:', 'Sí' if board.is_stalemate() else 'No')
    moves = sorted(board.legal_moves, key=lambda m: m.uci())
    print(f'Jugadas legales: {len(moves)}', flush=True)
    outcome = board.outcome(claim_draw=False)
    if outcome is not None:
        print('Resultado automático:', outcome.result(), f'({outcome.termination.name})')
        if moves:
            print('Nota: se enumeran movimientos legales aunque la posición indique tablas automáticas.')
    return moves, outcome


def list_moves(board, moves):
    print(f'{"UCI":<7} {"CP":>8}')
    print('-' * 16)
    for move in moves:
        print(f'{move.uci():<7} {"--":>8}')


def evaluate_moves(board, moves, engine_module, engine_path, depth):
    # Analizar desde la raíz conserva la distancia de mate en jugadas
    # y permite comparar las alternativas con la misma profundidad objetivo.
    results = []
    with engine_module.SimpleEngine.popen_uci(engine_path) as engine:
        print(f'Motor: {engine.id.get("name", engine_path)} | profundidad objetivo: {depth}', flush=True)
        for i, move in enumerate(moves, 1):
            print(f'Analizando {i}/{len(moves)}: {move.uci()}',
                  file=sys.stderr, flush=True)
            # game distinto solicita una nueva búsqueda por jugada, evitando
            # depender del orden de análisis en motores que limpian el hash.
            info = engine.analyse(board, engine_module.Limit(depth=depth),
                                  root_moves=[move], game=object())
            pv = info.get('pv', [])
            if 'score' not in info or not pv or pv[0] != move:
                raise RuntimeError(f'El motor no devolvió una evaluación verificable de {move.uci()}. '
                                   'Debe soportar UCI searchmoves y emitir score y pv.')
            if info.get('lowerbound') or info.get('upperbound'):
                raise RuntimeError(f'El motor devolvió solo una cota para {move.uci()}, no una evaluación exacta de búsqueda.')
            pov = info['score']
            # Todos los valores de la tabla se expresan desde las blancas.
            # Para ordenar usamos la perspectiva del jugador de la raíz.
            results.append((move, pov.white(), pov.pov(board.turn), info.get('depth')))
    return sorted(results, key=lambda item: item[2], reverse=True)


def format_score(score):
    if score.is_mate():
        # Mate(0) y MateGiven tienen signos distintos aunque mate() sea cero.
        distance = score.mate()
        if distance == 0:
            return '+M0' if score.score(mate_score=100000) > 0 else '-M0'
        return f'{"+" if distance > 0 else "-"}M{abs(distance)}'
    cp = score.score()
    if cp is None:
        raise RuntimeError('El motor devolvió un tipo de puntuación desconocido.')
    return f'{cp:+d}'


def print_evaluations(board, results, chess):
    print('CP desde las blancas (+ favorece blancas; - favorece negras). M indica mate.')
    print(f'{"UCI":<7} {"CP":>8}')
    print('-' * 16)
    for move, white_score, _, _ in results:
        print(f'{move.uci():<7} {format_score(white_score):>8}')


def render(board, chess, svg_module, fitz, Image, size, flip):
    # El dibujo se obtiene directamente del estado del tablero, sin IA generativa.
    svg = svg_module.board(board=board,
                           orientation=chess.BLACK if flip else chess.WHITE,
                           check=board.king(board.turn) if board.is_check() else None,
                           size=size, coordinates=True,
                           colors={'square light': '#f0d9b5', 'square dark': '#b58863',
                                   'margin': '#ffffff', 'coord dark': '#252525',
                                   'coord light': '#252525'})
    with fitz.open(stream=svg.encode('utf-8'), filetype='svg') as doc:
        page = doc[0]
        scale = size / page.rect.width
        pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), colorspace=fitz.csRGB, alpha=False)
        image = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    if image.size != (size, size):
        image = image.resize((size, size), Image.Resampling.LANCZOS)
    return image


def export(image, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() == '.png':
        image.save(path, format='PNG', dpi=(300, 300))
    else:
        image.save(path, format='JPEG', quality=95, subsampling=0, dpi=(300, 300))


def main():
    args = arguments()
    try:
        import chess
        import chess.svg
        import chess.engine
        import pymupdf as fitz
        from PIL import Image
    except ImportError as exc:
        print(f'ERROR: dependencia no disponible: {exc}', file=sys.stderr)
        print('Instalar: python -m pip install python-chess Pillow PyMuPDF', file=sys.stderr)
        return 1
    try:
        board = validate_fen(args.fen, chess)
    except ValueError as exc:
        print(f'ERROR FEN: {exc}', file=sys.stderr)
        return 2
    moves, outcome = describe_position(board, chess)
    path = args.out.expanduser().resolve()
    try:
        image = render(board, chess, chess.svg, fitz, Image, args.size, args.flip)
        export(image, path)
    except Exception as exc:
        print(f'ERROR al generar/exportar imagen: {exc}', file=sys.stderr)
        return 3
    print(f'Imagen exportada: {path} ({image.width} x {image.height} px)', flush=True)
    if not args.no_show:
        try:
            if sys.platform == 'win32':
                os.startfile(str(path))
            else:
                image.show(title='Posición FEN')
        except (OSError, RuntimeError) as exc:
            print(f'ADVERTENCIA: no se pudo abrir el visor: {exc}. La imagen ya fue exportada.', file=sys.stderr)
    if args.no_eval or outcome is not None or not moves:
        list_moves(board, moves)
        if outcome is not None:
            print('Sin evaluación de jugadas: la posición es terminal por las reglas automáticas.')
        return 0
    try:
        results = evaluate_moves(board, moves, chess.engine, args.engine, args.depth)
        print_evaluations(board, results, chess)
    except (OSError, RuntimeError, ValueError, chess.engine.EngineError) as exc:
        print(f'ERROR al evaluar con el motor UCI: {exc}', file=sys.stderr)
        print('Indicá --engine "ruta_al_motor.exe" o --no-eval para listar sin puntuaciones.', file=sys.stderr)
        list_moves(board, moves)
        return 4
    return 0


if __name__ == '__main__':
    sys.exit(main())
