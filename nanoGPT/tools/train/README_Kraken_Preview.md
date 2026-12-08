# Kraken preview — v0.1.36

While MON 9 is still running, open a second PowerShell with the same Python
environment and run from `nanoGPT/tools/train`:

```powershell
python .\export_preview.py
```

The script reads the atomically published `data/kraken_training.json`, selects
its committed best epoch and loads the corresponding immutable `epoch-NNN.pt`
on CPU. It deliberately does not open `best.pt`, because the trainer may be
replacing it. The state is sampled once: a new best published later requires
another invocation. At least one epoch must have finished train, verify and
validate and published its checkpoint. No training/validation pass is rerun.

The script prints a ready-to-copy `--assets "..."` argument. Its directory
`assets/kraken/preview/epoch-NNN-<12 hex SHA256 chars>/` contains `kraken.pt`,
`meta.pkl` and `manifest.json`. A successfully exported snapshot is immutable
and reused on later invocations for the same epoch/checkpoint hash. Use the
printed directory in `player.py --assets ...` (do not pass `--weights best.pt`).
Use `--device cpu` for interim games while XPU training continues; CPU inference
can be slower and still consumes CPU/RAM. Final MON 10 remains unchanged.
The original Chimera, active checkpoints, training state and final Kraken
assets are never written by the exporter. Existing inference processes must be
restarted to see the new backend. No need to restart the active trainer.

Tests: `python -m unittest test_preview` from tools/train. The offline test
uses synthetic tensors and fixture hashes, not the user's actual weights.
