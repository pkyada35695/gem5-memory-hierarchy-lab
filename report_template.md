# Assignment 3 – Exploring Memory Hierarchy Design in gem5 (Report Template)

**Name:** YOUR NAME  
**Course/Section:** …  
**Date:** …

## Part 1 – Conceptual Analysis (2–3 pages)

### 1. Memory Technologies
- SRAM vs DRAM: latency, bandwidth, cost per bit, energy.
- Non‑volatile memories (e.g., NAND/PCM/MRAM) – where they might fit.

**Key point for hierarchy placement:** …  
**Performance/Cost trade‑offs:** …

### 2. Advanced Cache Optimizations
- Prefetching (demand vs next‑line vs stride).  
- Victim cache (small fully‑assoc buffer for evicted lines).  
- Cache partitioning/QoS (way partitioning, CAT).  

**How each reduces misses or stalls:** …

### 3. Virtual Memory & VMs
- Address translation, page tables, TLB, huge pages.  
- Page replacement basics (LRU-ish).  
- Virtual machines and nested translation (EPT/NPT) at a high level.

**Why VM is essential and its costs:** …

### 4. Cross‑Cutting Issues
- Cost, power, die area, verification complexity.
- Workload sensitivity (streaming vs pointer‑chasing).  
- Emerging trends (chiplets, HBM, CXL memory expansion).

**Takeaways:** …

---

## Part 2 – gem5 Experiments

### A. Experimental Setup
- gem5 revision: (commit hash or date)  
- Mode: SE (user-level)  
- ISA: X86  
- CPU: TimingSimpleCPU  
- Program: `mem_bench` (`array_mb=…`, `stride=…`, `N=…`)  
- Baseline caches: L1I 32kB, L1D 32kB (assoc 2), L2 1MB (assoc 8), line 64B.

**Screenshot(s):** terminal end of run, `m5out/config.ini` header.

### B. Baseline Results
Paste a table (copy from `results/results.csv`) and one small chart (Miss rate vs level).

### C. Parameter Sweeps
- **Vary L1D size:** 16–128kB  
- **Vary associativity:** 1–8 ways  
- **Vary line size:** 32/64/128B

For each, include a graph and 2–3 sentence analysis linking to theory.

### D. Virtual Memory / TLB Exploration
- What you changed (e.g., TLB sizes in config, or page size).  
- Paste the `stats.txt` lines for TLB hits/misses, page faults (if present).  
- Brief analysis of how TLB behavior affected AMAT/perf.

### E. Troubleshooting Notes
- Any build/run errors and how you fixed them.

### F. References (APA)
- Course text/notes, gem5 docs, any other sources.

---

## Appendix
- Command lines you used.
- System info (CPU/RAM/OS).
