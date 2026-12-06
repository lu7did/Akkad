> **Nota v0.1.26:** Este documento describe la versión histórica. Para ejecutar el motor vigente, consultar `README_KinGPT_v26.md`. Los argumentos experimentales de `KinGPT_play.py` ya no están disponibles.

# KinGPT-RAG v0.1.22 — frozen generative language model + external retrieval

Incremental, additive patch for MiniMind-RAG v0.1.21. Extract into the Akkad project root (entries `miniMind/...`, consistent with the v0.1.12–21 patches). No changes to any existing files, checkpoints, configuration, datasets or Python packages. Uses the existing RAG_common, RAG_retriever, RAG_providers, RAG_play, RAG_diagnose and RAG_audit modules. No Teacher calls, no training, no new training corpus. `ufasta` stays intact. Python packages required at runtime are torch and python-chess; existing RAG imports are reused.

## Run

From `miniMind/tools/train` in ufasta:

```powershell
.\run_KinGPT_RAG.ps1
```

All user-editable parameters are at the top of the script. The Stockfish path follows the user's previous residual script. MON=1 checks the current Python, torch and XPU; MON=2 downloads and verifies the upstream assets; MON=3 runs the official sample with the author's prompt and original sampling, numerical contracts, then the conservative positive control; MON=4 compares strategies on the cached 2,000 VALIDATE and 1,000 AUDIT positions and Bratko-Kopec, plus 32 timed VALIDATE positions; MON=5 tests the chosen policy and fusion 0.5 over UCI. Resume e.g. `--mon 4`; no --clean needed or accepted. The score journals allow MON=4 to reuse completed inferences. No silent fallback to CPU when XPU is explicitly requested. Use `$Device = 'cpu'` if intentionally testing CPU. If a dependency is absent the pipeline stops without installing it.

Reports: `data/KinGPT_reference.json`, `data/KinGPT_compare.json` (including UCI), score journals `data/KinGPT_scores_*.jsonl`. For a completed run send the two JSON reports, not the journals or checkpoints. Reference-limit=0 runs the full official sample; a smaller number is only a smoke check. The positive-control threshold (90% legal and 50% exact UCI matches) is a conservative engineering decision, not a claim of reproducing the paper's scores. Original evaluation uses stochastic 10-character generation, temperature=1, top_k=200, and accepts some alternative mates via deep Stockfish verification. We report exact match and legality without redoing that judge; results are not numerically identical to the article's metric. The original generation on XPU FP32 may differ from the CUDA autocast sampling. The additional constrained score is deterministic except for numerical ties.

## Provenance

Original upstream `GAMBIT-puzzle-evals/model.py` from https://github.com/ethanjtang/KinGPT (Git blob `86003f8f2bb34a7e6386b9353da1c9096405f35f`); official evaluator `eval_kingpt.py` blob `5a0913cb7fd2198d00510695e4e4339958ee188e`. The model code and MIT license are downloaded as pinned Git blobs; official puzzle samples are downloaded using their pinned blob SHA. The checkpoint `kingpt_chimera_1m-iters.pt` (~303 MB) and `meta.pkl` are obtained from https://huggingface.co/ethanjtang/KinGPT at the resolved revision, verified against published file checksums and recorded in `assets/kingpt/manifest.json`. The original GitHub vocabulary blob is checked additionally (`517c66fe73fc1bcb893b5e09720ee72ee32e652a`). No arbitrary pickle globals: vocabulary uses a restrictive unpickler and the checkpoint uses torch.load(weights_only=True). No unsafe deserialization fallback. If metadata/asset checks fail, stop rather than guessing or overwriting. A downloaded partial file is restarted on rerun. Once the manifest and files exist, setup verifies them offline. Model configuration is taken from the checkpoint, strict state dict loading, eval(), gradients disabled. No model implementation substituted. Source code/weight binary itself not included in patch. Paper: https://arxiv.org/abs/2605.17565.

## Algorithm and decision policy

The exact upstream prompt is `<|position-start|>\nFEN: {six-field FEN}\nBest move (UCI): `. Use original character-level vocabulary. Score each entire UCI move including newline, using sum of log-softmax at the correct next-token positions. Group by continuation length (promotions differ), no padding. We compare the batch scores with sequential next-token reference, and candidate permutations and CPU/XPU on five probes. The output is a preference over permitted continuations, not a CP score. Live input preserves all six FEN fields; existing four-field datasets reconstruct 0 1 and mark `synthetic_counters=true`. This caveat is shared across policies. No context injection that the model was never trained to understand.

- `retriever`: first provider recommendation, no model loaded.
- `kingpt`: score all legal moves; explicit experimental mode, never automatic fallback for RAG.
- `selector`: score K provider candidates and choose maximum log probability.
- `fusion`: use logit `alpha*logP_LLM + (1-alpha)*(cp-best_cp)/temperature`; alpha=0 returns provider first exactly, alpha=1 selector. Temperature=100 cp fixed before validation. Intermediate alpha only: positive mates take precedence, prefer shortest favorable mate; avoid losing mate if finite CP exists, prefer longest losing mate when all lose. Missing/bounded provider scores bypass CP policies to provider first; no fabricated CP.
- `verifier`: choose highest LLM log probability within CP margin of best, with same mate guard. The external verifier is the shallow Retriever, not infallible.

Offline seven hybrids: selector, fusion alpha .25/.50/.75, verifier margin 25/50/100. Reference controls: Retriever and KinGPT restricted to all legal moves. Score all legal continuations once per position; the candidate scores are a subset. No additional search for the cached positions. Cache identity includes model/weights/vocab/device/Torch/batch and FEN/candidates. A separate timed test actually reruns inference on K vs all legal moves, including the cost of fresh depth-8 MultiPV retrieval. The equal-time baseline is direct single-PV Stockfish with a search-time budget based on measured hybrid wall latency (approximately matched; overhead differs). Does not claim Elo.

The winning hybrid is selected solely on VALIDATE by fixed same-depth MultiPV CPL improvement, no increase in fixed severe losses or observed bad mates, and hit-rate deterioration no more than 2 percentage points. Otherwise keep Retriever. Then evaluate without retuning on AUDIT. `HYBRID_PROMISING` requires negative upper 95% approximate paired CPL CI and hit lower CI >= -2pp plus the severe/mate guards; otherwise `NO_DEMONSTRATED_STRENGTH_GAIN`. CP coverage is explicitly reported (unavailable labels are not filled); the fixed CP subset is common for hybrid candidates, not necessarily for KinGPT all-legal which can choose unlabelled actions. AUDIT has been previously inspected, so this is screening not independent confirmation. Confidence intervals are approximate, not corrected for correlation across related positions. BK and original samples are complementary, not strength ratings. Timing reports are warm-model measurements, and separately record K and all-legal neural times and retrieval total.

## Live engine

From `miniMind/src`:

```powershell
python KinGPT_play.py --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --mode fusion --alpha 0.5 --depth 8 --k 5 --device xpu --timeout 5000
```

`--configure ../etc/retriever.json` optional (same existing provider chain). `--assets` defaults to `assets/kingpt`; `--weights` must match manifest. `--mode verifier --margin 50` or `--mode selector` also supported. `--mode kingpt` needs no engine. `--mode retriever` does not load the checkpoint. UCI stdout only, detailed JSON per-candidate telemetry on stderr, inherited go/stop/ponder/searchmoves/MultiPV and deadline fallback; provider CP/mate/nodes only, no invented neural CP. On provider error the existing emergency legal fallback is explicitly logged, not autonomous model generation. On inference deadline, already retrieved first candidate is available; if retrieval itself has not completed, inherited emergency legal fallback. Deadline fallback is not a successful hybrid decision. The benchmark tests UCI legality and reports same-move agreement with offline BK; fresh Stockfish may vary, so discrepancies are reported rather than suppressed. No Nurse registry modification until a policy is validated; standalone UCI is directly usable.

## Optional actual games, bounded

After the comparison, optionally run from `tools/train`:

```powershell
python KinGPT_match.py --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --pairs 4 --movetime 250 --max-plies 160
```

Four paired openings, both colors, at equal *requested* per-move time against direct Stockfish. Hybrid depth remains 8; direct Stockfish may search deeper. Uses selected VALIDATE policy; if baseline selected, explicitly choose a hybrid to run (`--policy fusion_0.50`). 8 games maximum by default, no training; report `data/KinGPT_match.json`. A game stopped by ply cap is censored, not counted as a draw. This small match is a screening test, not a credible Elo estimate. Real wall times recorded; native engine scheduling and UCI overhead mean time budgets are approximate.

## What this experiment establishes

A frozen chess language model augmented by an external tool, with constrained generation / late fusion / verification. This is not contextual-document RAG: no retrieved CP or PV text is passed into the model. We can isolate the effect of candidate restriction and external preferences; contextual fine-tuning is deliberately postponed. A lack of gain does not establish that LLMs cannot play chess; the checkpoint was trained mainly on puzzles. Compare quality and time separately, including against direct Stockfish given the total hybrid time. No automatic production deployment or new training.

## Local validation limits

`python -m unittest test_KinGPT_RAG.py` from this directory runs 12 checks including a real PyTorch synthetic causal model to verify sequence-score alignment, batch equivalence and promotion lengths; policy endpoints, mate handling, missing scores, summary, selection and journal resume. The upstream vocab bytes were verified against the original Git blob and loaded successfully. The actual 303 MB checkpoint, official puzzle suite, live Stockfish and Windows/XPU/PowerShell were not executable in the authoring container (network download unavailable there, no python-chess or pwsh). MON=1–3 explicitly address these blockers before the full comparison. No claim that pretrained inference or any hybrid has already been validated.
