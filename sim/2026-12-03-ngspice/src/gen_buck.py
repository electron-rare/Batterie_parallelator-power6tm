#!/usr/bin/env python3
"""Generate ngspice benches for U9 (LM5163QDDARQ1) buck, BMU-v2-48v.

INPUTS (designator = value @ source)
  U9  LM5163QDDARQ1      BMU_v2_48v.kicad_sch (netlist export, value field)
  R48 61.9k  RON         BMU_v2_48v.kicad_sch  (RON_SW net, U9.4 -> GND)
  R24 316k / R25 100k    FB divider, MANUAL_SW -> FB_SW -> GND (U9.5)
  R49 330k  (SW -> RIP), C23 3.3nF (RIP -> MANUAL_SW), C17 82pF (RIP -> FB_SW)
                         = TI type-3 ripple network (datasheet Table 6-1)
  C22 2.2nF/50V          BST_SW <-> SW_NODE (U9.7/U9.8)
  C19, C20 22uF/25V      MANUAL_SW -> GND
  C12, C13 2.2uF/100V    +BATT_SW -> GND (U9.2 VIN, U9.3 EN/UVLO tied to VIN)
  L1 100uH               schematic value "100uH,1.2A" (BOM C5174474);
                         DCR 0.338 ohm from the brief (YNR1050-101M), not
                         re-verified here.
  Datasheet SNVSBC2A (LM5163-Q1) :
     Eq.11  tON = RRON[kohm] / (VIN[V] * 2.5)  [us]   (checked vs tON1..tON4)
     Eq.1   FSW = VOUT*2500/RRON ; VREF 1.2 V (1.181..1.218)
     tSS 3 ms (1.75..4.75) ; IPEAK 0.75 A (0.63..0.87) ; IVALLEY 0.6 (0.5..0.72)
     RDS(on) HS 0.725 ohm, LS 0.33 ohm (typ)
     tON(min)/tOFF(min) 50 ns
MODEL: behavioural COT written for this bench (TI PSpice/TINA model NOT used).
"""
import sys, os

TPL = r"""* LM5163 behavioural COT buck - case {name}
* Vin={vin} V  Iload~{iload} A  Cout(total)={cout} F  Ilim={ilim} A
.param Vinp={vin} Iload={iload} Rk=61.9 Ilim={ilim} Ival=0.6 Cout={cout}
.param Ct=100p Vth=1
.param kc={{Ct*Vth*2.5/(Rk*1e-6)}}
.param Tstop={tstop}
* --- input (source + C12/C13 nominal, no DC-bias derating)
Vsrc vsrc 0 PWL(0 0 100u {{Vinp}})
Rsrc vsrc vin 0.2
Cin1 vin ci1 2.2u
Ri1 ci1 0 10m
Cin2 vin ci2 2.2u
Ri2 ci2 0 10m
* --- power stage
.model SWH SW(Vt=0.5 Vh=0.05 Ron=0.725 Roff=1e8)
.model SWL SW(Vt=0.5 Vh=0.05 Ron=0.33 Roff=1e8)
.model DBD D(Is=1e-9 N=1.5 Rs=0.3)
SHS vin sw hsa 0 SWH
SLS sw 0 lsa 0 SWL
DLS 0 sw DBD
DHS sw vin DBD
Csw sw 0 20p
L1 sw n1 100u
Rdcr n1 n2 0.338
Vsl n2 vout 0
* C19/C20 total split in two with 5 mohm ESR each
Co1 vout co1m {{Cout/2}}
Re1 co1m 0 5m
Co2 vout co2m {{Cout/2}}
Re2 co2m 0 5m
Rload vout 0 {rload}
* --- feedback + type-3 ripple network as drawn (R24,R25,R49,C23,C17)
R24 vout fb 316k
R25 fb 0 100k
R49 sw rip 330k
C23 rip vout 3.3n
C17 rip fb 82p
* --- controller (behavioural)
Bvref vref 0 V={{1.2*min(max(time/3m,0),1)}}
Bfb dfb 0 V={{v(vref)-v(fb)}}
Bval dval 0 V={{Ival-i(Vsl)}}
Bzc dzc 0 V={{0.005-i(Vsl)}}
Bil dil 0 V={{i(Vsl)-Ilim}}
* tcal=20 ns: lead that cancels the ~20 ns of digital delays so that
* measured tON matches datasheet Eq.11 (calibration, see CCM runs)
Btm dtm 0 V={{v(ct)-Vth+kc*v(vin)*20n/Ct}}
.model a_fb adc_bridge(in_low=0 in_high=0.5m rise_delay=5n fall_delay=5n)
.model a_val adc_bridge(in_low=0 in_high=10m rise_delay=1n fall_delay=1n)
.model a_zc adc_bridge(in_low=0 in_high=1m rise_delay=1n fall_delay=1n)
.model a_il adc_bridge(in_low=-10m in_high=0 rise_delay=1n fall_delay=1n)
.model a_tm adc_bridge(in_low=-0.3 in_high=0 rise_delay=1n fall_delay=1n)
Aa1 [dfb] [cfb] a_fb
Aa2 [dval] [cval] a_val
Aa3 [dzc] [czc] a_zc
Aa4 [dil] [cil] a_il
Aa5 [dtm] [ctm] a_tm
.model g_or d_or(rise_delay=1n fall_delay=1n)
.model g_and d_and(rise_delay=1n fall_delay=1n)
.model g_nor d_nor(rise_delay=1n fall_delay=1n)
.model g_inv d_inverter(rise_delay=1n fall_delay=1n)
Ao1 [ctm cil] rst g_or
Ai1 rst nrst g_inv
Aan1 [cfb cval] setraw g_and
Aan2 [setraw nrst] setg g_and
.model pd d_pulldown
Apd1 d0 pd
Apd2 clk0 pd
.model dffm d_dff(clk_delay=1n set_delay=1n reset_delay=1n ic=0 rise_delay=1n fall_delay=1n)
Adff1 d0 clk0 setg rst q nq dffm
* zero-cross latch (diode emulation)
Aan3 [nq czc] setz g_and
Adff2 d0 clk0 setz q zq nzq dffm
Anor1 [q zq] lsraw g_nor
.model bufh d_buffer(rise_delay=15n fall_delay=1n)
Abh q hsd bufh
Abl lsraw lsd bufh
.model dacm dac_bridge(out_low=0 out_high=1 t_rise=2n t_fall=2n)
Adh [hsd] [hsa] dacm
Adl [lsd] [lsa] dacm
Adq [q] [qa] dacm
Adn [nq] [nqa] dacm
* on-time timer: I = kc*Vin while HS commanded on  -> tON = Rk/(2.5*Vin) us
Bct 0 ct I={{kc*v(vin)*v(qa)}}
Cct ct 0 {{Ct}}
.model SDIS SW(Vt=0.5 Vh=0.05 Ron=1.4k Roff=1e12)
Sdis ct 0 nqa 0 SDIS
.options reltol=3m abstol=1n vntol=1u method=trap
.ic v(vout)=0
.tran 5n {{Tstop}} 0 20n
.control
set wr_singlescale
set wr_vecnames
option numdgt=7
run
wrdata {out} v(vout) i(Vsl) v(qa) v(sw) v(fb) v(vref) v(vin)
quit
.endc
.end
"""

def main(outdir):
    cases = []
    for vin in (39, 48, 54.6):
        for il in (0.005, 0.05):
            cases.append((f"v{vin}_i{int(il*1000)}mA", vin, il, 44e-6, 0.75, "7m"))
    # derated Cout (assumption: 50 % of 2x22uF at 5 V bias)
    for il in (0.005, 0.05):
        cases.append((f"v54.6_i{int(il*1000)}mA_coutderated", 54.6, il, 22e-6, 0.75, "7m"))
    # CCM validation of the model (frequency expected ~202 kHz)
    for vin in (39, 48, 54.6):
        cases.append((f"v{vin}_i300mA_ccm", vin, 0.3, 44e-6, 0.75, "5m"))
    # current-limit minimum, startup stress
    cases.append(("v54.6_i50mA_ilim063", 54.6, 0.05, 44e-6, 0.63, "7m"))
    for name, vin, il, co, ilim, ts in cases:
        net = TPL.format(name=name, vin=vin, iload=il, cout=co, ilim=ilim,
                         tstop=ts, rload=f"{4.99/il:.4f}",
                         out=os.path.join(outdir, name + ".dat"))
        open(os.path.join(outdir, name + ".cir"), "w").write(net)
        print(name)

if __name__ == "__main__":
    main(sys.argv[1])
