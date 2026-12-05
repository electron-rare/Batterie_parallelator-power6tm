#!/usr/bin/env python3
"""Solve rail voltage = sim curve V(I) intersected with the datasheet load budget.

Load items (current drawn from the +3.3V rail), sources:
  4x INA237 IQ typ 0.64 mA / max 0.75 mA each      (INA237 datasheet, Electrical Characteristics, IQ)
  TCA9535 ICC operating 400 kHz: 0.011 mA typ / 0.030 max @3.6 V ; 0.022 / 0.040 @5.5 V
  ISO1540 ICC2 (bus high): 1.9 typ / 3.5 max @3-3.6 V ; 2.5 / 4.0 @4.5-5.5 V (table 6.10)
  J2 yellow LED via R3 220R : (V-Vf)/220, Vf=2.0 V ASSUMED (LED data not read)
  D20..D27 via R29..R36 330R: n_on*(V-Vf)/330, Vf=2.0 V ASSUMED, TCA output drop ignored
  R17,R18,R28,R37,R38 10k  : worst case all pulled to GND by jumpers: 5*V/10k
  R15,R16 1k SDA/SCL pull-ups: bus active ~50 % low each: V/1k
  H23..H26 pin 1 (+3.3V to sub-cards): NOT ESTABLISHED, excluded
usage: budget_rail.py results.csv
"""
import sys, csv, collections

curves = collections.defaultdict(list)
for r in csv.DictReader(open(sys.argv[1])):
    curves[(float(r['vcc_V']), int(r['Rser_ohm']))].append((float(r['Iload_mA']), float(r['Vrail_V'])))
for k in curves: curves[k].sort()

def vcurve(k, i):
    pts = curves[k]
    if i <= pts[0][0]: return pts[0][1]
    if i >= pts[-1][0]: return pts[-1][1]
    for (i0, v0), (i1, v1) in zip(pts, pts[1:]):
        if i0 <= i <= i1:
            return v0 + (v1 - v0) * (i - i0) / (i1 - i0)

def load(sc, v):
    hi = v > 3.6
    ina = 4 * (0.75 if sc == 'D' else 0.64)
    tca = (0.040 if hi else 0.030) if sc == 'D' else (0.022 if hi else 0.011)
    iso = (4.0 if hi else 3.5) if sc == 'D' else (2.5 if hi else 1.9)
    led_y = max(v - 2.0, 0) / 220 * 1e3
    led_s = max(v - 2.0, 0) / 330 * 1e3
    i = ina + tca + iso
    if sc in 'BCD': i += led_y
    if sc == 'C': i += 4 * led_s
    if sc == 'D': i += 8 * led_s + 5 * v / 10 + v / 1.0
    return i

def solve(k, sc):
    lo, hi = 0.0, 7.0
    for _ in range(60):
        v = 0.5 * (lo + hi)
        # f(v) = vcurve(load(v)) - v is decreasing in v
        if vcurve(k, load(sc, v)) > v: lo = v
        else: hi = v
    v = 0.5 * (lo + hi)
    return v, load(sc, v)

def sub_budget(k, vmin=3.0):
    """extra current (mA) beyond scenario B allowed before the rail falls below vmin"""
    lo, hi = 0.0, 160.0
    for _ in range(60):
        m = 0.5 * (lo + hi)
        if vcurve(k, m) >= vmin: lo = m
        else: hi = m
    return lo

print("VCC_V,Rser,open_V(2mA pt),A_chips_V(mA),B_+LEDjaune_V(mA),C_+4LED_V(mA),D_worst_V(mA)")
for k in sorted(curves):
    row = [f"{k[0]}", f"{k[1]}", f"{vcurve(k, 0):.2f}"]
    for sc in 'ABCD':
        v, i = solve(k, sc)
        row.append(f"{v:.2f}({i:.1f})")
    print(",".join(row))
print()
print("VCC_V,Rser,total I (mA) at which rail=3.0 V,sub-card budget beyond scenario B (mA)")
for k in sorted(curves):
    vB, iB = solve(k, 'B')
    t = sub_budget(k)
    print(f"{k[0]},{k[1]},{t:.1f},{max(t-iB,0):.1f}")
