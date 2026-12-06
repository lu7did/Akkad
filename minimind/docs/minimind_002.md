Para medir el nivel real de tu modelo MiniMind de forma objetiva, este script ejecuta un torneo automático contra Stockfish configurando su fuerza mediante la opción UCI oficial UCI_Elo (que permite limitar a Stockfish desde 1320 ELO hasta 3190 ELO).
El script alterna colores (Blancas/Negras) en cada partida para evitar sesgos de apertura, guarda las partidas jugadas en un archivo .pgn para que puedas revisarlas después, y calcula la diferencia de ELO estimada usando la fórmula estándar de la FIDE/USCF.

Código Completo: benchmark_stockfish.py

Asegúrate de tener en la misma carpeta model_minimind.py, chess_model.py, tus pesos entrenados (./checkpoints/minimind_chess_latest.pt) y Stockfish instalado.
python
import math
import time
import datetime
import chess
import chess.engine
import chess.pgn
import torch
from tqdm import tqdm

from chess_model import ChessTokenizer, create_minimind_chess, MiniMindChessPlayer


def estimate_elo_diff(win_rate: float) -> float:
    """
    Calcula la diferencia de ELO respecto al oponente según el porcentaje de puntos.
    Limita win_rate entre 0.01 y 0.99 para evitar divisiones por cero (infinito).
    """
    win_rate = max(0.01, min(0.99, win_rate))
    return -400.0 * math.log10((1.0 / win_rate) - 1.0)


def play_match(
    minimind_player: MiniMindChessPlayer,
    sf_engine: chess.engine.SimpleEngine,
    minimind_is_white: bool,
    sf_time_limit: float = 0.05,
    temperature: float = 0.2
) -> tuple[str, chess.pgn.Game]:
    """
    Juega una partida completa entre MiniMind y Stockfish.
    Retorna el resultado ('1-0', '0-1', '1/2-1/2') y el objeto PGN de la partida.
    """
    minimind_player.reset()
    board = minimind_player.board

    game = chess.pgn.Game()
    game.headers["Event"] = "MiniMind vs Stockfish Benchmark"
    game.headers["Date"] = datetime.datetime.now().strftime("%Y.%m.%d")
    game.headers["White"] = "MiniMind-Chess" if minimind_is_white else "Stockfish"
    game.headers["Black"] = "Stockfish" if minimind_is_white else "MiniMind-Chess"
    node = game

    while not board.is_game_over(claim_draw=True):
        is_minimind_turn = (board.turn == chess.WHITE) == minimind_is_white

        if is_minimind_turn:
            # Turno de MiniMind (temperatura baja para jugar sus mejores jugadas)
            uci_move = minimind_player.generate_move(temperature=temperature)
            move = chess.Move.from_uci(uci_move)
        else:
            # Turno de Stockfish
            result = sf_engine.play(board, chess.engine.Limit(time=sf_time_limit))
            move = result.move
            minimind_player.push_move(move.uci())

        node = node.add_variation(move)

    result_str = board.result(claim_draw=True)
    game.headers["Result"] = result_str
    return result_str, game


def run_benchmark(
    weights_path: str = "./checkpoints/minimind_chess_latest.pt",
    stockfish_path: str = "/usr/games/stockfish",
    target_sf_elo: int = 1350,
    num_games: int = 20,
    temperature: float = 0.2,
    output_pgn: str = "benchmark_games.pgn"
):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Cargando modelo en {device}...")

    # 1. Inicializar MiniMind
    tokenizer = ChessTokenizer()
    model = create_minimind_chess(vocab_size=tokenizer.vocab_size)
    model.load_state_dict(torch.load(weights_path, map_location=device))
    minimind_player = MiniMindChessPlayer(model, tokenizer, device=device)

    # 2. Inicializar Stockfish y limitar su fuerza
    sf_engine = chess.engine.SimpleEngine.popen_uci(stockfish_path)
    
    # El mínimo ELO oficial soportado por Stockfish moderno es 1320
    sf_elo = max(1320, target_sf_elo)
    sf_engine.configure({
        "UCI_LimitStrength": True,
        "UCI_Elo": sf_elo
    })
    print(f"Stockfish configurado a {sf_elo} ELO. Iniciando {num_games} partidas...\n")

    wins = 0
    draws = 0
    losses = 0

    try:
        with open(output_pgn, "w", encoding="utf-8") as pgn_file:
            for i in tqdm(range(num_games), desc="Progreso del Torneo"):
                # Alternar colores en cada partida
                minimind_is_white = (i % 2 == 0)

                result, game = play_match(
                    minimind_player=minimind_player,
                    sf_engine=sf_engine,
                    minimind_is_white=minimind_is_white,
                    temperature=temperature
                )

                # Contabilizar puntos desde la perspectiva de MiniMind
                if result == "1/2-1/2":
                    draws += 1
                elif (result == "1-0" and minimind_is_white) or (result == "0-1" and not minimind_is_white):
                    wins += 1
                else:
                    losses += 1

                # Guardar partida en PGN
                print(game, file=pgn_file, end="\n\n")

    finally:
        sf_engine.quit()

    # 3. Reporte de Resultados y Cálculo de ELO
    total_score = wins + (0.5 * draws)
    win_rate = total_score / num_games
    elo_diff = estimate_elo_diff(win_rate)
    estimated_elo = sf_elo + elo_diff

    print("\n" + "=" * 45)
    print(f" RESULTADOS DEL BENCHMARK (vs Stockfish {sf_elo})")
    print("=" * 45)
    print(f" Partidas jugadas : {num_games}")
    print(f" Victorias        : {wins}")
    print(f" Tablas           : {draws}")
    print(f" Derrotas         : {losses}")
    print(f" Puntuación       : {total_score}/{num_games} ({win_rate*100:.1f}%)")
    print("-" * 45)
    print(f" Diferencia ELO   : {elo_diff:+.0f}")
    print(f" ELO Estimado     : ~{estimated_elo:.0f} ELO")
    print("=" * 45)
    print(f"Partidas guardadas en: {output_pgn}")


if __name__ == "__main__":
    # Ajusta stockfish_path según tu sistema operativo:
    # Linux: "/usr/games/stockfish" o "stockfish"
    # Windows: "C:/ruta/a/stockfish-windows-x86-64.exe"
    run_benchmark(
        weights_path="./checkpoints/minimind_chess_latest.pt",
        stockfish_path="/usr/games/stockfish",
        target_sf_elo=1350, # Nivel inicial recomendado (mínimo de SF es 1320)
        num_games=20,       # Mínimo 20-50 partidas para tener significancia estadística
        temperature=0.2     # Temperatura baja = juego determinista y sólido
    )
Usa el código con precaución.

Consejos para Interpretar el Benchmark

1. Ajuste de temperature:
	• En evaluación competitiva usa temperature=0.1 o 0.2 (o 0.0 para modo Greedy puro). Si dejas una temperatura alta (0.8), el modelo probará jugadas arriesgadas o secundarias y perderá precisión táctica.
	• Si usas 0.0 (siempre la jugada más probable), todas las partidas con Blancas serán idénticas porque Stockfish limitado también suele repetir aperturas; usar 0.2 introduce suficiente variedad en las primeras 4-5 jugadas sin arruinar la calidad.
2. Escalera de ELO:
	• Empieza probando contra target_sf_elo=1350.
	• Si tu modelo saca más del 65% de los puntos, sube el target_sf_elo a 1500, luego a 1700, etc., hasta que el porcentaje de puntos se acerque al 50% (ahí es donde la estimación de ELO es más exacta).
3. Revisión visual:
	• Abre el archivo benchmark_games.pgn generado en cualquier visor (como el tablero de análisis de Lichess o ChessBase) para ver exactamente en qué fase falla tu modelo (por ejemplo, si juega bien la apertura pero cuelga piezas en finales largos).
Si quieres completar el ecosistema de tu motor, dime si te gustaría armar:
• Interfaz UCI (uci_engine.py) para poder cargar tu modelo en programas gráficos como Arena, CuteChess o conectarlo como bot a Lichess
• MCTS (Monte Carlo Tree Search) ligero sobre MiniMind para que el modelo calcule variantes a futuro en lugar de jugar solo por intuición de 1 paso

