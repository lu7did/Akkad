class MiniMindChessEngine:
    def __init__(self, model: MiniMindChess, tokenizer: ChessTokenizer, device="cuda"):
        self.model = model.to(device)
        self.model.eval()
        self.tokenizer = tokenizer
        self.device = device
        self.board = chess.Board()
        self.move_history = []

    def reset(self):
        self.board.reset()
        self.move_history = []

    def push_opponent_move(self, uci_move: str):
        move = chess.Move.from_uci(uci_move)
        if move in self.board.legal_moves:
            self.board.push(move)
            self.move_history.append(uci_move)
        else:
            raise ValueError(f"Jugada ilegal recibida: {uci_move}")

    @torch.no_grad()
    def generate_move(self, temperature=0.7) -> str:
        if self.board.is_game_over():
            return None

        # 1. Preparar contexto
        tokens = self.tokenizer.encode(self.move_history)
        input_tensor = torch.tensor([tokens], dtype=torch.long, device=self.device)

        # 2. Obtener predicciones del último token
        logits = self.model(input_tensor)[0, -1, :] # Shape: [vocab_size]

        # 3. FILTRO DE LEGALIDAD: Enmascarar movimientos ilegales
        legal_moves_uci = [move.uci() for move in self.board.legal_moves]
        legal_token_ids = [self.tokenizer.vocab[m] for m in legal_moves_uci if m in self.tokenizer.vocab]

        mask = torch.full_like(logits, float('-inf'))
        mask[legal_token_ids] = 0.0
        filtered_logits = logits + mask

        # 4. Selección de jugada (Sampling con temperatura o Greedy)
        if temperature == 0.0:
            next_token_id = torch.argmax(filtered_logits).item()
        else:
            probs = F.softmax(filtered_logits / temperature, dim=-1)
            next_token_id = torch.multinomial(probs, num_samples=1).item()

        chosen_uci = self.tokenizer.inv_vocab[next_token_id]
        
        # 5. Actualizar tablero interno
        self.board.push(chess.Move.from_uci(chosen_uci))
        self.move_history.append(chosen_uci)
        
        return chosen_uci

# --- EJEMPLO DE USO ---
if __name__ == "__main__":
    device = "cuda" if torch.cuda.is_available() else "cpu"
    tokenizer = ChessTokenizer()
    model = MiniMindChess(vocab_size=tokenizer.vocab_size)
    
    # Ejemplo de partidas dummy para probar el flujo
    sample_games = [
        ["e2e4", "e7e5", "g1f3", "b8c6", "f1b5", "a7a6"],
        ["d2d4", "d7d5", "c2c4", "e7e6", "b1c3", "g8f6"]
    ]
    
    dataset = ChessDataset(sample_games, tokenizer)
    loader = DataLoader(dataset, batch_size=2, collate_fn=collate_fn)
    
    # Entrenar brevemente
    train_model(model, loader, epochs=3, device=device)
    
    # Jugar
    engine = MiniMindChessEngine(model, tokenizer, device=device)
    engine.push_opponent_move("e2e4")
    respuesta = engine.generate_move(temperature=0.5)
    print(f"El motor responde: {respuesta}")
    print(engine.board)

