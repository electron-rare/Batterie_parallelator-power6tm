#!/usr/bin/env python3
"""FB-pin ripple (pp, mV) and switching-period spread in the last window. usage: ana_fb.py file t0"""
import sys, statistics
fn, t0 = sys.argv[1], float(sys.argv[2])
rows = [l.split() for l in open(fn).read().splitlines()[1:]]
t = [float(r[0]) for r in rows]; qa = [float(r[3]) for r in rows]; fb = [float(r[5]) for r in rows]
k0 = next(k for k in range(len(t)) if t[k] >= t0)
pp = max(fb[k0:]) - min(fb[k0:])
rises = [t[k] for k in range(k0, len(t)-1) if qa[k] < 0.5 <= qa[k+1]]
per = [rises[i+1]-rises[i] for i in range(len(rises)-1)]
print(f"{fn.split('/')[-1]} FB_pp={pp*1e3:.1f} mV  T_mean={statistics.mean(per)*1e6:.3f} us  T_min={min(per)*1e6:.3f}  T_max={max(per)*1e6:.3f}  n={len(per)}")
