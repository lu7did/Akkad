from torch.utils.data import Dataset, DataLoader

class ChessDataset(Dataset):
    def __init__(self, games_uci: list[list[str]], tokenizer: ChessTokenizer, max_len=256):
        self.data = []
        for game in games_uci:
            tokens = tokenizer.encode(game) + [tokenizer.vocab["<EOS>"]]
            if len(tokens) > 2:
                self.data.append(tokens[:max_len])

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        tokens = self.data[idx]
        x = torch.tensor(tokens[:-1], dtype=torch.long)
        y = torch.tensor(tokens[1:], dtype=torch.long)
        return x, y

def collate_fn(batch):
    xs, ys = zip(*batch)
    xs_pad = nn.utils.rnn.pad_sequence(xs, batch_first=True, padding_value=0)
    ys_pad = nn.utils.rnn.pad_sequence(ys, batch_first=True, padding_value=-100) # -100 ignora pérdida en padding
    return xs_pad, ys_pad

def train_model(model, dataloader, epochs=5, lr=3e-4, device="cuda"):
    model.to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01)
    criterion = nn.CrossEntropyLoss(ignore_index=-100)

    model.train()
    for epoch in range(epochs):
        total_loss = 0
        for x, y in dataloader:
            x, y = x.to(device), y.to(device)
            optimizer.zero_grad()
            
            logits = model(x)
            loss = criterion(logits.view(-1, logits.size(-1)), y.view(-1))
            
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            optimizer.step()
            
            total_loss += loss.item()
        print(f"Época {epoch+1}/{epochs} | Pérdida: {total_loss/len(dataloader):.4f}")

