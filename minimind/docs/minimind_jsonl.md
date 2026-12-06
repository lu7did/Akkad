El formato utilizado en chess_train_data.jsonl es JSON Lines (.jsonl): un archivo de texto plano donde cada línea es un objeto JSON independiente que representa una partida completa ya convertida a números (tokens).

Estructura de cada línea

Cada línea tiene la clave "tokens" con una lista de enteros (list[int]), siguiendo esta estructura exacta:
json
{"tokens":}
{"tokens":}
Usa el código con precaución.

Significado de los números

Siguiendo el ChessTokenizer que definimos antes:

Posición	Token ID	Significado	Función en el entrenamiento
Inicio	1	<BOS> (Beginning of Sequence)	Indica al modelo que empieza una partida desde la posición inicial.
Cuerpo	3 a 1970	Jugada en UCI (ej. 312 = e2e4)	Secuencia cronológica alternando Blancas y Negras.
Final	2	<EOS> (End of Sequence)	Indica que la partida terminó (mate, tablas o abandono).

(Nota: El ID 0 corresponde a <PAD> y no se guarda en el JSONL; lo agrega dinámicamente el collate_fn durante el entrenamiento para igualar el largo de los batches).

Ejemplo completo de conversión (prepare_dataset.py)

Si necesitas generar este archivo desde partidas en texto o desde un .pgn, así es como se construye exactamente:
python
import json
import chess.pgn
from chess_model import ChessTokenizer

def pgn_to_jsonl(pgn_path: str, output_jsonl: str, min_elo: int = 2000):
    tokenizer = ChessTokenizer()
    saved_games = 0

    with open(pgn_path, "r", encoding="utf-8", errors="ignore") as pgn_file, \
         open(output_jsonl, "w", encoding="utf-8") as out_file:
        
        while True:
            game = chess.pgn.read_game(pgn_file)
            if game is None:
                break

            # Filtrar partidas estándar y de buen nivel
            if game.headers.get("Variant", "Standard") != "Standard":
                continue
            
            try:
                white_elo = int(game.headers.get("WhiteElo", 0))
                black_elo = int(game.headers.get("BlackElo", 0))
                if white_elo < min_elo or black_elo < min_elo:
                    continue
            except ValueError:
                continue

            # Extraer jugadas en formato UCI
            uci_moves = [move.uci() for move in game.mainline_moves()]
            if len(uci_moves) < 10: # Ignorar partidas abandonadas al inicio
                continue

            # Tokenizar: [<BOS>, jugada_1, jugada_2, ..., <EOS>]
            token_ids = tokenizer.encode(uci_moves) + [tokenizer.vocab["<EOS>"]]

            # Escribir una línea JSON
            record = {"tokens": token_ids}
            out_file.write(json.dumps(record) + "\n")
            saved_games += 1

    print(f"Proceso finalizado. Partidas guardadas: {saved_games}")

# Ejemplo rápido con una partida manual si quieres probar el formato al instante:
if __name__ == "__main__":
    tokenizer = ChessTokenizer()
    partida_ejemplo = ["e2e4", "e7e5", "g1f3", "b8c6", "f1b5"]
    tokens = tokenizer.encode(partida_ejemplo) + [tokenizer.vocab["<EOS>"]]
    
    print("Ejemplo de línea en chess_train_data.jsonl:")
    print(json.dumps({"tokens": tokens}))
Usa el código con precaución.

¿Por qué usar .jsonl en lugar de un .json tradicional?

Si guardaras todas las partidas dentro de un único arreglo JSON ([ {...}, {...} ]), Python tendría que cargar y parsear el archivo entero en memoria RAM antes de poder leer la primera partida. Con .jsonl, el script JsonlChessDataset simplemente salta a la posición exacta del byte en el disco (f.seek(offset)) y lee una sola línea a la vez, permitiendo entrenar con millones de partidas usando apenas unos megabytes de RAM.
Si necesitas ayuda generando este dataset a partir de una fuente específica, dime:
• Si ya tienes un archivo .pgn local y quieres optimizar la conversión en paralelo usando varios núcleos de CPU
• Si quieres descargarlo directo de Lichess (con streaming y descompresión .zst automática para no llenar el disco)

