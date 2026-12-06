import torch
import torch.nn as nn
import torch.nn.functional as F

class MiniMindChess(nn.Module):
    def __init__(self, vocab_size, d_model=256, n_heads=8, n_layers=6, max_seq_len=512):
        super().__init__()
        self.token_emb = nn.Embedding(vocab_size, d_model)
        self.pos_emb = nn.Embedding(max_seq_len, d_model)
        
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=d_model,
            nhead=n_heads,
            dim_feedforward=d_model * 4,
            dropout=0.1,
            activation="gelu",
            batch_first=True,
            norm_first=True # Pre-LN como en Llama/MiniMind
        )
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=n_layers)
        self.lm_head = nn.Linear(d_model, vocab_size, bias=False)
        
        # Weight tying (compartir pesos entre embedding y salida)
        self.lm_head.weight = self.token_emb.weight

    def forward(self, idx):
        B, T = idx.shape
        device = idx.device
        
        pos = torch.arange(0, T, dtype=torch.long, device=device).unsqueeze(0)
        x = self.token_emb(idx) + self.pos_emb(pos)
        
        # Máscara causal para que no vea jugadas futuras
        causal_mask = nn.Transformer.generate_square_subsequent_mask(T).to(device)
        
        x = self.transformer(x, mask=causal_mask, is_causal=True)
        logits = self.lm_head(x)
        return logits

