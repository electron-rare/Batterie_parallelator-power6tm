#!/usr/bin/env python3
"""Generate ngspice benches for the isolated local rail "+3.3V" of BMU-v2-48v.

INPUTS (designator = value @ source)
  U4  VPS8505 (BOM C2986360)  VPS8505 datasheet (VPSC, Oct 2021, LCSC C2986360):
        fSW 390 kHz typ (363..485), tBBM 175 ns, RDS(on) 90 mohm typ @VCC 4.5 V,
        108 mohm typ @3.0 V, VCC 2.3..6 V, break-before-make 175 ns.
  TR1 VPT85BB-01A (BOM C2875071)  VPT85XX-0XA datasheet (LCSC C2875071):
        L 150 uH, turns 1:1:1.11:1.11, DCR 0.34:0.34:0.38:0.38 ohm,
        rated Vin 5 V -> Vout 5 V, 1 W.
  R6, R7 = 50R (BOM C163926): VD2->R6->TR1.1, VD1->R7->TR1.3 (netlist export
        BMU_v2_48v.kicad_sch).  The VPS8505 typical circuit (datasheet fig 10.1)
        has NO series resistor: run with 50 and with 0 ohm.
  D5, D9 = "1A/100V" SS110 (BOM C22368706): VF 0.85 V max @1 A (table),
        ~0.5 V @10 mA, ~0.62 V @100 mA read off Fig.3 (+-0.07 V)
        -> model Is=2e-8 N=1.5 Rs=0.15.
  C8 0.1uF, C15 1uF, C16 10uF (rail), C3/C5/C7/C9/C11/C21 0.1uF decoupling
        (netlist export), nominal values, no DC-bias derating.
  TR1.2 = VCC (centre tap), TR1.5 = GND (local), TR1.4 -> D9, TR1.6 -> D5.
MODEL: switch-level push-pull + coupled inductors (k=0.999, leakage unknown).
No current-clamp / soft-start (ILIM0 0.5 A first 3 ms) modelling: steady state only.
"""
import sys, os

TPL = r"""* VPS8505 + VPT85BB-01A push-pull, case {name}
.param VCCv={vcc} Rser={rser} Iload={iload}
.param fsw=390k T={{1/fsw}} Ton={{T/2-175n}}
.param rds={{max(0.09,0.108-(VCCv-3)*0.009)}}
Vcc vcc 0 DC {{VCCv}}
Rvs vcc vcci 20m
Cc1 vcci 0 10u
Cc2 vcci 0 0.1u
Vg1 g1 0 PULSE(0 1 0 5n 5n {{Ton}} {{T}})
Vg2 g2 0 PULSE(0 1 {{T/2}} 5n 5n {{Ton}} {{T}})
.model SWD SW(Vt=0.5 Vh=0.1 Ron=1 Roff=1e8)
S1 vd1 0 g1 0 SWD1
S2 vd2 0 g2 0 SWD2
.model SWD1 SW(Vt=0.5 Vh=0.1 Ron={{rds}} Roff=1e8)
.model SWD2 SW(Vt=0.5 Vh=0.1 Ron={{rds}} Roff=1e8)
.model DB D(Is=1e-10 Rs=0.1 Cjo=50p)
Cd1 vd1 0 100p
Cd2 vd2 0 100p
DB1 0 vd1 DB
DB2 0 vd2 DB
R7 vd1 t3 {{max(Rser,1m)}}
R6 vd2 t1 {{max(Rser,1m)}}
* transformer: primary halves (dot at centre tap / far end), secondary halves
Lpa vcci xa 150u
Rpa xa t1 0.34
Lpb t3b vcci 150u
Rpb t3 t3b 0.34
Lsa s5 ya {{150u*1.11*1.11}}
Rsa ya s6 0.38
Lsb s4b s5 {{150u*1.11*1.11}}
Rsb s4 s4b 0.38
K1 Lpa Lpb 0.999
K2 Lpa Lsa 0.999
K3 Lpa Lsb 0.999
K4 Lpb Lsa 0.999
K5 Lpb Lsb 0.999
K6 Lsa Lsb 0.999
Rref s5 0 1e9
.model SS110 D(Is=2e-8 N=1.5 Rs=0.15 Cjo=60p)
D5 s6 rail SS110
D9 s4 rail SS110
C8 rail s5 0.1u
C15 rail s5 1u
C16 rail s5 10u
Cd rail s5 0.6u
Bld rail s5 I={{Iload*min(max(v(rail,s5)/1,0),1)}}
.options reltol=2m abstol=1n vntol=1u method=gear gmin=1e-10 itl4=50
.ic v(rail)={guess}
.tran 5n {tstop} {tstart} 10n
.control
set wr_singlescale
set wr_vecnames
option numdgt=7
run
let vr = v(rail)-v(s5)
let icc = -i(Vcc)
wrdata {out} vr icc
quit
.endc
.end
"""

def main(outdir):
    names = []
    for vcc in (2.97, 3.3, 3.63, 4.5, 5.0, 5.5):
        for rser in (50, 0):
            for ima in (0, 2, 5, 10, 15, 20, 30, 40, 60, 80, 120, 160):
                i = ima / 1000
                guess = max(1.11 * vcc - 0.30 - (1.23 * rser + 2.0) * i, 0.3)
                ts, t0 = ('16m', '15.4m') if ima <= 5 else ('6m', '5.4m')
                name = f"vcc{vcc}_r{rser}_i{ima}mA"
                net = TPL.format(name=name, vcc=vcc, rser=rser, iload=i,
                                 guess=f"{guess:.3f}", tstop=ts, tstart=t0,
                                 out=os.path.join(outdir, name + ".dat"))
                open(os.path.join(outdir, name + ".cir"), "w").write(net)
                names.append(name)
    print(len(names), "cases")

if __name__ == "__main__":
    main(sys.argv[1])
