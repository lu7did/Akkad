# Kraken trainchain v0.1.32

Incremental training of the original 25,269,760-parameter nanoGPT/Chimera model.
Requires the existing, validated Chimera setup (nanoGPT v0.1.31 plus the pinned
upstream model), the active Python environment with torch, numpy, python-chess,
Rust/Cargo and Stockfish for BK only. Does not install Python dependencies,
change the original assets, evaluate corpus positions with a chess engine, or
promote Kraken in Nurse. No changes to MiniMind, Nurse or UCI search logic.

## Launch

From `akkad/nanoGPT/tools/train` in the existing environment:

```powershell
.\run_train.ps1 --mon 1
```

Options are accepted as `--name value` (or `-name value`); fractions use a dot
as decimal separator. Quote paths, percentages and `*` values as appropriate.
The script resolves its own paths, forwards arguments as an array, checks each
Python exit code and halts on error. It does not invoke `run_setup.ps1` again:
MON 1 verifies the existing immutable original; if missing, run the existing
setup separately. To resume after a failure start at the failed MON, keeping
all applicable arguments identical. For example:

```powershell
.\run_train.ps1 --mon 9
.\run_train.ps1 --mon 11 --k 10 --depth 10 --movetime 15000
```

To change the corpus size or source proportions, repeat MON 4 onward (the
verified raw downloads are reusable). If a different Kraken training run is
intended, first explicitly archive `data/kraken_training.json` and
`assets/kraken/checkpoints/`, including best.pt. A different training
configuration cannot silently resume or overwrite a completed run. Back up
`assets/kraken/kraken.pt` and its manifest if you need to preserve a previous
export too. No file in assets/chimera is opened for writing by this chain.

## Sources

Two original training files, not regenerated from PGN:

- `ethanjtang/GAMBIT-lichess-puzzle-positions`, `training-puzzle-positions.txt`
  (Woodpecker, published count 13,341,057).
- `ethanjtang/GAMBIT-stockfish18-selfplay`,
  `sf18_selfplay_unique-position-bestmove-pairs.txt` (Beaver, 54,681 published).
- Published `validation_puzzles_*.txt` in the first repository are downloaded
  separately for leakage exclusion. They do not count toward the 10M quota.

Single complementary source: `T78-aug2022-bestmove-12tb7p.binpack`, published
as `linrock/nn-bc24c101ada0-test78-aug2022-bestmove-12tb7p` on Kaggle and
listed in the Stockfish NNUE data inventory. It is a Leela T78 bestmove export
used for Stockfish training, not a corpus searched from scratch by Stockfish.
It avoids the high-simple-eval-1k selection of the smallnet T79 file. The
actual binary, archive member name, download size and quality have not been
verified in the development container. The downloader insists on the selected
archive/member (the documented T78/test78 spelling is supported); it does not
substitute another source or download other binpacks. If Kaggle requires
credentials use its normal API credentials (`KAGGLE_API_TOKEN`, or
`KAGGLE_USERNAME`/`KAGGLE_KEY`, or `~/.kaggle/kaggle.json`). If automatic download
is unavailable, download this same dataset from Kaggle, extract the exact
binpack and run:

```powershell
.\run_train.ps1 --mon 3 --binpack-local 'D:/data/T78-aug2022-bestmove-12tb7p.binpack'
```

Sources:
- https://huggingface.co/datasets/ethanjtang/GAMBIT-lichess-puzzle-positions
- https://huggingface.co/datasets/ethanjtang/GAMBIT-stockfish18-selfplay
- https://robotmoon.com/nnue-training-data/
- https://www.kaggle.com/datasets/linrock/nn-bc24c101ada0-test78-aug2022-bestmove-12tb7p
- https://docs.rs/sfbinpack/0.6.5/sfbinpack/struct.TrainingDataEntry.html

Hugging Face downloads use pinned resolved commits, remote length and SHA-256
when supplied. Cached downloads are verified with local SHA-256. Kaggle archive
is checked on extraction (ZIP CRC), and local SHA-256 recorded; no unpublished
remote hash is invented. Ensure ample disk space for source archive + extracted
binpack + JSONL + SQLite temporary indexes + token streams + checkpoints. The
binpack download is the complete selected archive, not all datasets; conversion
samples random indexed chunks spread throughout it and stops at the required
number of valid unique rows. The sample is reproducible but not an independently
uniform draw of individual positions. No automatic substitute if there are too
few eligible unique records. Interrupted HTTP transfers are restarted, not
resumed by Range; complete downloads are reused.

## MON stages

| MON | Program | Output |
|---|---|---|
| 1 | preflight.py | verifies original SHA-256, pinned model, device and dependencies |
| 2 | download_chimera.py | data/raw/chimera/*, data/kraken_chimera_download.json |
| 3 | download_binpack.py | data/raw/binpack/* or explicit local file, data/kraken_binpack_download.json |
| 4 | chimera_convert.py | data/chimera_original.jsonl, data/kraken_chimera_convert.json |
| 5 | binpack_convert.py + Rust decoder | data/binpack_positions.jsonl, data/kraken_binpack_convert.json |
| 6 | consolidate.py | data/consolidated.jsonl, data/kraken_consolidate.json |
| 7 | corpus_audit.py | data/kraken_corpus_audit.json |
| 8 | prepare.py | data/train.bin, data/val.bin, data/kraken_prepare.json |
| 9 | train.py | assets/kraken/checkpoints/epoch-NNN.pt, best.pt, data/kraken_training.json, data/kraken_train.json |
| 10 | validate.py | data/kraken_validation.json, assets/kraken/kraken.pt, meta.pkl, manifest.json |
| 11 | benchmark_bk.py | data/kraken_bk.json (original and new UCI engines, 24 cases each) |

The default total is 10M positions inclusive of validation; exact per-source
quotas after deduplication are:

| Source | Train | Validate | Total |
|---|---:|---:|---:|
| Chimera | 2,400,000 | 600,000 | 3,000,000 |
| T78 | 5,600,000 | 1,400,000 | 7,000,000 |
| Total | 8,000,000 | 2,000,000 | 10,000,000 |

Original source sample preserves the relative Woodpecker/Beaver proportions.
Deduplication key: board, side to move, castling rights, legal en passant;
full six-field FEN is retained in the text. A single record per key across
sources/splits; original sampled positions have precedence. Published original
puzzle validation and BK positions are excluded by the same key. The internal
validation split is disjoint from Kraken's training but includes examples
potentially seen during historical Chimera training. Adjacent positions from
one game may occur in both splits; this is a position-level split, not a
game-level holdout. BK is small and may have been seen historically by Chimera;
not enough to establish an ELO gain. Compare against Buddy and other acceptance
opponents before promotion.

The binpack score and result are relative to the side to move (sfbinpack API),
kept raw, not converted to CP or signed again. The score is only metadata and
is never used as a training target. The record stores a legal, normalized
standard UCI move, SAN generated deterministically with python-chess, the full
FEN and provenance. Legal domain and model context/vocabulary are validated.
No Stockfish calls to generate labels. The `mv` field in general binpacks is a
played move; source bestmove provenance is the basis for using T78, not a
claim that every label is the unique objectively optimal move.

## Training

Default configurable options: `--positions 10000000 --new-fraction 0.70
--val-fraction 0.20 --seed 42 --device xpu --epochs 10 --patience 2
--lr 3e-4 --min-lr 3e-5 --batch 16 --grad-accum 4 --dtype bf16
--weight-decay 0.1 --clip 1.0`. Use `--dtype fp32` explicitly if BF16 is not
supported; no silent CPU fallback. Batch and accumulation are provisional
engineering defaults, not empirically sized on the user's XPU.

Exact original pinned GPT architecture and 58-char vocabulary; initialize from
original Chimera checkpoint, with a fresh AdamW optimizer (betas .9/.95), all
parameters trainable. Preserve original full-text causal next-token objective
(FEN, UCI, SAN, delimiters); do not train a CP/value head. Unlike upstream's
random windows sampled indefinitely, epochs here are defined as full passes
across the token stream in contiguous 128-token target blocks shuffled for
training. Every target token is included exactly once in an epoch except the
first token of each split (no predecessor); last block padding targets are
ignored. This is an explicit implementation choice to define measurable full
epochs. Verify and validate use deterministic sequential blocks with dropout
and gradient updates disabled. Report token-weighted cross-entropy loss. Cosine
LR decay over planned epochs, early stop after two consecutive non-improving
validation epochs. No claim that loss alone establishes playing strength.

Every completed epoch stores model, optimizer, RNG state, configuration and
history. Resume at epoch boundary with matching data digests/configuration;
interrupted epoch is repeated from last complete checkpoint. best.pt is the
lowest-validation-loss trained epoch, not necessarily better than original
Chimera. Step 10 compares held-out loss against original and exports best to
`assets/kraken/kraken.pt` with separate original-vocabulary copy and provenance.
No automatic replacement of Chimera or change to brains.json. Step 11 runs
BK through both existing UCI paths with identical K, depth, time, threads,
hash; defaults K=10, depth=10, 15000ms, threads=1, hash=16; configure as needed.
Full training/verify/validate passes are expensive; no artificial pilot size is
substituted. Progress bars report actual bytes, records, tokens or work units,
remaining, percentage and ETA based on measured throughput. Before the first
measurement (or for unmeasurable Cargo build/checkpoint work) ETA is unknown.

## Deploy explicitly

Existing default `player.py` and Chimera arguments are unchanged. The minimal
backend extension permits only an explicit `assets/kraken` directory with its
validated export and provenance manifest; original Chimera still checks its
original fixed hashes. For example, from `nanoGPT/src`:

```powershell
python player.py --assets ../assets/kraken --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --device xpu --depth 10 --k 10 --timeout 15000
```

For a separate Nurse brain, copy the Chimera profile into a new `kraken` entry
and add `--assets`, `C:/Users/pedro/github/Bobby/akkad/nanoGPT/assets/kraken`
to `args`. Preserve the original Chimera profile and its args. Do not use
`--weights` alone pointing at Kraken while `--assets` still defaults to Chimera.

## Development validation and limitations

49 previous offline regressions + 14 new offline tests passed (Python 3.13.5,
PyTorch 2.10 CPU). New tests cover quota arithmetic, source parser, chunk index
framing, SQLite dedup/export, mocked download integrity/reuse, consolidated
split/tokenization, full target block coverage, synthetic train/verify/validate,
checkpoint restore, patience, configuration mismatch and CLI help. No actual
Hugging Face/Kaggle downloads, large corpus conversion, Rust compilation,
PowerShell execution, real python-chess move validation, upstream Chimera
training, XPU performance or real BK tournament were run in this environment.
These must be verified on the target system. Source download size and actual
quality of T78 are not claimed to be validated. No weight files are included
in the patch. All downloaded/generated data and logs reside in data; all
Kraken weights/checkpoints reside under assets/kraken. Programs are under
tools/train, apart from the minimal existing src/backend.py loader extension.


### v0.1.33 — console telemetry correction

All MON 1–11 stages use the shared `kraken_progress.py` renderer. Interactive Windows consoles use Unicode console output directly; the physical line is limited to the visible width minus one column to avoid wrapping. Exact processed/total/remaining counts, percent and ETA are retained; long names and optional details are compacted. Loss is reserved for train/verify/validate. A complete operation ends in one newline. Noninteractive output uses complete periodic lines (30 s) instead of concatenating carriage-return frames. Cargo details stay in `data/kraken_cargo.log`; its indivisible build phase cannot have a measured ETA before completion. Very narrow windows that cannot fit exact counts also use complete periodic lines; widen the console. The data plan version remains 0.1.32 so verified downloads, manifests and checkpoints are compatible. No change to training objective or data. A download already running uses the old code until it exits; completed downloads are reused, incomplete `.part` files restart according to the existing downloader behavior.

### v0.1.35 — T78 sharded archive recovery
The actual archive reported by the user contains 729 raw BINP shards. MON 3 now treats one published dataset as one or many shards, not as exactly one member. It retains the downloaded ZIP and verifies its cached SHA-256, validates BINP headers and chunk boundaries in each member, reads each member to EOF (ZIP CRC verification), and streams the unchanged framed chunks into the canonical combined binpack. No separate extracted shard copies are created. The combined size is printed and free disk space checked before extraction; sufficient space for that entire file is required in addition to the retained ZIP. A partial combined file is deleted on failure. The manifest lists member names, sizes, CRCs and chunk count. MON 5 retains its existing global seeded chunk sampling and quota. The plan schema stays at 0.1.32, so prior downloaded Chimera files remain compatible. Offline tests reproduce 729 synthetic shards and use the existing MON 5 indexer; the real 11.5 GB archive and Rust decoding were not tested locally. Resume with `./run_train.ps1 --mon 3`.
