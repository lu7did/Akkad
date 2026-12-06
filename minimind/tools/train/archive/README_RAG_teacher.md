# MiniMind RAG v0.1.13 — Retriever and Teacher

Apply over v0.1.12 at the Akkad repository root. Requires Python and python-chess, plus a local Stockfish executable. No existing files are replaced. The HTTP providers, Sargon-Plus integration, provider scheduling and UCI play belong to v0.1.15; `etc/retriever.json` is the initial local-provider configuration contract, not yet consumed by the CLI.

## Retriever

From `miniMind/src`:

```powershell
python RAG_retriever.py --fen "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1" --engine "C:/path/stockfish.exe" --k 5 --depth 8 --timeout 1000
```

The output is a single JSON object on stdout. `StockfishRetriever` can also be imported and reused as a context manager, keeping one UCI process alive. `--strict` disables the emergency fallback. Without strict mode, failures return deterministic legal moves (captures and promotions preferred); their scores are null, never fabricated. A position with no legal moves returns an empty list. CLI arguments take precedence in this version.

`--timeout` specifies the engine analysis time limit in milliseconds, combined with the depth limit. UCI startup, shutdown and protocol overhead are additional; python-chess also has its own communication timeout. This is not a hard wall-clock deadline. A returned depth below the requested depth is possible and is recorded individually.

## Teacher

From `miniMind/tools/train`:

```powershell
python RAG_teach.py --in ../../assets/rag_pilot.jsonl --engine "C:/path/stockfish.exe" --depth 18 --timeout 20000 --k 5
```

Defaults: depth 18, timeout 20000 ms per engine analysis, MultiPV K=5 (bounded by legal moves). Every reported MultiPV candidate is scored. If the record already contains `retrieval` (object or list of source objects with `candidates`), each additional legal retrieved move is also evaluated using a restricted-root analysis; such scores have `rank: null` because separate searches do not establish global rank. Extra searches can increase total time per record. Illegal candidates and incomplete MultiPV results stop the Teacher without generating bogus targets. The Teacher never uses emergency fallback.

Example of the additional structure (illustrative scores):

```json
{"teacher":{"source":"stockfish","engine":"C:/path/stockfish.exe","perspective":"side_to_move","turn":"b","requested_depth":18,"timeout_ms":20000,"best_move":"e7e5","candidates":[{"move":"e7e5","rank":1,"cp":35,"mate":null,"depth":18,"nodes":12345,"pv":["e7e5"],"lowerbound":false,"upperbound":false,"analysis":"multipv"},{"move":"d7d5","rank":2,"cp":null,"mate":-4,"depth":18,"nodes":12345,"pv":["d7d5"],"lowerbound":false,"upperbound":false,"analysis":"multipv"}]}}
```

The perspective is always the side to move in the original root FEN, including for restricted-root analysis. Positive cp means advantage for that side; negative means disadvantage. Positive mate means that side can force mate; negative means the opponent can force mate. `cp` and `mate` are mutually exclusive. Scores are estimates from the search, not exact ground truth. Bounds and actual depth are retained. The original conversation, stratum and any retrieval fields are preserved. Teacher information is a target, NOT model input. The later trainer must produce independent inference-time candidate context and must handle teacher-best missing from the retrieved set (e.g. label best evaluated available candidate, not silently inject the global best).

### Persistence

- Existing compatible teacher objects are kept by default. `--override` recomputes all evaluations. `--resume` takes precedence over `--override` and accepts completed evaluations, including ones already in the input. An incompatible or incomplete teacher structure is regenerated.
- The original JSONL is unchanged until all records have been processed. Each completed row is flushed and fsynced to `miniMind/data/RAG_teach_<id>.resume.jsonl`. The final output is staged alongside the input and replaced atomically, without accumulating records.
- On failure, rerun with `--resume`; the journal checks the input SHA256 and discards a partial trailing record. The input must remain unchanged. A pending journal is not silently discarded. Do not run multiple Teacher processes on the same input concurrently.
- Four-field expanded FENs omit clocks/history; reconstructed clocks are 0 and 1. Standard six-field FENs in `fen` preserve their counters. Repetition history is unavailable.

## Tests

```powershell
python test_RAG_teacher.py
```

Tests use mock UCI scores/processes for perspective, ranking, fallback, missing engine diagnostics and interruption/resume/override. Real Stockfish integration requires testing on the target system. No model, existing checkpoints or training scripts are changed.
