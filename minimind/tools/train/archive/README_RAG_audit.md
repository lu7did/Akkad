# MiniMind-RAG v0.1.16

Requires v0.1.12–v0.1.15, Python environment with python-chess, torch, tokenizer dependencies, a compatible trained checkpoint and configured provider(s). Run from `miniMind/tools/train`:

```powershell
python RAG_audit.py --Audit ../../assets/rag_audit.jsonl --weights ../../assets/checkpoints/rag/best.pt --engine stockfish --configure ../../etc/retriever.json --depth 8 --timeout 5000 --device auto
python RAG_Bratko-Kopec.py --weights ../../assets/checkpoints/rag/best.pt --engine stockfish --configure ../../etc/retriever.json --depth 8 --timeout 5000 --device auto
python test_RAG_audit.py
```

`--engine` accepts a Stockfish executable path. Both programs launch `RAG_play.py` as an independent UCI process using the current Python interpreter by default. `--python`, `--play`, `--tokenizer`, `--k`, `--movetime` and `--uci-timeout` can override defaults. `--timeout` and `--movetime` are milliseconds; `--uci-timeout` is additional protocol tolerance in seconds. Reports default to timestamped JSON files in `miniMind/data`; `--out` accepts a filename or an absolute path inside that directory.

Audit uses stored `teacher.best_move`, not the original game move. Only exact scores from the root side to move are compared. Missing scores and bounds are excluded, not treated as zero. Optional `--reference-engine stockfish --reference-depth 18 --reference-timeout 20000` reanalyses both the reference and chosen move together when the stored scores are missing or bounded. This does not change the original dataset or the exact-match reference. Reanalysis and dataset measurements are distinguished in the report. CP loss is max(0, best CP - played CP); signed differences and negative deltas are retained. Mate transitions are separate. Exact hit rate among comparable legal responses and overall hit rate have different denominators. Provider NPS is not neural NPS; missing node values are excluded. Wall-clock latencies include UCI overhead but not model startup or optional reference reanalysis. Stratified stats use existing stratum metadata.

BK reuses the 24 EPDs and 12 lever/12 tactical categories from the supplied bratko_kopec.py. It scores actual bestmove (top-1, not reciprocal rank). All accepted alternatives count. It does not query the Teacher. Default 1000 ms; specify equal movetime for cross-engine comparisons. Errors produce nonzero exit status, as do illegal responses. Incorrect legal moves alone do not.

Nurse: the new brain is `minimind-rag`, type `uci`, evaluator `null`, with no invented ELO. `engines.json` registers a legacy/independent UCI player, not an in-process Nurse player. A small backwards-compatible `script` field in Nurse UCI configuration resolves the Python script path before starting the interpreter. The launcher derives absolute MiniMind paths from its own location. It passes default `--weights`, `--tokenizer`, `--configure`; override these via the brain `args` list. The default Python executable is resolved through PATH (`python.exe` on Windows, `python3` elsewhere); change `player` to the environment interpreter if required. `retriever.json` must point to an installed engine. All preexisting brain and registry entries are preserved from the Dec 1 baseline; merge if locally edited after that baseline.

Tests in this environment: score comparison, reporting, argv, aggregates and EPD counts, real Nurse config/registry resolution; no python-chess or trained RAG weights available, so no full game, real Stockfish audit or BK score claimed.
