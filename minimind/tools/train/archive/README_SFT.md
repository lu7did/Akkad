# MiniMind positional SFT v0.1.10

This patch is relative to the Akkad root. Apply after v0.1.6 (`prepare.py`) and prior MiniMind patches (`model_minimind.py`, `common.py`). The original model architecture and prepare.py are unchanged. Apply v0.1.9 after v0.1.8. The engine, unchanged model source and uci-test.py reside in src/. After applying, verify the new files and remove obsolete root copies of minimind.py, model_minimind.py and uci-test.py, and tools/uci-test.py, manually; ZIP extraction cannot delete them. Existing compatible SFT checkpoints remain usable. The v0.1.9 change was a layout correction. v0.1.10 adds random subset selection to the SFT trainer and audit, preserving the user-edited launcher configuration. The legacy train.py remains on disk but is no longer used by this pipeline; its checkpoints and JSONL are incompatible.

## Data and tokenizer

`prepare.py` writes `{ "conversations": [{"role":"user","content":"<64 squares> w KQkq -"},{"role":"assistant","content":"e2e4"}] }`. The four-field expanded FEN includes actual en-passant target. No changes to that JSONL schema. The frozen HF WordLevel tokenizer has 100 tokens: 4 original special tokens (UNK=0 BOS=1 EOS=2 PAD=3), 31 distinct characters, 64 squares, and `<move>` ID 99. Regex prioritizes squares over single characters; Fuse decoder concatenates tokens without extra spaces. Template is `<s>FEN<move>UCI</s>`. Labels ignore the complete prefix and right padding (-100); MiniMind shifts labels internally. Each normal UCI target is two squares + EOS; promotion adds one token. No truncation, no pretraining, no value head.

## Pipeline

Run from `miniMind/tools/train` in your intended Python environment:

```powershell
.\run_train.ps1 --mon 1 --clean # prepare, tokenize, train, audit, BK
.\run_train.ps1 --mon 2 --clean # use prepared positional JSONL, create/verify tokenizer, train
.\run_train.ps1 --mon 3         # continue from SFT best.pt
.\run_train.ps1 --mon 4         # audit + BK
.\run_train.ps1 --mon 5         # BK only
```

If the dataset is already prepared, set `$PgnJson` / `$TrainInput` in `run_train.ps1` to its path, start at MON 2. MON 1 appends (it does not deduplicate); `--clean` resets the model only. The personalized launcher uses `assets/lichess.jsonl` (SFT schema only), `assets/chess_tokenizer`, `assets/checkpoints_sft`, `data/audit_sft.pgn`, `data/bratko_kopec_sft.json` to protect legacy files. The Lichess input and Stockfish absolute path are carried forward from the personalized v0.1.5 launcher. PGN and tokenizer dependencies are installed if missing into the configured Python; PyTorch is checked, never automatically replaced. Binpack conversion is outside this SFT pipeline. The former Rust/binpack files are not deleted.

Standalone:

```powershell
python crear_tokenizador_ajedrez.py --out ../../assets/chess_tokenizer
python test_sft.py
python train_sft.py --in ../../assets/lichess.jsonl --out ../../assets/checkpoints_sft --clean --epoch 10
python train_sft.py --in ../../assets/lichess.jsonl --out ../../assets/checkpoints_sft --epoch 5
```

A fresh SFT architecture requires explicit `--clean`. Default continuation starts a new schedule from `best.pt` and resets AdamW; `--weights` chooses a different compatible SFT checkpoint. `--resume` restores the optimizer, RNG, exact split and schedule from the latest `epoch_NNNN.pt` within `--out`; the dataset, device and training parameters must match. Prior active checkpoints are archived even on `--clean`, which initializes fresh weights but does not destroy history. `best.pt` is a metadata-bearing weight checkpoint (not a bare state dict), and may retain epoch 0 if none improves validation loss. Old weights are deliberately rejected. Signature includes exact model configuration and tokenizer fingerprint.

Model: dense MiniMind 768 x 12, GQA 8 heads / 4 KV, vocab 100, context 128, 88,571,904 trainable parameters with tied embeddings. FP32 default, dynamic right padding, AdamW betas .9/.95, weight decay .1, global clipping 1.0. `--lr` 3e-4, `--lrmin` 1e-5, cosine per optimizer update, `--epoch` 1..10, batch 32, gradient accumulation 4. No warmup. Device selection CPU/CUDA/XPU/MPS. Before splitting, `--subset 100000` (PowerShell `$Subset`) uniformly samples up to 100,000 JSONL records without replacement from the entire file using reservoir sampling. Smaller datasets are used in full. The entire JSONL is structurally validated and hashed; memory for selected offsets is O(subset). The sampled offsets are shuffled before partitioning, and TRAIN is reshuffled each epoch; VERIF and VALID have fixed randomized order. `--subset-seed` (PowerShell `$SubsetSeed`, default `$Seed`) can change the sampled records without changing the validation partition. Validation assignment uses a salted hash of the expanded FEN; percentages are approximate by record count and duplicates stay together, including across subsets if `--seed` and `--validation` are unchanged. Duplicate records in the source are not deduplicated. The subset is fixed for all epochs of a run. MON 4 uses the same subset parameters as MON 3; keep those parameters and the source unchanged to reproduce the exact validation subset. New epoch checkpoints record the sampling parameters; old full-dataset epoch checkpoints can initialize new runs via `--weights` but cannot resume the new sampling schedule. Run `python test_subset.py` for dependency-free indexing regression tests. No guarantee of independence of related game positions. No automatic early stopping; choose fewer epochs explicitly.

TRAIN/VERIF/VALID report token-weighted CE, token accuracy and teacher-forced exact sequence accuracy. VALID also reports PPL. Fixed validation sample (`--eval-sample 128`, 0 disables) reports real unconstrained greedy exact UCI, legality, and Top1/3/5 based on legal complete-move scores. These are agreement with the recorded move, not Elo. The sample uses a fixed seed, and may contain duplicate positions. `audit.py` optionally reports full-strength Stockfish mean nonnegative centipawn loss at fixed depth (`--cp-depth 12`), excluding mates explicitly, and plays alternating colors against strength-limited Stockfish.

## UCI

From `miniMind`:

```powershell
python src/minimind.py --weights assets/checkpoints_sft/best.pt --tokenizer assets/chess_tokenizer --device auto
python src/uci-test.py --weights assets/checkpoints_sft/best.pt --tokenizer assets/chess_tokenizer --movetime 5000 --temperature 0
```

All legal candidates are scored by the sum of raw conditional log probabilities of origin, destination, optional promotion, and EOS. Trie levels share batched KV-cache. Probabilities are normalized over allowed candidates only after full scoring; no local renormalization. Temperature is applied to complete candidates. FEN positions need no game history. UCI `nodes` counts evaluated policy prefixes, not searched chess tree positions. `score cp` remains material-only, as before, independent of neural move ranking. Depth 1 means policy selection, not a tree search. UCI budgets are recognized but are not a hard timeout or iterative search; a single in-flight inference cannot be preempted. BK default scores first choice only; MultiPV >1 provides the previous supplemental reciprocal-rank score, not the standard first-choice score.

## Verification

`test_sft.py` uses actual Hugging Face, python-chess and a tiny test-only MiniMind CPU model; it verifies persistence, all coordinate combinations, masks, cache probabilities and a gradient update. The production model is not altered. In the generation environment, PyTorch CPU numerical checks of the original tensor implementation (with stubs for missing Hugging Face and chess dependencies) passed: 88,571,904 parameters, vocabulary/mask contract, exact trie vs full-sequence scores, two epochs, bitwise CPU resume, and preservation of prior checkpoints. These are not full HF integration results. PyPI dependencies could not be installed, and PowerShell, full production training, XPU, Stockfish and real UCI sessions were not tested there.
