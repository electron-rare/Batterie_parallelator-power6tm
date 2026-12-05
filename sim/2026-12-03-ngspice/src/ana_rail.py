#!/usr/bin/env python3
"""Rail results: <dir> -> CSV vcc,rser,i_mA,Vrail_mean,Vpp_mV,drift_mV,Icc_mA,Pin/Pout"""
import sys, glob, os, re
d = sys.argv[1]
print("vcc_V,Rser_ohm,Iload_mA,Vrail_V,Vpp_mV,drift_mV,Icc_mean_mA")
for fn in sorted(glob.glob(os.path.join(d, "*.dat"))):
    m = re.match(r"vcc([\d.]+)_r(\d+)_i(\d+)mA", os.path.basename(fn))
    if not m: continue
    rows = [l.split() for l in open(fn).read().splitlines()[1:]]
    t = [float(r[0]) for r in rows]; v = [float(r[1]) for r in rows]; ic = [float(r[2]) for r in rows]
    def tmean(x, a, b):
        s = 0.0; T = 0.0
        for k in range(len(t) - 1):
            if a <= t[k] < b:
                dt = t[k+1] - t[k]; s += 0.5*(x[k]+x[k+1])*dt; T += dt
        return s / T
    t0, t1 = t[0], t[-1]; mid = 0.5*(t0+t1)
    vm = tmean(v, t0, t1+1); v1 = tmean(v, t0, mid); v2 = tmean(v, mid, t1+1)
    # ripple over last 100 us
    vv = [v[k] for k in range(len(t)) if t[k] >= t1 - 100e-6]
    print(f"{m.group(1)},{m.group(2)},{m.group(3)},{vm:.4f},{(max(vv)-min(vv))*1e3:.1f},{(v2-v1)*1e3:.1f},{tmean(ic,t0,t1+1)*1e3:.2f}")
