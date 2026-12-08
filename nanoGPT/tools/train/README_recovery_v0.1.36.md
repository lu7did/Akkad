# Kraken trainer v0.1.36 — recovery checkpoints

Base: `lu7did/Akkad`, `main` commit `51c516284e44a179c8d8c42a1401b5df4ba437ce`.
Original `nanoGPT/tools/train/train.py` Git blob: `b87daf40c930192df774277f0188fc20128d3209`.
Only the trainer is replaced; this document and the regression tests are added. The launcher remains v0.1.35. The corpus, original architecture, objective, optimizer groups, cosine LR, train precision, plan schema (v0.1.32) and final checkpoint format are unchanged.

## Installation and continuation (PowerShell)

1. Stop any Kraken training processes before installing. From the `nanoGPT` directory, back up the validated checkpoints and state:

```powershell
$backup = "kraken-rescue-$(Get-Date -Format yyyyMMdd-HHmmss)"
New-Item -ItemType Directory -Path $backup -ErrorAction Stop | Out-Null
Copy-Item .\assets\kraken\checkpoints "$backup\checkpoints" -Recurse -ErrorAction Stop
Copy-Item .\data\kraken_training.json $backup -ErrorAction Stop
Get-FileHash .\assets\kraken\checkpoints\epoch-001.pt
Get-FileHash "$backup\checkpoints\epoch-001.pt"
```

2. Extract the incremental ZIP into the **parent of akkad**, preserving the `akkad/` root. Replace only the files in the archive. Do not remove, regenerate or move `assets/kraken/checkpoints` or `data/kraken_training.json`.
3. From `nanoGPT/tools/train`, run `python -m unittest -v test_recovery` (optional CPU regression test, active training environment).
4. Run `run_train.ps1 --mon 9` with **exactly the same other arguments** as the interrupted execution. The manifest requires identical configuration. The training log should report `Kraken trainer v0.1.36` and `[RESUME] epoch-001.pt validated_epoch=1; next_epoch=2` for the current incident. A configuration or SHA mismatch stops without overwriting the validated epoch. Do not change `--dtype` or any training parameter to bypass that guard.

## Recovery behavior

- Two rotating recovery slots `recovery-a.pt`, `recovery-b.pt`, each with a JSON manifest (SHA256, epoch, parent checkpoint SHA, configuration and cursor). Each slot is written via a temporary file and atomic replacement, with a flush/fsync on the checkpoint. No `epoch-NNN.pt` or `best.pt` is overwritten by periodic recovery.
- Approximately every 900 seconds, at the next fully completed optimizer step, save weights, AdamW, RNG, exact next step, accumulated loss/token count and current LR. The original seeded permutation is reconstructed on resume; the cosine schedule uses the original absolute step. A final recovery checkpoint is saved before any evaluation. The latest verified epoch remains the anchor.
- On Ctrl+C during training, defer the interrupt until the end of the current optimizer step and attempt a recovery save. Hard kills, device failure and storage failure cannot guarantee a fresh save. A failed write should leave the other valid slot intact. No partial gradients are persisted.
- At the end of verify, save another recovery checkpoint marking the phase `validate` and storing the verified loss. If verify/validate fails, resume the incomplete phase rather than training that epoch again. Evaluation itself restarts from the beginning of that phase; it is not checkpointed batch-by-batch.
- Nonfinite tensors in model or optimizer prevent publishing a new recovery checkpoint. Prior validated/recovery weights remain intact.
- Nonfinite BF16 evaluation loss is logged with exact block/token offset, tokens, device and loss to `data/kraken_numeric_errors.jsonl`. Retry the same batch with autocast disabled (FP32 model). If it is finite, count it once using the FP32 value; otherwise stop, preserving recovery. The evaluation aggregate may thus contain exceptional FP32 batches; diagnostics document this. No batch is skipped. CPU diagnosis is manual; training precision is unchanged.
- A corrupt newest recovery slot may fall back to the previous intact matching slot. If no matching recovery is usable and metadata indicates an unresolved recovery, stop for inspection rather than silently overwrite it. Older committed epochs remain on disk. Do not manually delete recovery files unless deliberately archiving them.
- `best.pt` is updated only after successful independent validation under the original selection rule. The final validated checkpoint/manifest retain the prior schema.
- Allow roughly 1 GB additional free disk space for two ~303 MB recovery checkpoints and a temporary write (in addition to space for final epoch checkpoints and separate backups). The 15-minute interval is a target, not a strict bound if an optimizer step or checkpoint write is delayed.

## Tests

Six CPU regression tests executed with PyTorch 2.10.0+cpu, real toy tensors, optimizer/RNG, checkpoint files, SHA256 and serialization; minimal stand-ins for repository environment/backend helpers and original assets. Tests cover exact resumed CPU training, corruption fallback, preservation on nonfinite model state, BF16 evaluation retry, fatal FP32 failure and old checkpoint compatibility with interruption during verify. Full Windows/XPU training and the actual Kraken checkpoint were not available here and are not certified. The new tests are included for execution with the real repository dependencies.

The already-lost weights of epoch 2 cannot be reconstructed from its loss or from epoch 1 without retraining.
