import os
import io
import gzip
import json
import math
import requests
import zstandard as zstd
import chess
import chess.pgn
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import Dataset, DataLoader
from tqdm import tqdm


# ==============================================================================
# 1. DESCARGA AUTOMÁTICA DE LA ARQUITECTURA MINIMIND
# ==============================================================================
def ensure_minimind_architecture():
    if not os.path.exists("model_minimind.py"):
        print("Descargando arquitectura oficial model_minimind.py desde GitHub...")
        #url = "https://githubusercontent.com"
#        url = "https://github.com/jingyaogong/minimind/blob/master/model/model_minimind.py"
#        r = requests.get(url)
#        r.raise_for_status()
#        with open("model_minimind.py", "wb") as f:
#            f.write(r.content)
        print("model_minimind.py descargado correctamente.")

ensure_minimind_architecture()
from model_minimind import MiniMindConfig, MiniMindForCausalLM


# ==============================================================================
# 2. TOKENIZADOR Y MODELO ADAPTADO
# ==============================================================================
class ChessTokenizer:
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

    def decode(self, token_ids: list[int]) -> list[str]:
        return [self.inv_vocab[t] for t in token_ids if t > 2]

    @property
    def vocab_size(self):
        return len(self.vocab)


def create_minimind_chess(vocab_size: int):
    config = MiniMindConfig(
        vocab_size=vocab_size,
        hidden_size=384,          # Tamaño compacto e ideal para ajedrez (~15M params)
        num_hidden_layers=8,
        num_attention_heads=8,
        max_position_embeddings=512,
        use_moe=False
    )
    return MiniMindForCausalLM(config)


# ==============================================================================
# 3. DESCARGA POR ENLACE Y PROCESAMIENTO DE PGN -> JSONL
# ==============================================================================
def download_and_process_pgn(
    pgn_url: str,
    output_jsonl: str = "chess_train_data.jsonl",
    max_games: int = 100000,
    min_elo: int = 1800
):
    """
    Descarga un PGN desde un enlace en streaming (soporta .pgn, .pgn.zst y .pgn.gz),
    filtra las partidas y guarda los tokens en formato JSONL.
    """
    tokenizer = ChessTokenizer()
    print(f"\nComienza download")
    print(f"\nConectando a: {pgn_url}")
    response = requests.get(pgn_url, stream=True)
    response.raise_for_status()

    # Detectar formato de compresión por la URL
    if pgn_url.endswith(".zst"):
        dctx = zstd.ZstdDecompressor()
        stream_reader = dctx.stream_reader(response.raw)
        text_stream = io.TextIOWrapper(stream_reader, encoding="utf-8", errors="ignore")
    elif pgn_url.endswith(".gz"):
        gz_stream = gzip.GzipFile(fileobj=response.raw)
        text_stream = io.TextIOWrapper(gz_stream, encoding="utf-8", errors="ignore")
    else:
        response.raw.decode_content = True
        text_stream = io.TextIOWrapper(response.raw, encoding="utf-8", errors="ignore")

    saved_count = 0
    scanned_count = 0
    pbar = tqdm(total=max_games, desc="Partidas válidas extraídas")

    with open(output_jsonl, "w", encoding="utf-8") as out_f:
        while saved_count < max_games:
            game = chess.pgn.read_game(text_stream)
            if game is None:
                break
            scanned_count += 1

            # Filtrar solo ajedrez estándar
            if game.headers.get("Variant", "Standard") != "Standard":
                continue

            # Filtrar por ELO (si el PGN contiene cabeceras WhiteElo/BlackElo)
            try:
                w_elo = int(game.headers.get("WhiteElo", min_elo))
                b_elo = int(game.headers.get("BlackElo", min_elo))
                if w_elo < min_elo or b_elo < min_elo:
                    continue
            except ValueError:
                pass

            uci_moves = [move.uci() for move in game.mainline_moves()]
            if len(uci_moves) < 10:  # Descartar partidas muy cortas
                continue

            tokens = tokenizer.encode(uci_moves) + [tokenizer.vocab["<EOS>"]]
            out_f.write(json.dumps({"tokens": tokens}) + "\n")

            saved_count += 1
            pbar.update(1)

    pbar.close()
    print(f"Procesamiento finalizado. Escaneadas: {scanned_count:,} | Guardadas: {saved_count:,}")
    return saved_count


# ==============================================================================
# 4. DATASET INDEXADO Y ENTRENAMIENTO DE MINIMIND
# ==============================================================================
class JsonlChessDataset(Dataset):
    def __init__(self, jsonl_path: str, max_seq_len: int = 512):
        self.jsonl_path = jsonl_path
        self.max_seq_len = max_seq_len
        self.offsets = []
        with open(jsonl_path, "rb") as f:
            offset = 0
            for line in f:
                if line.strip():
                    self.offsets.append(offset)
                offset += len(line)

    def __len__(self):
        return len(self.offsets)

    def __getitem__(self, idx):
        with open(self.jsonl_path, "rb") as f:
            f.seek(self.offsets[idx])
            data = json.loads(f.readline().decode("utf-8"))
        return torch.tensor(data["tokens"][:self.max_seq_len], dtype=torch.long)


def collate_fn(batch):
    input_ids = nn.utils.rnn.pad_sequence(batch, batch_first=True, padding_value=0)
    labels = nn.utils.rnn.pad_sequence(batch, batch_first=True, padding_value=-100)
    return input_ids, labels


def train_minimind(
    jsonl_path: str,
    output_weights: str = "minimind_chess_trained.pt",
    epochs: int = 3,
    batch_size: int = 32,
    lr: float = 5e-4
):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.bfloat16 if (device == "cuda" and torch.cuda.is_bf16_supported()) else (
        torch.float16 if device == "cuda" else torch.float32
    )
    print(f"\nIniciando entrenamiento en {device} (precisión: {dtype})...")

    tokenizer = ChessTokenizer()
    model = create_minimind_chess(vocab_size=tokenizer.vocab_size).to(device)

    dataset = JsonlChessDataset(jsonl_path)
    if len(dataset) == 0:
        raise RuntimeError("El dataset está vacío. Revisa el enlace PGN o baja el filtro min_elo.")

    dataloader = DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=True,
        collate_fn=collate_fn,
        num_workers=2 if device == "cuda" else 0,
        pin_memory=(device == "cuda")
    )

    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.1)
    scaler = torch.amp.GradScaler("cuda", enabled=(dtype == torch.float16))
    total_steps = len(dataloader) * epochs
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=total_steps, eta_min=1e-5)

    model.train()
    for epoch in range(epochs):
        total_loss = 0.0
        pbar = tqdm(dataloader, desc=f"Época {epoch + 1}/{epochs}")

        for input_ids, labels in pbar:
            input_ids = input_ids.to(device, non_blocking=True)
            labels = labels.to(device, non_blocking=True)

            optimizer.zero_grad()
            with torch.amp.autocast(device_type=device, dtype=dtype, enabled=(device == "cuda")):
                outputs = model(input_ids=input_ids, labels=labels)
                loss = outputs.loss

            scaler.scale(loss).backward()
            scaler.unscale_(optimizer)
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            scaler.step(optimizer)
            scaler.update()
            scheduler.step()

            total_loss += loss.item()
            pbar.set_postfix({"loss": f"{loss.item():.4f}"})

        print(f"--> Fin Época {epoch + 1} | Loss promedio: {total_loss / len(dataloader):.4f}")

    torch.save(model.state_dict(), output_weights)
    print(f"\n¡Entrenamiento completado! Red guardada en: {output_weights}")
    return model, tokenizer


# ==============================================================================
# 5. PRUEBA RÁPIDA DE INFERENCIA CON JUGADAS LEGALES
# ==============================================================================
@torch.no_grad()
def test_trained_model(model, tokenizer, moves_so_far=["e2e4", "e7e5"]):
    device = next(model.parameters()).device
    model.eval()
    board = chess.Board()
    for m in moves_so_far:
        board.push(chess.Move.from_uci(m))

    tokens = tokenizer.encode(moves_so_far)
    input_tensor = torch.tensor([tokens], dtype=torch.long, device=device)
    logits = model(input_tensor).logits[0, -1, :]

    # Enmascarar jugadas ilegales
    legal_uci = [m.uci() for m in board.legal_moves]
    legal_ids = [tokenizer.vocab[m] for m in legal_uci if m in tokenizer.vocab]
    mask = torch.full_like(logits, float('-inf'))
    mask[legal_ids] = 0.0
    
    best_id = torch.argmax(logits + mask).item()
    respuesta = tokenizer.inv_vocab[best_id]

    print(f"\nPrueba tras {moves_so_far}: MiniMind responde -> {respuesta}")

#==============================================================================


PGN_URL = "https://lichess.org"
JSONL_FILE = "chess_train_data.jsonl"
WEIGHTS_FILE = "minimind_chess_trained.pt"

# Paso 1: Descargar desde URL y convertir a JSONL
print(f"Ejecuta pasos de download de pgn")
download_and_process_pgn(
      pgn_url=PGN_URL,
      output_jsonl=JSONL_FILE,
      max_games=50000,   # Cantidad de partidas a extraer (ajusta según tu tiempo/GPU)
      min_elo=1800       # Nivel mínimo de los jugadores
  )
# Paso 2: Entrenar la red neuronal MiniMind
print(f"Entrena red neuronal")
model, tokenizer = train_minimind(
      jsonl_path=JSONL_FILE,
      output_weights=WEIGHTS_FILE,
      epochs=3,
      batch_size=32,
      lr=5e-4
   )
  
print(f"Prueba red minima")
test_trained_model(model, tokenizer, moves_so_far=["e2e4", "e7e5"])
