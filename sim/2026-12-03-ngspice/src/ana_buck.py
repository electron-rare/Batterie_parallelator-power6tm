#!/usr/bin/env python3
"""Post-process buck wrdata files. Usage: ana_buck.py <dir> [t_win_start]
Prints one table row per case. Units: V, A, kHz, ns, ms."""
import sys, os, glob, math

def load(fn):
    t, cols = [], None
    with open(fn) as f:
        hdr = f.readline().split()
        n = len(hdr) - 1
        data = [[] for _ in range(n)]
        for line in f:
            p = line.split()
            if len(p) != len(hdr):
                continue
            t.append(float(p[0]))
            for i in range(n):
                data[i].append(float(p[i + 1]))
    return hdr, t, data

def analyse(fn, win):
    hdr, t, d = load(fn)
    vout, il, qa, sw, fb, vref, vin = d
    tend = t[-1]
    t0 = win if win < tend else tend * 0.6
    idx = [k for k in range(len(t)) if t[k] >= t0]
    k0 = idx[0]
    tw = t[-1] - t[k0]
    vo = vout[k0:]
    # time-weighted mean
    s = 0.0
    for k in range(k0, len(t) - 1):
        s += 0.5 * (vout[k] + vout[k + 1]) * (t[k + 1] - t[k])
    vavg = s / tw
    vpp = max(vo) - min(vo)
    ipk = max(il[k0:])
    # il mean (load check)
    si = 0.0
    for k in range(k0, len(t) - 1):
        si += 0.5 * (il[k] + il[k + 1]) * (t[k + 1] - t[k])
    iavg = si / tw
    # HS-on pulses (qa crossing 0.5)
    rises, widths = [], []
    up = None
    for k in range(k0, len(t) - 1):
        a, b = qa[k], qa[k + 1]
        if a < 0.5 <= b:
            up = t[k] + (0.5 - a) / (b - a) * (t[k + 1] - t[k])
            rises.append(up)
        elif a >= 0.5 > b and up is not None:
            dn = t[k] + (a - 0.5) / (a - b) * (t[k + 1] - t[k])
            widths.append(dn - up)
            up = None
    fsw = (len(rises) - 1) / (rises[-1] - rises[0]) if len(rises) > 2 else float('nan')
    # inductor peak per pulse
    ton = sum(widths) / len(widths) if widths else float('nan')
    # startup: time to 90 % of final avg, max overshoot, max IL
    t90 = next((t[k] for k in range(len(t)) if vout[k] >= 0.9 * vavg), float('nan'))
    vmax_all = max(vout)
    ipk_all = max(il)
    # peak after t90 vs. during startup
    return dict(vavg=vavg, vpp=vpp, ipk=ipk, iavg=iavg, fsw=fsw / 1e3,
                ton=ton * 1e9, n=len(rises), t90=t90 * 1e3,
                vmax=vmax_all, ipk_all=ipk_all, twin=tw * 1e3,
                vin=sum(vin[k0:]) / len(vin[k0:]))

if __name__ == "__main__":
    d = sys.argv[1]
    win = float(sys.argv[2]) if len(sys.argv) > 2 else 5e-3
    print("case,Vin_V,Vout_avg_V,Vout_pp_mV,IL_peak_ss_A,IL_peak_all_A,Iavg_A,fsw_kHz,tON_ns,"
          "pulses_in_window,t90_ms,Vout_max_all_V,win_ms")
    for fn in sorted(glob.glob(os.path.join(d, "*.dat"))):
        name = os.path.basename(fn)[:-4]
        try:
            r = analyse(fn, 3e-3 if 'ccm' in name else win)
        except Exception as e:
            print(name, "ERROR", e)
            continue
        print(f"{name},{r['vin']:.2f},{r['vavg']:.4f},{r['vpp']*1e3:.1f},{r['ipk']:.4f},"
              f"{r['ipk_all']:.4f},{r['iavg']:.4f},{r['fsw']:.1f},{r['ton']:.0f},{r['n']},"
              f"{r['t90']:.2f},{r['vmax']:.4f},{r['twin']:.2f}")
