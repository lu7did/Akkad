# Kraken v0.1.37 — persistent training extensions

Baseline: lu7did/Akkad main, train.py blob 1a8fbaf833405368cf1bd455e365c0fc6c27439d,
run_train.ps1 blob eda8657f1890d25fb02eac8bbb1cf01558683d34.

## Install and extend

Extract this archive into the parent directory of the existing `akkad` checkout (the
archive's top-level directory is `akkad`). Overwrite only the supplied source files.
Do not remove the dataset, manifests, checkpoint files or recovery slots. Ensure that
no other Kraken training process is running.

From `akkad/nanoGPT/tools/train` in the existing Python environment:

```powershell
python -m unittest -v test_kraken_extension
.\run_train.ps1 --mon 9 --extend 15 --extend-min-lr 1e-5
```

Keep all original configuration parameters, including `--epochs 10` (default).
If the original invocation used non-default parameters, repeat them unchanged.
`--extend 15` is an absolute total (epochs 11–15 here), not five additional arguments.
The new schedule starts at the latest committed epoch's LR (3e-5 in this run)
and decays smoothly to 1e-5. Without an explicit extension minimum, the floor is
one third of the previous endpoint. Existing early stopping patience is unchanged.

The plan is persisted in `data/kraken_training.json`. A backup of the previous
state is saved as `data/kraken_training.pre-extension-010.json`. All existing
epoch checkpoints retain their original contents and hashes; `best.pt` changes
only when required to match the best global epoch. Existing configuration identity
is preserved for MON 10. Recovery checkpoints are bound to the exact extension
schedule. The trainchain continues automatically to MON 10 and 11 on completion.

After an interruption, execute:

```powershell
.\run_train.ps1 --mon 9
```

Repeating the same explicit extension is also supported; changing an already
registered target or LR is rejected while that plan is in progress. An additional
extension beyond the current target requires completion by max_epochs.
If the original plan used non-default arguments, repeat them on restart too.

## Verification

Regression tests exercise the original and extension cosine schedules, persisted
plan validation, a simulated interruption and recovery, and early stopping with
the original best checkpoint retained. The tests use synthetic CPU checkpoints,
not real model weights. XPU/PyTorch and Windows PowerShell execution require the
actual target environment.
