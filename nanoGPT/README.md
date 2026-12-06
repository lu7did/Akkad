# nanoGPT+RAG — v0.1.30

Independent Akkad project. v0.1.30 retains the neural-guided single restricted Stockfish search from v0.1.29 and adds position-dependent K and an optional independent shallow-reference audit. No training, no imports from miniMind, unchanged Chimera weights and setup.

## Install and play (Windows, active ufasta)

From `akkad/nanoGPT/tools/train`:

```powershell
.\run_setup.ps1
.\run_play.ps1
```

The setup checks the installed Python/PyTorch/python-chess and requested XPU; it does **not** install or upgrade packages. It retrieves the original [nanoGPT](https://github.com/karpathy/nanoGPT/tree/3adf61e154c3fe3fca428ad6bc3818b27a3b8291) repository snapshot (not nanochat) into `tools/train/upstream`. The original author now marks nanoGPT deprecated; this intentionally pinned version is used for checkpoint compatibility. Its `model.py` Git blob is `c698f8b60129d793494de058b0dd4e318c0dcb5e`. The KinGPT model source from `ethanjtang/KinGPT/GAMBIT-puzzle-evals/model.py` has blob `86003f8f2bb34a7e6386b9353da1c9096405f35f`; both sources were compared ignoring comment-only lines and whitespace and matched. No model source editing is required. The rest of the upstream repository is included by setup for future access; no trainer is invoked.

Downloads the two exact files from [KinGPT](https://huggingface.co/ethanjtang/KinGPT):

- `assets/chimera/kingpt_chimera_1m-iters.pt` — 303296172 bytes, SHA256 `156cfbe75523adc21eae0e763866115db21e96228362fd47345ba5de6f9dc25c`
- `assets/chimera/meta.pkl` — 633 bytes, SHA256 `2e463955911e0fe6bf254b02a9f6fafdf53e4bae3dd191d0dc5df1fd76088f8b`, Git blob `517c66fe73fc1bcb893b5e09720ee72ee32e652a`

The hashes match the already tested KinGPT run. Downloads are checked before publishing; verified existing files are reused; corrupt files must be moved aside explicitly. The setup verifies strict checkpoint loading, all 25,269,760 parameters, the original 58-character vocabulary, and compares the log-probabilities of 24 moves across 5 positions from the actual `KinGPT_reference.json` historical report. Acceptance: absolute log-probability error <= 0.001 and identical rankings on these positions. Output: `data/setup_validation.json`. This is a numerical compatibility smoke test, not a strength benchmark. The downloaded upstream source and checkpoint are not shipped in this patch. A separate physical copy of the checkpoint is installed in nanoGPT.

## UCI (v0.1.30)

```powershell
python -u player.py --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --device xpu --depth 8 --k 5 --timeout 250 --batch 8 --reserve-ms 15 --verify-threads 1 --verify-hash 16
```

`--k` is the only candidate-count argument (default 5). Accepts any positive integer, `*`, or `0%` to `100%` (decimal percentages allowed). Every position uses `n = number of legal moves allowed by UCI searchmoves`; `K_eff = min(K,n)` for integer K, `n` for `*`, or `min(n,max(1,round_half_up(n*p/100)))` for percentages. If n=0 there is no search, and bestmove is 0000. If n=1 K_eff=1. K greater than n is not an error. The model always scores all n moves; K changes only which roots are sent to the verifier. UCI `RAG K` is now a string option, for example `setoption name RAG K value 25%`. Telemetry includes requested K, effective K, legal domain count and actual number of proposed roots. The engine runs one persistent Stockfish, not a separate Retriever: `go depth 8 movetime <remaining> searchmoves <neural roots>`. The depth is a maximum, not a guarantee when time expires. Explicit smaller UCI depth and node/mate limits are respected on the same restricted search. MultiPV defaults to 1.

The existing 65% neural time cap, overall `--timeout` cap and 15ms reserve remain. If inference fails, an explicitly labelled legal fallback is emitted, without invented CP. If verification fails, the neural top move is used without CP. There is no unrestricted Stockfish fallback. `info string guided` identifies the chosen source and K; stderr logs include neural roots, neural and Stockfish times and verification status. `guided_verified` means verified by restricted Stockfish, `neural_fallback` and `legal_fallback` mean not verified. Do not count fallbacks as successful depth-8 searches in comparisons. Compare actual depth, nodes, total wall time and strength against unrestricted Stockfish with equivalent Threads/Hash, time budget and positions.

Removed flags: `--llm-k`, `--retrieve-fraction`, `--verify-engine`, `--configure`. `--verify-threads` and `--verify-hash` retain their meanings for the single Stockfish. `run_play.ps1` and Nurse's `chimera` entry expose `--k` explicitly. The existing setup need not run again. The v0.1.30 patch does not replace brains.json: edit the existing chimera args locally to avoid overwriting other changes. Optional old `RAG_providers.py`, `RAG_sargon.py`, `etc/retriever.json`, and `etc/retriever.example.json` are no longer used by player; they may be archived. `RAG_retriever.py` and `RAG_common.py` are retained for shared engine path, score and legal fallback helpers. Nothing in miniMind is modified.

`archive/test_player.py` is the consolidated offline suite, `archive/test_setup.py` remains unchanged. No pretrained checkpoint or real XPU/Stockfish run is included in the offline tests. No change to model or tokenizer.


## Optional audit (v0.1.30)

```powershell
# From tools/train, with current ufasta environment
.\run_play.ps1 -K '25%' -Audit -AuditDepth 4 -AuditTimeout 1000
.\run_play.ps1 -K '*'
# Or call player directly from src
python -u player.py --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --device xpu --depth 8 --k '10' --timeout 250 --audit --audit-depth 4 --audit-timeout 1000
```

Nurse's `chimera.args` may include `"--k", "25%", "--audit", "--audit-depth", "4", "--audit-timeout", "1000"` (replace the existing `--k` value; do not duplicate it). All other current play arguments remain valid. `--audit` is a flag without a value. Without it there is still exactly one Stockfish process and no audit file writes. With it, a second process (1 thread, same configured hash) runs full-domain MultiPV with default max depth 4 and independent cap 1000ms. Its launch is scheduled concurrently with neural inference. Its output **never** feeds candidate selection, the final verifier or UCI response. The final restricted search still uses the original budget/depth/roots. Reference search and JSON writes are performed off the game thread. CPU contention can still influence actual timing, so disable audit for final speed/strength comparisons.

A reference still busy when another position arrives is explicitly recorded as `busy` (no queued stale reference). Reference errors, partial MultiPV coverage, insufficient/mixed reference depth, missing full neural ranking, terminal positions and comparison errors are counted separately; they do not enter overlap statistics. Normal shutdown drains the reference and report writer. Abrupt process kill may lose pending observations. Complete JSON snapshots are written atomically under a cross-process lock and accumulate sessions rather than overwrite previous observations. If the file is unrecognized or writes fail, stderr reports an error and the existing file is not overwritten. Archive the report if a new independent experiment is desired. The report can grow with every position; for very long runs archive periodically between sessions.

Output: `nanoGPT/data/nanoGPT_audit.json` (created on the first completed observation). A companion `.json.lock` is used for interprocess synchronization. Both are ignored by git.

- `sessions`: per execution, configuration, detailed FEN/allowed moves, requested/effective K, context length and limit, complete SF reference rows, neural logp, actual emitted move/source, game timings, errors and comparison when available.
- `summaries`: pooled sessions grouped by engine binary SHA-256/path, reference depth/time/hash/threads and model signature. `by_k` calculates every K from 1 to N, using positions with at least K allowed roots; `by_requested_k` uses the position-specific effective K. Each includes sample count, mean Top-K overlap, reference rank-1 coverage, mean effective K, and distribution of shallow-reference CP loss of the best included move.
- Per-position `comparison.curve`: intersection cardinality and percentage at each K, rank-1 inclusion, best SF rank present and CP gap. Top-K overlap = 100*intersection/K; rank-1 coverage is a separate statistic. `comparison.moves` pairs neural rank/logp, conditional-on-legal-set probability, SF rank/CP/mate/depth/bounds and signed rank difference. `spearman_ordinal` is ordinal rank correlation with deterministic tie ordering, not an averaged-tie coefficient.
- `cp_gap_neural_top1`, `cp_gap_selected_top_k`, `cp_gap_all_moves`, `cp_gap_by_neural_rank`, `cp_gap_emitted_move` provide sample counts, mean, median, nearest-rank p90, min/max, histogram and empirical CDF at 0,10,25,50,100,200,500 CP. Differences are measured solely in the shallow SF evaluation space: reference rank-1 CP minus candidate CP. No neural CP is invented; mate and bound scores are excluded from CP differences and retained in raw rows. Negative differences are preserved if SF's reported ranking and scores disagree. A shallow MultiPV ranking is a comparison reference, not ground truth or an Elo measurement. K=* produces trivially 100% coverage/overlap when both rankings complete, not evidence of good neural ordering.
- `context_tokens_max` records the longest character-token input, including the complete FEN; Chimera's 128-token context is unchanged. If a FEN exceeds that limit or the 65% neural deadline, failure is explicit rather than silently truncating context or substituting unrestricted Stockfish.

Only `src/player.py`, `src/augment.py`, `src/audit.py`, `tools/train/run_play.ps1`, `archive/test_player.py`, `.gitignore` and `README.md` are changed in this incremental patch. Existing setup, weights, original model, tokenizer, worker, MiniMind, Nurse and configuration are untouched. Offline regression: 42 consolidated player tests + 6 unchanged setup tests (synthetic PyTorch CPU and simulated UCI API, no installed python-chess/Stockfish/XPU in test environment). No new benchmark or training required.
