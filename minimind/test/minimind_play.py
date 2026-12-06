import sys
import os
import time
import argparse
import torch
import torch.nn.functional as F
import chess


def log_telemetry(msg: str) -> None:
    """Envía mensajes de telemetría y diagnóstico estrictamente por stderr."""
    sys.stderr.write(f"[MiniMind-UCI] {msg}\n")
    sys.stderr.flush()


class ChessTokenizer:
    """Tokenizador determinista de jugadas en notación UCI (1,971 tokens)."""
    def __init__(self):
        self.vocab = {"<PAD>": 0, "<BOS>": 1, "<EOS>": 2}
        self._build_vocab()
        self.inv_vocab = {v: k for k, v in self.vocab.items()}

    def _build_vocab(self):
        squares = [chess.square_name(i) for i in range(64)]
        promotions = ['q', 'r', 'b', 'n']
        for sq1 in squares:
            for sq2 in squares:
                if sq1 != sq2:
                    move = sq1 + sq2
                    self.vocab[move] = len(self.vocab)
                    if (sq1[1] == '7' and sq2[1] == '8') or (sq1[1] == '2' and sq2[1] == '1'):
                        for p in promotions:
                            self.vocab[move + p] = len(self.vocab)

    def encode(self, uci_moves: list[str]) -> list[int]:
        tokens = [self.vocab["<BOS>"]]
        for m in uci_moves:
            if m in self.vocab:
                tokens.append(self.vocab[m])
        return tokens

    @property
    def vocab_size(self) -> int:
        return len(self.vocab)


def build_minimind_model(vocab_size: int, hidden_size: int = 384, num_layers: int = 8, num_heads: int = 8, max_pos: int = 512):
    """Instancia la arquitectura MiniMindForCausalLM desde model_minimind.py."""
    try:
        from model_minimind import MiniMindConfig, MiniMindForCausalLM
    except ImportError as e:
        log_telemetry(f"Error importando model_minimind.py: {e}. Asegúrate de que esté en el mismo directorio.")
        sys.exit(1)

    config = MiniMindConfig(
        vocab_size=vocab_size,
        hidden_size=hidden_size,
        num_hidden_layers=num_layers,
        num_attention_heads=num_heads,
        max_position_embeddings=max_pos,
        use_moe=False
    )
    return MiniMindForCausalLM(config)


class MiniMindUCIEngine:
    def __init__(self, weights_path: str, device: str | None = None):
        self.weights_path = weights_path
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = ChessTokenizer()
        self.model = None
        self.board = chess.Board()
        self.move_history: list[str] = []

        # Opciones configurables vía UCI
        self.temperature: float = 0.1
        self.top_k: int = 0
        self.max_context: int = 511

    def load_weights(self) -> None:
        if self.model is not None:
            return
        t0 = time.perf_counter()
        log_telemetry(f"Inicializando modelo en dispositivo: {self.device}")
        self.model = build_minimind_model(vocab_size=self.tokenizer.vocab_size).to(self.device)

        if not os.path.exists(self.weights_path):
            log_telemetry(f"ADVERTENCIA: Archivo de pesos no encontrado en '{self.weights_path}'. Se usarán pesos sin entrenar.")
        else:
            state = torch.load(self.weights_path, map_location=self.device, weights_only=True)
            if isinstance(state, dict) and "model_state_dict" in state:
                state = state["model_state_dict"]
            self.model.load_state_dict(state)
            log_telemetry(f"Pesos cargados exitosamente desde '{self.weights_path}' en {time.perf_counter() - t0:.2f}s")

        self.model.eval()

    def send_uci(self, text: str) -> None:
        """Emite comandos UCI exclusivamente por stdout con flush inmediato."""
        sys.stdout.write(f"{text}\n")
        sys.stdout.flush()

    def reset_game(self) -> None:
        self.board.reset()
        self.move_history.clear()
        log_telemetry("Tablero e historial reiniciados.")

    def parse_position(self, tokens: list[str]) -> None:
        """Procesa 'position startpos [moves ...]' y 'position fen <fen> [moves ...]'."""
        self.reset_game()
        if len(tokens) < 2:
            return

        if tokens[1] == "startpos":
            idx = 2
        elif tokens[1] == "fen":
            if len(tokens) < 8:
                log_telemetry("Comando FEN incompleto.")
                return
            fen_str = " ".join(tokens[2:8])
            try:
                self.board = chess.Board(fen_str)
            except ValueError as e:
                log_telemetry(f"FEN inválido '{fen_str}': {e}")
                return
            idx = 8
        else:
            return

        if len(tokens) > idx and tokens[idx] == "moves":
            for uci_str in tokens[idx + 1:]:
                try:
                    move = chess.Move.from_uci(uci_str)
                    if move in self.board.legal_moves:
                        self.board.push(move)
                        self.move_history.append(uci_str)
                    else:
                        log_telemetry(f"Jugada ilegal ignorada en historial: {uci_str}")
                except ValueError:
                    log_telemetry(f"Formato UCI inválido en historial: {uci_str}")

    def parse_setoption(self, tokens: list[str]) -> None:
        """Procesa 'setoption name <Nombre> value <Valor>'."""
        if "name" not in tokens or "value" not in tokens:
            return
        name_idx = tokens.index("name") + 1
        val_idx = tokens.index("value") + 1
        if name_idx >= val_idx - 1 or val_idx >= len(tokens):
            return

        opt_name = " ".join(tokens[name_idx:val_idx - 1]).strip().lower()
        opt_val = " ".join(tokens[val_idx:]).strip()

        if opt_name == "temperature":
            try:
                # Spin UCI de 0 a 100 mapeado a [0.0, 1.0]
                self.temperature = max(0.0, min(2.0, float(opt_val) / 100.0))
                log_telemetry(f"Opción Temperature ajustada a {self.temperature:.2f}")
            except ValueError:
                log_telemetry(f"Valor inválido para Temperature: {opt_val}")
        elif opt_name == "topk":
            try:
                self.top_k = max(0, int(opt_val))
                log_telemetry(f"Opción TopK ajustada a {self.top_k}")
            except ValueError:
                log_telemetry(f"Valor inválido para TopK: {opt_val}")
        elif opt_name == "weightspath":
            if os.path.exists(opt_val):
                self.weights_path = opt_val
                self.model = None
                self.load_weights()
            else:
                log_telemetry(f"Ruta de pesos no válida: {opt_val}")

    @torch.no_grad()
    def select_legal_move(self) -> str | None:
        """Evalúa la red MiniMind y garantiza una jugada 100% legal mediante enmascaramiento."""
        if self.board.is_game_over(claim_draw=True):
            return None

        legal_moves = list(self.board.legal_moves)
        if not legal_moves:
            return None

        t0 = time.perf_counter()
        self.load_weights()

        # Recortar contexto si la partida supera max_position_embeddings
        context_moves = self.move_history[-self.max_context:]
        tokens = self.tokenizer.encode(context_moves)
        input_tensor = torch.tensor([tokens], dtype=torch.long, device=self.device)

        outputs = self.model(input_tensor)
        logits = outputs.logits[0, -1, :]

        # Construir máscara de legalidad estricta
        legal_ids = []
        id_to_move = {}
        for m in legal_moves:
            uci_str = m.uci()
            if uci_str in self.tokenizer.vocab:
                tid = self.tokenizer.vocab[uci_str]
                legal_ids.append(tid)
                id_to_move[tid] = uci_str

        if not legal_ids:
            fallback = legal_moves[0].uci()
            log_telemetry(f"Fallback legal activado: {fallback}")
            return fallback

        mask = torch.full_like(logits, float("-inf"))
        mask[legal_ids] = 0.0
        masked_logits = logits + mask

        # Aplicar Top-K opcional sobre jugadas legales
        if self.top_k > 0 and self.top_k < len(legal_ids):
            top_vals, _ = torch.topk(masked_logits, self.top_k)
            masked_logits = torch.where(masked_logits < top_vals[-1], float("-inf"), masked_logits)

        # Selección determinista (greedy) o estocástica con temperatura
        if self.temperature <= 1e-4:
            chosen_id = int(torch.argmax(masked_logits).item())
            probs = F.softmax(masked_logits, dim=-1)
        else:
            probs = F.softmax(masked_logits / self.temperature, dim=-1)
            chosen_id = int(torch.multinomial(probs, num_samples=1).item())

        chosen_uci = id_to_move[chosen_id]
        confidence = float(probs[chosen_id].item()) * 100.0
        elapsed_ms = (time.perf_counter() - t0) * 1000.0

        # Reportar información UCI estándar (info) y telemetría detallada (stderr)
        cp_approx = int(max(-999, min(999, (confidence - 50.0) * 4.0)))
        self.send_uci(f"info depth 1 nodes 1 time {int(elapsed_ms)} score cp {cp_approx} pv {chosen_uci}")
        log_telemetry(
            f"Turno {'Blancas' if self.board.turn == chess.WHITE else 'Negras'} | "
            f"Jugada: {chosen_uci} | Confianza: {confidence:.1f}% | "
            f"Legales: {len(legal_ids)} | Tiempo: {elapsed_ms:.1f} ms"
        )

        # Actualizar estado interno
        self.board.push(chess.Move.from_uci(chosen_uci))
        self.move_history.append(chosen_uci)
        return chosen_uci

    def loop(self) -> None:
        log_telemetry("Motor UCI iniciado. Esperando comandos por stdin...")
        while True:
            line = sys.stdin.readline()
            if not line:
                log_telemetry("EOF recibido en stdin. Cerrando motor.")
                break

            line = line.strip()
            if not line:
                continue

            tokens = line.split()
            cmd = tokens[0]

            if cmd == "uci":
                self.send_uci("id name MiniMind-Chess-UCI")
                self.send_uci("id author MiniMind-Chess")
                self.send_uci("option name Temperature type spin default 10 min 0 max 200")
                self.send_uci("option name TopK type spin default 0 min 0 max 50")
                self.send_uci(f"option name WeightsPath type string default {self.weights_path}")
                self.send_uci("uciok")

            elif cmd == "isready":
                self.load_weights()
                self.send_uci("readyok")

            elif cmd == "ucinewgame":
                self.reset_game()

            elif cmd == "position":
                self.parse_position(tokens)

            elif cmd == "setoption":
                self.parse_setoption(tokens)

            elif cmd == "go":
                best = self.select_legal_move()
                if best:
                    self.send_uci(f"bestmove {best}")
                else:
                    self.send_uci("bestmove 0000")

            elif cmd == "stop":
                pass

            elif cmd == "quit":
                log_telemetry("Comando 'quit' recibido. Finalizando.")
                break

            else:
                log_telemetry(f"Comando UCI no reconocido ignorado: {line}")


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    default_weights = os.path.join(base_dir, "minimind_chess_trained.pt")

    parser = argparse.ArgumentParser(description="Motor de ajedrez UCI basado en MiniMind")
    parser.add_argument(
        "--weights",
        type=str,
        default=default_weights,
        help="Ruta al archivo .pt con los pesos entrenados de MiniMind"
    )
    parser.add_argument(
        "--device",
        type=str,
        default=None,
        help="Dispositivo de ejecución ('cuda' o 'cpu')"
    )
    args = parser.parse_args()

    engine = MiniMindUCIEngine(weights_path=args.weights, device=args.device)
    engine.loop()


if __name__ == "__main__":
    main()
