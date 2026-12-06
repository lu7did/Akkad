import chess

class ChessTokenizer:
    def __init__(self):
        self.vocab = {"<PAD>": 0, "<BOS>": 1, "<EOS>": 2}
        self._build_vocab()
        self.inv_vocab = {v: k for k, v in self.vocab.items()}

    def _build_vocab(self):
        # Generar todos los movimientos posibles origen -> destino
        squares = [chess.square_name(i) for i in range(64)]
        promotions = ['q', 'r', 'b', 'n']
        
        for sq1 in squares:
            for sq2 in squares:
                if sq1 != sq2:
                    move = sq1 + sq2
                    self.vocab[move] = len(self.vocab)
                    # Agregar coronaciones si es fila 7 a 8 o 2 a 1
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

