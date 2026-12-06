Para conectar tu modelo MiniMind a cualquier interfaz gráfica de ajedrez (como Arena, CuteChess, BanksiaGUI o Lichess Bot), necesitas que hable el protocolo estándar UCI (Universal Chess Interface).
El protocolo UCI funciona mediante texto plano enviado y recibido por consola (stdin y stdout). Un detalle crítico en Python es hacer flush=True en cada print y no imprimir nunca mensajes de depuración por stdout, ya que la interfaz gráfica interpretará cualquier texto extra como un error de protocolo.

Código Completo: uci_engine.py

Guarda este archivo en la misma carpeta donde tienes model_minimind.py, chess_model.py y tu archivo de pesos (./checkpoints/minimind_chess_latest.pt).
python
import sys
import os
import torch
import chess

from chess_model import ChessTokenizer, create_minimind_chess, MiniMindChessPlayer


class UCIEngine:
    def __init__(self, weights_path: str):
        self.weights_path = weights_path
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.temperature = 0.1  # Configurable desde la GUI mediante opción UCI
        self.player = None

    def load_model(self):
        """Carga el modelo en memoria cuando la GUI envía 'isready'."""
        if self.player is None:
            tokenizer = ChessTokenizer()
            model = create_minimind_chess(vocab_size=tokenizer.vocab_size)
            if os.path.exists(self.weights_path):
                model.load_state_dict(torch.load(self.weights_path, map_location=self.device))
            else:
                sys.stderr.write(f"ADVERTENCIA: No se encontró {self.weights_path}, usando pesos aleatorios.\n")
            self.player = MiniMindChessPlayer(model, tokenizer, device=self.device)

    def send(self, message: str):
        """Envía comandos a la GUI asegurando vaciado inmediato del búfer."""
        print(message, flush=True)

    def handle_position(self, tokens: list[str]):
        """
        Procesa comandos como:
        - position startpos
        - position startpos moves e2e4 e7e5 g1f3
        - position fen <fen_string> moves ...
        """
        self.player.reset()
        
        if len(tokens) < 2:
            return

        if tokens[1] == "startpos":
            moves_idx = 2
        elif tokens[1] == "fen":
            # El FEN ocupa 6 campos después de la palabra 'fen'
            fen_str = " ".join(tokens[2:8])
            self.player.board = chess.Board(fen_str)
            moves_idx = 8
        else:
            return

        # Reproducir toda la secuencia de jugadas para construir el historial (contexto)
        if len(tokens) > moves_idx and tokens[moves_idx] == "moves":
            for move_uci in tokens[moves_idx + 1:]:
                try:
                    self.player.push_move(move_uci)
                except ValueError as e:
                    sys.stderr.write(f"Error aplicando jugada {move_uci}: {e}\n")

    def handle_setoption(self, tokens: list[str]):
        """Permite cambiar la temperatura desde el menú de configuración de Arena/CuteChess."""
        # Formato: setoption name Temperature value 0.2
        if "name" in tokens and "value" in tokens:
            name_idx = tokens.index("name") + 1
            val_idx = tokens.index("value") + 1
            opt_name = " ".join(tokens[name_idx:val_idx - 1]).lower()
            opt_val = tokens[val_idx]

            if opt_name == "temperature":
                try:
                    # En UCI los sliders suelen ser enteros (ej: 0 a 100 -> 0.0 a 1.0)
                    self.temperature = float(opt_val) / 100.0
                except ValueError:
                    pass

    def run(self):
        """Bucle principal de lectura de comandos UCI."""
        while True:
            try:
                line = sys.stdin.readline()
                if not line:
                    break
                
                line = line.strip()
                if not line:
                    continue

                tokens = line.split()
                cmd = tokens[0]

                if cmd == "uci":
                    self.send("id name MiniMind-Chess")
                    self.send("id author TuNombre")
                    # Exponer opción configurable en la interfaz gráfica (0 = Greedy, 100 = 1.0)
                    self.send("option name Temperature type spin default 10 min 0 max 100")
                    self.send("uciok")

                elif cmd == "isready":
                    self.load_model()
                    self.send("readyok")

                elif cmd == "ucinewgame":
                    if self.player:
                        self.player.reset()

                elif cmd == "position":
                    if self.player is None:
                        self.load_model()
                    self.handle_position(tokens)

                elif cmd == "setoption":
                    self.handle_setoption(tokens)

                elif cmd == "go":
                    if self.player is None:
                        self.load_model()
                    
                    best_move = self.player.generate_move(temperature=self.temperature)
                    if best_move:
                        self.send(f"bestmove {best_move}")
                    else:
                        self.send("bestmove 0000") # Código estándar cuando no hay jugadas (mate/ahogado)

                elif cmd == "quit":
                    break

            except Exception as e:
                # Cualquier error se envía a stderr para no romper la comunicación UCI
                sys.stderr.write(f"Error crítico UCI: {e}\n")


if __name__ == "__main__":
    # Ruta absoluta para evitar fallos cuando la GUI ejecuta el script desde otro directorio
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    WEIGHTS_FILE = os.path.join(BASE_DIR, "checkpoints", "minimind_chess_latest.pt")

    engine = UCIEngine(weights_path=WEIGHTS_FILE)
    engine.run()
Usa el código con precaución.

Cómo conectarlo a una Interfaz Gráfica (Arena / CuteChess)

Las interfaces de ajedrez esperan un archivo ejecutable (.exe o .sh), no un .py suelto. Tienes dos formas muy sencillas de conectarlo:

Opción A: Crear un lanzador rápido (Recomendado durante desarrollo)

1. En Windows (minimind.bat):
Crea un archivo llamado minimind.bat en la carpeta de tu proyecto con el siguiente contenido (ajusta la ruta a tu entorno virtual si usas venv o conda):bat
@echo off
python "C:\ruta\completa\a\tu\proyecto\uci_engine.py"
Usa el código con precaución.
2. En Linux / Mac (minimind.sh):bash
#!/bin/bash
python3 /ruta/completa/a/tu/proyecto/uci_engine.py
Usa el código con precaución.
Dale permisos de ejecución: chmod +x minimind.sh
3. Abre Arena o CuteChess → Engines / Motores → Install New Engine → selecciona tu archivo .bat o .sh y elige protocolo UCI.

Opción B: Empaquetar como .exe independiente (Para compartir)

Si quieres distribuir tu motor a otras personas sin que instalen Python:
bash
pip install pyinstaller
pyinstaller --onefile uci_engine.py
Usa el código con precaución.
Esto generará dist/uci_engine.exe (recuerda copiar la carpeta checkpoints/ junto al .exe).

Prueba rápida en consola (Sin instalar GUI)

Puedes verificar que tu motor responde correctamente al estándar UCI ejecutando python uci_engine.py en tu terminal y escribiendo estos comandos uno por uno:
1. Escribe uci → Debe responder id name MiniMind-Chess y uciok.
2. Escribe isready → Carga el modelo y responde readyok.
3. Escribe position startpos moves e2e4 e7e5 → Configura el tablero.
4. Escribe go → Debe responder algo como bestmove g1f3.
5. Escribe quit → Cierra el programa.
Con esto ya tienes el ciclo completo: datos, entrenamiento supervisado, refuerzo, benchmark y protocolo UCI. Si quieres llevarlo al siguiente nivel, dime si te interesa:
• Añadir búsqueda en árbol (MCTS) dentro de generate_move para que calcule varias jugadas hacia adelante usando las probabilidades de MiniMind
• Conectar el motor a Lichess usando lichess-bot para que juegue partidas reales online contra humanos y otros bots

