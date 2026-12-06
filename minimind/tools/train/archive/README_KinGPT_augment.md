> **Nota v0.1.26:** Este documento describe la versión histórica. Para ejecutar el motor vigente, consultar `README_KinGPT_v26.md`. Los argumentos experimentales de `KinGPT_play.py` ya no están disponibles.

# KinGPT-RAG v0.1.23 — LLM hypothesis expansion + external verification

Incremental patch over the successful v0.1.22 run. Extract on the Akkad root (`miniMind/...`). No training, no changes to weights, tokenizer, Teacher, previous JSONL caches, original benchmark report, Python dependencies or `ufasta`. Requires existing v0.1.22 files and completed reference/compare reports and score journals. No download or deep Teacher reanalysis. Existing selector/fusion/verifier modes preserved; Nurse configuration unchanged.

## Run

From `miniMind/tools/train` in `ufasta`:

```powershell
.\run_KinGPT_augment.ps1
```

All parameters at top of the new script; original `run_KinGPT_RAG.ps1` stays unchanged. MON=1 checks dependencies, verifies prior reports/caches, analyzes full coverage, benchmarks exact/beam proposals on 32 seeded VALIDATE positions, runs seven live arms on 256 seeded AUDIT positions and all 24 BK. MON=2 runs the actual new augment UCI engine on BK and checks `searchmoves`. MON=3 done. To resume MON=1 rerun the script; completed live positions are journaled, with identity including weights/device/torch/batch, prior report hash, engine hash, settings, candidate method and FEN sample. Same identity resumes completed rows; interrupted last partial line is truncated in the new journal only. Method choice is remeasured on a rerun; if it changes, a different live journal is used. Resume MON=2 with `--mon 2`. No `--clean`. Warm model/engine tests run in separate processes for benchmark/UCI. Reports `data/KinGPT_augment.json` and `data/KinGPT_augment_live_*.jsonl`. Send the JSON report (not weights or journals) for analysis.

## Algorithm

1. The existing depth-8 MultiPV Retriever produces K=5 proposals. In parallel, frozen KinGPT produces M=5 legal moves ranked by exact joint log-probability of UCI + newline, or optional bounded prefix beam. Union preserves provider order and removes duplicate moves.
2. A **single** local Stockfish single-PV restricted root search (`searchmoves` via python-chess `root_moves`) considers the entire union. It uses the remaining per-move wall budget. We do not compare CP values from independent searches, sum MultiPV nodes, or turn LLM probabilities into CP. Provider CP/mate/nodes are authentic for the selected search. No assumption that the verifier finds the Teacher move.
3. Before verification, the initial provider recommendation is published as fallback. If provider fails, LLM times out, verification fails or no time remains, retain provider first (or the inherited explicit emergency legal fallback). A timeout fallback is not a verified decision. LLM cannot choose independently in augment. Legal `searchmoves` honored at both stages. Explicit UCI `go nodes` or `go mate` bypasses augment to preserve the original provider-limit behavior; explicit `go depth` caps verification depth. MultiPV reports one verified PV (not fabricated rankings).
4. Budget default 250 ms, reserve 15 ms for scheduling/response. Initial provider gets at most 40% of wall budget; LLM proposal cutoff at 65% (unless pure LLM arm, which gets the remainder after reserve). Remaining budget goes to verification, allowing at least some time for a second search when proposals finish promptly. A completed late search is not accepted. PyTorch operations cannot always be preempted mid-kernel; late work is bounded between batches and serialized with a lock. UCI timer may return initial/emergency fallback while worker finishes. Bench records actual wall and drain time. No claims of hard real-time scheduling on Windows.

## Generation

Default exact scoring uses existing upstream model and tokenizer. Compute P(UCI + newline | FEN prompt) by summing unmasked next-character log-probabilities; no renormalization at each legal prefix. Beam restricts expansions to a trie of legal moves, keeps width=16 prefixes per depth, includes promotion and newline, ranks completed moves on total logP. Approximate, may prune optimal moves. Benchmark uses exact prior cached probabilities for all 3024 coverage records. For live run choose beam only if on all 32 VALIDATE probes exact top-M sets and top-1 match, individual logP matches within tolerance .03 and median wall time at least 10% lower. Otherwise exact. No tuning on AUDIT. Reuse model without any new weights. FEN counters synthetic in historical data (logged), full actual FEN in UCI games.

## Seven live arms

All use same fixed *requested* wall budget and local Stockfish binary, one thread, 16 MB hash by default. Each native analysis starts fresh game (no cross-arm transposition-table reuse); process stays loaded. Arms rotate order per position, and CPU/XPU warm before measurement. Direct unrestricted search receives entire remaining budget; initial retrieval gets depth cap; secondary verification has time cap, not artificial depth cap. This matches **wall time**, not equal total compute (hybrid uses GPU in addition to CPU). UCI integration uses existing provider chain and persistent provider state, so exact time-limited equality to bench is not required. Actual deadline misses, fallback and wall time recorded.

| Arm | Generation | Selection |
|---|---|---|
| retriever | Stockfish depth8 MultiPV K | first |
| kingpt | LLM top-M from all legal | top1 |
| sf_verify | Stockfish depth8 MultiPV K | second Stockfish search restricted to K |
| llm_verify | LLM top-M | Stockfish restricted to M |
| augment | parallel Stockfish + LLM | Stockfish restricted to union |
| augment_sequential | same union, sequential proposals | same verification |
| direct | all legal | Stockfish single-PV unrestricted at same requested budget |

The important contrast is augment vs sf_verify (extra proposals, not just a second search), then augment vs direct (practical value at the same wall budget). Parallel vs sequential also reveals GPU/CPU shared-resource contention and how much time remains for verification. Coverage on all 3024 old positions is distinct from actual selected move quality on live sample. Expected default cached coverage: validate 1875 -> 1923, audit 949 -> 964, BK 17 -> 21. These were calculated from user-provided v22 score/compare files; live results unknown.

## Metrics and decision

Individual record contains proposal list, overlap, union, final move, provider source, verified source, CP/mate/depth/nodes from actual searches, remaining verification time, timings, fallback/error, teacher hit, and paired CP/mate comparisons. Summary includes legal moves, hits, coverage, selected novel LLM hypotheses, novel hits, rescued/lost relative to sf_verify and direct, stage and total wall median/p95, resource wall including late background drain, verification depth, completed verification/fallback counts. Missing/inexact Teacher labels remain null; strict same-depth MultiPV CP subset per pair plus subset common to all arms; no new deep evaluations. Sample 256 is screening, not Elo or independent validation; historical AUDIT repeatedly inspected. Approximate paired intervals assume independence and should not be overinterpreted.

Decision distinguishes incremental LLM strength, strength vs direct, and latency gain with noninferior quality. Conservative pilot criteria: >=95% verified, all legal, paired hit lower CI >= -2pp, strict paired CP upper CI <= +5 cp with >=30 pairs, no increase severe/bad mates; superiority requires hit lower CI >0 or CP upper CI <0. Latency gain requires >=10% lower median resource wall and comparable deadline misses; strength at comparable wall latency. `AUGMENT_PROMISING_PILOT` requires evidence of incremental LLM contribution and practical benefit vs direct; otherwise `NO_DEMONSTRATED_AUGMENT_ADVANTAGE` (not a claim of impossibility). All thresholds are design decisions, not published metrics. No automated deployment. Assess the individual measures even when gate not met.

## Live UCI and optional real games

From `miniMind/src`:

```powershell
python KinGPT_play.py --mode augment --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --device xpu --depth 8 --k 5 --llm-k 5 --timeout 250 --proposal-method exact
```

Use `--proposal-method beam` only if appropriate from benchmark, `--sequential` for no overlap. `--configure ../etc/retriever.json` uses existing provider chain; `--verify-engine` explicitly selects local Stockfish if separate from `--engine`. Remote services alone cannot perform final joint root verification. `--timeout` is live max wall budget, with standard UCI clock limits respected. Detailed JSON stderr with phase times, roots, final search reason; `info string augment verified roots=N` or explicit fallback reason when available. No new network calls for weights.

Optional match using updated existing script (not automatic, no training):

```powershell
python KinGPT_match.py --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --policy augment --pairs 2 --movetime 250 --max-plies 160
```

Four games, two paired openings, both colors, actual time measured, same requested per-move budget, uses selected generation method from augment report. `data/KinGPT_augment_match.json`; ply-limited games censored, not draws. Small screening only; do not estimate Elo. Match direct SF receives full requested time, hybrid has internal reserve and startup/search overhead; actual wall recorded.

## Local verification and limits

24 unit tests (12 existing, 12 new) passed, including PyTorch real synthetic causal network for beam-vs-exact scores and promotions, mock verifier/control arms, concurrent overlap, timeout and searchmoves, coverage, summary, partial-journal resume. Actual uploaded v22 reports and three score caches checked: complete 3024 FEN/score maps, cache input identity hashes and expected coverage exactly reproduced. Python syntax checked. Authoring environment lacks python-chess, Stockfish, XPU and PowerShell, and the upstream real checkpoint is not mounted; live searches, real beam timing and end-to-end UCI on the user's Windows installation remain untested locally. Original KinGPT real positive control was previously completed by the user; this patch validates its report and checks exact cached score agreement on the new live generation probes. No invented live results.
