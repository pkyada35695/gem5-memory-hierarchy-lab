# Assignment 3: Exploring Memory Hierarchy Design in gem5
## Setup
- gem5: v23 (X86, SE mode)
- CPU: `TimingSimpleCPU`
- Baseline caches: L1I=32kB, L1D=32kB (a2), L2=1MB (a8), line=64B

## Build benchmark
```bash
gcc -O2 -static -o mem_bench mem_bench.c || gcc -O2 -o mem_bench mem_bench.c
