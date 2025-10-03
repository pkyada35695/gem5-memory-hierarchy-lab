#!/usr/bin/env bash
set -euo pipefail

GEM5=${GEM5:-/path/to/gem5}
GEM5_BIN="$GEM5/build/X86/gem5.opt"
SE="$GEM5/configs/deprecated/example/se.py"

L1I=32kB
L2=1MB

declare -a L1DS=("16kB" "32kB" "64kB" "128kB")
declare -a A1DS=("1" "2" "4" "8")
declare -a LINES=("32" "64" "128")

for L1D in "${L1DS[@]}"; do
  for A1D in "${A1DS[@]}"; do
    for LINE in "${LINES[@]}"; do
      LABEL="l1d_${L1D}_a${A1D}_line${LINE}"
      OUTDIR="runs/${LABEL}"
      mkdir -p "$OUTDIR"
      echo ">>> Running $LABEL"
      "$GEM5_BIN" --outdir="$OUTDIR" "$SE" \
        --cpu-type=TimingSimpleCPU \
        --caches --l2cache \
        --l1i_size=$L1I --l1d_size=$L1D --l2_size=$L2 \
        --l1d_assoc=$A1D --l2_assoc=8 \
        --cacheline_size=$LINE \
        -c ./mem_bench -o "128 16 256"
      python3 tools/parse_stats.py "$OUTDIR/stats.txt" "$LABEL" $L1I $L1D $L2 $A1D 8 $LINE >> results/results.csv
    done
  done
done

echo "Sweep complete. Results in results/results.csv"
