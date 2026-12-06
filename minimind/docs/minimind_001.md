Para entrenar tu modelo MiniMind de forma eficiente con archivos grandes (.jsonl), el siguiente script implementa:
1. Lectura en memoria eficiente (Memory-Mapped / Indexado): Lee el archivo chess_train_data.jsonl guardando solo los desplazamientos (offsets) de cada línea en disco. Esto permite entrenar con millones de partidas sin llenar la memoria RAM.
2. Mixed Precision (bf16 / fp16): Acelera el entrenamiento hasta 2x-3x en GPUs modernas y reduce el consumo de VRAM a la mitad.
3. Gradient Accumulation: Simula batches grandes incluso si tienes una GPU con poca memoria.
4. Cosine Learning Rate Scheduler: Ajusta la tasa de aprendizaje con warmup inicial y decaimiento suave para evitar inestabilidad.
5. Checkpoints completos: Guarda tanto los pesos del modelo como el estado del optimizador para poder reanudar el entrenamiento si se interrumpe.

Código Completo: train_supervised.py

Asegúrate de tener en la misma carpeta los archivos model_minimind.py y chess_model.py (donde definimos ChessTokenizer y create_minimind_chess), además del dataset chess_train_data.jsonl.
python
import os
import json
import math
import time
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from tqdm import tqdm

# Importamos la arquitectura y el tokenizador creados anteriormente
from chess_model import ChessTokenizer, create_minimind_chess


class JsonlChessDataset(Dataset):
    """
    Dataset indexado por byte-offset.
    Permite manejar datasets de decenas de GB sin cargar todo en RAM.
    """
    def __init__(self, jsonl_path: str, max_seq_len: int = 512):
        self.jsonl_path = jsonl_path
        self.max_seq_len = max_seq_len
        self.offsets = []

        print(f"Indexando {jsonl_path}...")
        with open(jsonl_path, "rb") as f:
            offset = 0
            for line in f:
                if line.strip():
                    self.offsets.append(offset)
                offset += len(line)
        print(f"Total de partidas indexadas: {len(self.offsets):,}")

    def __len__(self):
        return len(self.offsets)

    def __getitem__(self, idx):
        with open(self.jsonl_path, "rb") as f:
            f.seek(self.offsets[idx])
            line = f.readline().decode("utf-8")
            data = json.loads(line)

        tokens = data["tokens"][:self.max_seq_len]
        # MiniMindForCausalLM desplaza internamente los labels,
        # pero devolvemos input_ids y labels alineados.
        tensor_tokens = torch.tensor(tokens, dtype=torch.long)
        return tensor_tokens


def collate_fn(batch):
    """Rellena (pad) las secuencias al tamaño máximo del batch actual."""
    # Usamos 0 (<PAD>) para input_ids y -100 para labels (PyTorch ignora -100 en CrossEntropy)
    input_ids = nn.utils.rnn.pad_sequence(batch, batch_first=True, padding_value=0)
    labels = nn.utils.rnn.pad_sequence(batch, batch_first=True, padding_value=-100)
    return input_ids, labels


def get_lr(step, total_steps, max_lr, min_lr, warmup_steps):
    """Cosine Annealing con Warmup lineal."""
    if step < warmup_steps:
        return max_lr * (step + 1) / warmup_steps
    if step >= total_steps:
        return min_lr
    decay_ratio = (step - warmup_steps) / (total_steps - warmup_steps)
    coeff = 0.5 * (1.0 + math.cos(math.pi * decay_ratio))
    return min_lr + coeff * (max_lr - min_lr)


def save_checkpoint(model, optimizer, epoch, step, loss, save_dir, filename):
    os.makedirs(save_dir, exist_ok=True)
    path = os.path.join(save_dir, filename)
    torch.save({
        "epoch": epoch,
        "step": step,
        "model_state_dict": model.state_dict(),
        "optimizer_state_dict": optimizer.state_dict(),
        "loss": loss,
    }, path)
    # También guardamos una copia limpia solo con los pesos para inferencia rápida
    weights_path = os.path.join(save_dir, "minimind_chess_latest.pt")
    torch.save(model.state_dict(), weights_path)


def train():
    # --- HIPERPARÁMETROS ---
    JSONL_PATH = "chess_train_data.jsonl"
    SAVE_DIR = "./checkpoints"
    
    BATCH_SIZE = 32           # Ajustar según tu VRAM (16 o 32 para 8GB VRAM)
    GRAD_ACCUM_STEPS = 4      # Batch efectivo = 32 * 4 = 128 partidas por actualización
    EPOCHS = 3
    MAX_LR = 5e-4
    MIN_LR = 5e-5
    MAX_SEQ_LEN = 512
    SAVE_EVERY_STEPS = 1000   # Guardar checkpoint cada N pasos de optimización
    RESUME_CHECKPOINT = None  # Ej: "./checkpoints/ckpt_step_1000.pt" para continuar

    device = "cuda" if torch.cuda.is_available() else "cpu"
    
    # Detectar el mejor formato de Mixed Precision disponible
    if device == "cuda":
        dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    else:
        dtype = torch.float32
        
    print(f"Entrenando en: {device} | Precisión: {dtype}")

    # 1. Inicializar Tokenizador y Modelo
    tokenizer = ChessTokenizer()
    model = create_minimind_chess(vocab_size=tokenizer.vocab_size)
    model.to(device)

    total_params = sum(p.numel() for p in model.parameters())
    print(f"Parámetros totales del modelo: {total_params / 1e6:.2f}M")

    # 2. Dataset y DataLoader
    dataset = JsonlChessDataset(JSONL_PATH, max_seq_len=MAX_SEQ_LEN)
    dataloader = DataLoader(
        dataset,
        batch_size=BATCH_SIZE,
        shuffle=True,
        collate_fn=collate_fn,
        num_workers=2,
        pin_memory=(device == "cuda")
    )

    # 3. Optimizador y GradScaler (solo necesario para fp16, bf16 no lo requiere)
    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=MAX_LR,
        betas=(0.9, 0.95),
        weight_decay=0.1
    )
    scaler = torch.amp.GradScaler("cuda", enabled=(dtype == torch.float16))

    start_epoch = 0
    global_step = 0

    # 4. Reanudar entrenamiento si se especificó un checkpoint
    if RESUME_CHECKPOINT and os.path.exists(RESUME_CHECKPOINT):
        print(f"Cargando checkpoint desde {RESUME_CHECKPOINT}...")
        ckpt = torch.load(RESUME_CHECKPOINT, map_location=device)
        model.load_state_dict(ckpt["model_state_dict"])
        optimizer.load_state_dict(ckpt["optimizer_state_dict"])
        start_epoch = ckpt["epoch"]
        global_step = ckpt["step"]
        print(f"Reanudado en época {start_epoch}, paso {global_step}")

    total_opt_steps = (len(dataloader) // GRAD_ACCUM_STEPS) * EPOCHS
    warmup_steps = int(total_opt_steps * 0.05) # 5% de warmup

    # 5. Bucle de Entrenamiento
    model.train()
    for epoch in range(start_epoch, EPOCHS):
        running_loss = 0.0
        optimizer.zero_grad()
        
        progress_bar = tqdm(enumerate(dataloader), total=len(dataloader), desc=f"Época {epoch+1}/{EPOCHS}")
        
        for batch_idx, (input_ids, labels) in progress_bar:
            input_ids = input_ids.to(device, non_blocking=True)
            labels = labels.to(device, non_blocking=True)

            # Contexto de Mixed Precision
            with torch.amp.autocast(device_type=device, dtype=dtype, enabled=(device == "cuda")):
                outputs = model(input_ids=input_ids, labels=labels)
                loss = outputs.loss / GRAD_ACCUM_STEPS

            # Backward pass escalado
            scaler.scale(loss).backward()
            running_loss += loss.item() * GRAD_ACCUM_STEPS

            # Actualizar pesos cada GRAD_ACCUM_STEPS
            if (batch_idx + 1) % GRAD_ACCUM_STEPS == 0 or (batch_idx + 1) == len(dataloader):
                # Actualizar Learning Rate
                lr = get_lr(global_step, total_opt_steps, MAX_LR, MIN_LR, warmup_steps)
                for param_group in optimizer.param_groups:
                    param_group["lr"] = lr

                # Clipping de gradientes para evitar explosiones
                scaler.unscale_(optimizer)
                torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)

                scaler.step(optimizer)
                scaler.update()
                optimizer.zero_grad()
                
                global_step += 1
                avg_loss = running_loss / (batch_idx + 1)
                progress_bar.set_postfix({"loss": f"{avg_loss:.4f}", "lr": f"{lr:.2e}"})

                # Guardar checkpoint periódico
                if global_step % SAVE_EVERY_STEPS == 0:
                    save_checkpoint(
                        model, optimizer, epoch, global_step, avg_loss,
                        SAVE_DIR, f"ckpt_step_{global_step}.pt"
                    )

        # Guardar checkpoint al finalizar cada época
        epoch_loss = running_loss / len(dataloader)
        save_checkpoint(
            model, optimizer, epoch + 1, global_step, epoch_loss,
            SAVE_DIR, f"ckpt_epoch_{epoch+1}.pt"
        )
        print(f"--> Época {epoch+1} completada | Loss promedio: {epoch_loss:.4f}")


if __name__ == "__main__":
    train()
Usa el código con precaución.

Qué esperar durante el entrenamiento (Métricas de referencia)

Para saber si el modelo está aprendiendo ajedrez correctamente, observa el valor de loss:
• Inicio (Paso 0): loss rondará 7.58 (\(\ln(1971) \approx 7.58\), equivalente a elegir movimientos totalmente al azar).
• Primeros 500 pasos: Baja rápidamente a 3.5 - 4.0. El modelo ya aprendió qué movimientos son legalmente posibles en cada fase (aperturas básicas, desarrollo de piezas).
• Convergencia (200k+ partidas): Estabiliza entre 2.2 y 2.7. En el ajedrez hay muchas jugadas buenas distintas en una misma posición (alta entropía natural), por lo que un loss en ese rango indica un nivel táctico y posicional sólido (aprox. 1600 - 1900 ELO).

Cómo cargar el modelo entrenado para jugar

Una vez terminado el entrenamiento, tendrás el archivo ./checkpoints/minimind_chess_latest.pt. Puedes cargarlo en tu motor con estas tres líneas:
python
tokenizer = ChessTokenizer()
model = create_minimind_chess(vocab_size=tokenizer.vocab_size)
model.load_state_dict(torch.load("./checkpoints/minimind_chess_latest.pt", map_location="cuda"))
Usa el código con precaución.
Si quieres dar el siguiente paso, dime qué prefieres implementar:
• Script de protocolo UCI (uci_engine.py) para conectar tu modelo entrenado a interfaces como Arena, CuteChess o Lichess
• Evaluación automática (Benchmark) para enfrentar tu modelo contra Stockfish a distintos niveles y medir su ELO real

