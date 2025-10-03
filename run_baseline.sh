#!/usr/bin/env bash
set -euo pipefail

# === Edit this to your gem5 path ===
GEM5=${GEM5:-/path/to/gem5}
GEM5_BIN="$GEM5/build/X86/gem5.opt"
SE="$GEM5/configs/deprecated/example/se.py"

mkdir -p runs/baseline
OUTDIR="runs/baseline"

# Baseline params (gem5 defaults + L2 enabled)
L1I=32kB
L1D=32kB
L2=1MB
A1D=2
A2=8
LINE=64

"$GEM5_BIN" --outdir="$OUTDIR" "$SE" \
  --cpu-type=TimingSimpleCPU \
  --caches --l2cache \
  --l1i_size=$L1I --l1d_size=$L1D --l2_size=$L2 \
  --l1d_assoc=$A1D --l2_assoc=$A2 \
  --cacheline_size=$LINE \
  -c ./mem_bench -o "64 16 256"

# Append parsed metrics to CSV
python3 tools/parse_stats.py "$OUTDIR/stats.txt" baseline $L1I $L1D $L2 $A1D $A2 $LINE >> results/results.csv
echo "Baseline complete. See $OUTDIR/ and results/results.csv"
