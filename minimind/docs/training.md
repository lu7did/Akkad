Para entrenar tu modelo MiniMind mediante aprendizaje por refuerzo (RL), el enfoque más estable, rápido y efectivo en modelos autorregresivos pequeños es REINFORCE con Baseline (o GRPO — Group Relative Policy Optimization, el método popularizado por DeepSeek y usado en el ecosistema MiniMind) utilizando Stockfish como entorno/juez.
En lugar de esperar cientos de jugadas para ver quién gana la partida (recompensa dispersa), Stockfish evalúa cada jugada al instante en centipeones, dando una señal de aprendizaje inmediata.

1. Cómo funciona el bucle de Refuerzo (GRPO / REINFORCE)

1. Generación (Rollout): El modelo juega partidas contra sí mismo (o contra una versión congelada de sí mismo) aplicando la máscara de jugadas legales.
2. Evaluación (Reward): Por cada jugada realizada, se consulta a Stockfish. Si la evaluación de la posición mejora (o se mantiene igual que la mejor jugada posible), la recompensa es alta; si comete un error (blunder), la recompensa es negativa.
3. Actualización de Política: Se refuerzan las probabilidades (log-probs) de las jugadas con recompensa positiva y se penalizan las que tuvieron recompensa negativa.

2. Requisitos Previos

Necesitas tener el binario de Stockfish instalado en tu sistema:
• Linux/Ubuntu: sudo apt install stockfish (ruta usual: /usr/games/stockfish)
• Windows: Descargar el .exe desde el sitio oficial de Stockfish y apuntar a su ruta.
• Mac: brew install stockfish

3. Código en Python: Entrenamiento por Refuerzo con Stockfish

Este código toma el MiniMindChess y ChessTokenizer del paso anterior y los entrena mediante RL.
python
import copy
import chess
import chess.engine
import torch
import torch.nn.functional as F

class ChessRLTrainer:
    def __init__(self, model, tokenizer, stockfish_path="/usr/games/stockfish", lr=1e-5, device="cuda"):
        self.model = model.to(device)
        self.tokenizer = tokenizer
        self.device = device
        self.optimizer = torch.optim.AdamW(self.model.parameters(), lr=lr)
        
        # Inicializar Stockfish como evaluador (árbitro)
        self.engine = chess.engine.SimpleEngine.popen_uci(stockfish_path)

    def get_stockfish_eval(self, board: chess.Board, time_limit=0.02) -> float:
        """Devuelve la evaluación en peones desde la perspectiva del jugador que acaba de mover."""
        if board.is_checkmate():
            return 100.0 # El jugador que acaba de mover dio mate
        if board.is_stalemate() or board.is_insufficient_material():
            return 0.0

        info = self.engine.analyse(board, chess.engine.Limit(time=time_limit))
        score = info["score"].relative
        
        if score.is_mate():
            # Mate en N jugadas -> puntuación alta positiva o negativa
            return 50.0 if score.mate() > 0 else -50.0
        
        # Convertir centipeones a peones y limitar entre -15 y 15 para estabilidad
        cp = max(-1500, min(1500, score.score())) / 100.0
        # Invertimos el signo porque 'board.turn' ahora es el turno del oponente
        return -cp

    def play_and_collect_episode(self, max_moves=80, temperature=0.8):
        """Juega una partida completa y recolecta log_probs y recompensas."""
        board = chess.Board()
        move_history = []
        
        log_probs = []
        rewards = []

        # Evaluación inicial (0.0)
        prev_eval = 0.0

        for _ in range(max_moves):
            if board.is_game_over():
                break

            # 1. Forward pass
            tokens = self.tokenizer.encode(move_history)
            input_tensor = torch.tensor([tokens], dtype=torch.long, device=self.device)
            logits = self.model(input_tensor)[0, -1, :]

            # 2. Enmascarar jugadas ilegales
            legal_moves_uci = [m.uci() for m in board.legal_moves]
            legal_ids = [self.tokenizer.vocab[m] for m in legal_moves_uci if m in self.tokenizer.vocab]

            mask = torch.full_like(logits, float('-inf'))
            mask[legal_ids] = 0.0
            filtered_logits = logits + mask

            # 3. Muestrear acción y guardar su log_prob (necesario para gradientes RL)
            probs = F.softmax(filtered_logits / temperature, dim=-1)
            dist = torch.distributions.Categorical(probs)
            action_id = dist.sample()
            log_prob = dist.log_prob(action_id)

            chosen_uci = self.tokenizer.inv_vocab[action_id.item()]
            
            # 4. Ejecutar jugada y calcular recompensa (Delta de evaluación)
            board.push(chess.Move.from_uci(chosen_uci))
            move_history.append(chosen_uci)

            current_eval = self.get_stockfish_eval(board)
            
            # La recompensa es cuánto mejoró o empeoró la posición respecto al turno anterior
            # Nota: prev_eval era desde la perspectiva del oponente, por eso se suma
            step_reward = current_eval + prev_eval
            prev_eval = current_eval

            log_probs.append(log_prob)
            rewards.append(step_reward)

        return log_probs, rewards

    def train_step(self, num_episodes=4):
        """Ejecuta varias partidas y actualiza los pesos mediante Policy Gradient."""
        self.model.train()
        self.optimizer.zero_grad()
        
        total_loss = 0.0
        avg_reward = 0.0

        for _ in range(num_episodes):
            log_probs, rewards = self.play_and_collect_episode()
            if not rewards:
                continue

            # Normalizar recompensas (Baseline) para reducir varianza en el entrenamiento
            rewards_t = torch.tensor(rewards, dtype=torch.float32, device=self.device)
            if len(rewards_t) > 1:
                rewards_t = (rewards_t - rewards_t.mean()) / (rewards_t.std() + 1e-8)

            # Calcular pérdida: -log_prob * ventaja
            episode_loss = 0.0
            for log_prob, R in zip(log_probs, rewards_t):
                episode_loss += -log_prob * R

            episode_loss = episode_loss / len(rewards)
            episode_loss.backward()
            
            total_loss += episode_loss.item()
            avg_reward += sum(rewards) / len(rewards)

        torch.nn.utils.clip_grad_norm_(self.model.parameters(), 1.0)
        self.optimizer.step()
        
        return total_loss / num_episodes, avg_reward / num_episodes

    def close(self):
        self.engine.quit()

# --- EJEMPLO DE EJECUCIÓN ---
if __name__ == "__main__":
    # Asumiendo que ya cargaste tu modelo pre-entrenado con partidas PGN
    # model.load_state_dict(torch.load("minimind_chess_pretrained.pt"))
    
    device = "cuda" if torch.cuda.is_available() else "cpu"
    tokenizer = ChessTokenizer()
    model = MiniMindChess(vocab_size=tokenizer.vocab_size)

    # Ajusta la ruta a tu binario de Stockfish
    rl_trainer = ChessRLTrainer(
        model=model, 
        tokenizer=tokenizer, 
        stockfish_path="/usr/games/stockfish", 
        lr=1e-5, # Learning rate muy bajo en RL para no destruir lo aprendido
        device=device
    )

    try:
        for epoch in range(1, 21):
            loss, reward = rl_trainer.train_step(num_episodes=4)
            print(f"Iteración RL {epoch:02d} | Loss: {loss:.4f} | Recompensa Media: {reward:.4f}")
    finally:
        rl_trainer.close()
Usa el código con precaución.

4. Detalles Críticos para que el RL Funcione

1. Nunca empieces RL desde cero: Si entrenas por refuerzo con pesos aleatorios, el modelo hará jugadas absurdas y tardará muchísimo en descubrir conceptos básicos como desarrollar piezas. Siempre debes hacer primero el pre-entrenamiento supervisado (SFT) con partidas reales y luego aplicar este script de RL para pulir la táctica.
2. Evitar el Reward Hacking (Penalización KL): En un entorno de producción más largo, si entrenas mucho con RL puro, el modelo puede olvidar cómo jugar aperturas variadas y repetir siempre la misma línea. Para evitarlo, se suele guardar una copia congelada del modelo base (ref_model) y restar a la recompensa la divergencia KL entre el modelo actual y el original.
3. Velocidad de Stockfish: En el ejemplo usamos time_limit=0.02 (20 milisegundos por jugada). Esto permite evaluar ~50 jugadas por segundo, lo cual equivale a unos 1,300 - 1,500 ELO de precisión táctica en Stockfish, más que suficiente para corregir los errores graves de un modelo neuronal ligero.

