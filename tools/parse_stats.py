#!/usr/bin/env python3
import sys, re, pathlib

# Prints one CSV row:
# label,l1i_size,l1d_size,l2_size,l1d_assoc,l2_assoc,cacheline,sim_seconds,ic_miss_rate,dc_miss_rate,l2_miss_rate,avg_mem_lat

def grab(text, pats):
    for p in pats:
        m = re.search(p, text)
        if m:
            return m.group(1)
    return ""

def to_float(s):
    try:
        return float(s)
    except:
        return None

def miss_rate_from_counts(text, prefix):
    # Prefer direct miss_rate if available (older/newer gems)
    mr = grab(text, [
        rf"{prefix}\.overall_miss_rate::total\s+([\d\.eE\+\-]+)",
        rf"{prefix}\.overall_miss_rate\s+([\d\.eE\+\-]+)",
        rf"{prefix}\.demand_miss_rate::total\s+([\d\.eE\+\-]+)",
    ])
    if mr:
        return mr
    # Fallback: compute from misses/accesses (your stats have these)
    misses = grab(text, [
        rf"{prefix}\.overallMisses::total\s+([\d\.eE\+\-]+)",
        rf"{prefix}\.demandMisses::cpu\.data\s+([\d\.eE\+\-]+)",
        rf"{prefix}\.demandMisses::total\s+([\d\.eE\+\-]+)",
    ])
    accesses = grab(text, [
        rf"{prefix}\.overallAccesses::total\s+([\d\.eE\+\-]+)",
        rf"{prefix}\.demandAccesses::cpu\.data\s+([\d\.eE\+\-]+)",
        rf"{prefix}\.demandAccesses::total\s+([\d\.eE\+\-]+)",
    ])
    m, a = to_float(misses), to_float(accesses)
    if m is not None and a and a > 0:
        return f"{m/a:.6f}"
    return ""

def find_avg_mem_lat(text):
    # Try standard memory controller counters first (seconds)
    v = grab(text, [
        r"system\.mem_ctrl\.avg_mem_acc_lat\s+([\d\.eE\+\-]+)",
        r"system\.mem_ctrls0\.avg_mem_acc_lat\s+([\d\.eE\+\-]+)",
        r"system\.mem_ctrls1\.avg_mem_acc_lat\s+([\d\.eE\+\-]+)",
    ])
    if v:
        return v
    # Fallback proxy: L1D demand miss average latency (ticks -> seconds)
    ticks_total = grab(text, [r"system\.cpu\.dcache\.demandMissLatency::cpu\.data\s+([0-9\.eE\+\-]+)"])
    misses      = grab(text, [r"system\.cpu\.dcache\.demandMisses::cpu\.data\s+([0-9\.eE\+\-]+)"])
    tt, mm = to_float(ticks_total), to_float(misses)
    if tt is not None and mm and mm > 0:
        ticks_per_sec = 1e12  # your run log shows 1e12 ticks/sec
        return f"{(tt/mm)/ticks_per_sec:.9f}"
    return ""

def main():
    if len(sys.argv) < 2:
        print("usage: parse_stats.py stats.txt [label l1i l1d l2 l1d_assoc l2_assoc line]")
        sys.exit(1)

    path = pathlib.Path(sys.argv[1])
    text = path.read_text(errors="ignore")

    label = sys.argv[2] if len(sys.argv) > 2 else "run"
    l1i   = sys.argv[3] if len(sys.argv) > 3 else ""
    l1d   = sys.argv[4] if len(sys.argv) > 4 else ""
    l2    = sys.argv[5] if len(sys.argv) > 5 else ""
    a1d   = sys.argv[6] if len(sys.argv) > 6 else ""
    a2    = sys.argv[7] if len(sys.argv) > 7 else ""
    line  = sys.argv[8] if len(sys.argv) > 8 else ""

    sim_seconds = grab(text, [r"sim_seconds\s+([\d\.eE\+\-]+)", r"simSeconds\s+([\d\.eE\+\-]+)"])

    ic_mr = miss_rate_from_counts(text, r"system\.cpu\.icache")
    dc_mr = miss_rate_from_counts(text, r"system\.cpu\.dcache")
    l2_mr = miss_rate_from_counts(text, r"system\.l2")
    avg_lat = find_avg_mem_lat(text)

    print(f"{label},{l1i},{l1d},{l2},{a1d},{a2},{line},"
          f"{sim_seconds},{ic_mr},{dc_mr},{l2_mr},{avg_lat}")

if __name__ == "__main__":
    main()
