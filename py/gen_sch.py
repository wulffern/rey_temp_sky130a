#!/usr/bin/env python3
"""Draw the REY_TEMP schematics.

Every size of the design is one of the constants below. Run from anywhere:

    python3 py/gen_sch.py

It writes the .sch and .sym of all the REYTEMP_* cells and of REY_TEMP in
design/REY_TEMP_SKY130A. Instance names end in a number, and what stands in
front of it is the group cicpy places the device in.
"""
import logging
import os
from pathlib import Path

import click
from cicpy.eda.schgen import Sheet, bus, RIGHT, LEFT
from tikzsch import Device, Figure

log = logging.getLogger("gen_sch")

LIB = "REY_TEMP_SKY130A"
DESIGN = Path(__file__).resolve().parent.parent / "design"
TIKZ = DESIGN.parent / "tikz"
PDK = Path(os.environ["PDK_ROOT"]) / "sky130A/libs.tech/xschem"
SEARCH = [str(DESIGN), str(PDK)]

#- Resistor units (REYATR_RES_36C2F0, 15.3 kohm)
NR1 = 6         # Delta V stands over these when SEL_REF is low
NR2 = 18        # added below R1 when SEL_REF is high, V_C stands over R1 + R2
#- Capacitor units (REYATR_CAPX1, 48 fF)
NC_LPI = 11     # compensation of the bandgap loop, and
NC_VO = 5       # these, which are in the amplifier
NC_VCP = 3      # cascode bias
NC_VD2 = 24     # keeps the loop stable when SEL_REF is high, above the resistors,
NC_VD2B = 9     # and above the bipolars
NRZ = 2         # in series with NC_LPI: a zero above the unity gain frequency
NC_OSC = 5      # timing capacitor, one for each half period
#- Transistors
NMIR = 8        # mirror ratio, and number of bipolars in Q2
NIN = 2         # units on each side of the OTA input pair. Its gate capacitance is
                # on VR1, after the 92 kohm of R1, and takes phase from the loop

A, T = "REY_ATR_SKY130A/REYATR_", "REY_TR_SKY130A/REYTR_"
VDD, VSS = "VDD_1V8", "VSS"


def pch(s, size, name, x, y, g, src, d, n=1, lvt=False):
    s.inst(f"{A}{'LVT_' if lvt else ''}PCH_{size}.sym", bus(name, n), x, y,
           G=g, S=src, D=d, B=VDD)


def nch(s, size, name, x, y, g, d, src=VSS, n=1, lvt=False):
    s.inst(f"{A}{'LVT_' if lvt else ''}NCH_{size}.sym", bus(name, n), x, y, G=g, D=d, S=src, B=VSS)


def cap(s, name, x, y, a, b, n):
    """a is the lower plate: a supply, so that it shields the net on b from
    the wires below."""
    s.inst(A + "CAPX1.sym", bus(name, n), x, y, A=a, B=b)


def string(s, name, x, y, top, bot, mid, n):
    """n resistor units in series from top to bot, drawn as one bus."""
    m = f"{mid}[{n - 1}:1]" if n > 2 else f"{mid}[1]"
    s.inst(A + "RES_36C2F0.sym", bus(name, n), x, y, B=VSS,
           P=f"{top},{m}", N=f"{m},{bot}")


def gate(s, cell, name, x, y, **pins):
    s.inst(f"{T}{cell}_CV.sym", name, x, y, AVDD=VDD, AVSS=VSS,
           sides={"AVDD": RIGHT, "AVSS": RIGHT}, **pins)


def taps(s, name, x, y, n):
    """Tap cells below the capacitors, between the nmos and the pmos: a
    transistor of each kind that is always off, and contacts to both guard
    rings."""
    s.inst(f"{T}TAPCELLB_CV.sym", bus(name, n), x, y, AVDD=VDD, AVSS=VSS)


def cell(s, sub, name, x, y, **pins):
    s.inst(f"{LIB}/{sub}.sym", name, x, y, **pins)


def switches(s, name, x, y, conns):
    """Switches of one transistor, one for each (a, b, gate). Low threshold,
    since they shall conduct at 0.87 V with a 1.7 V supply at -40 C. A pmos
    beside them would never conduct: the nodes are too far below the supply."""
    for i, (a, b, g) in enumerate(conns):
        nch(s, "2C5F0", f"{name}{i}", x + 240*(i % 2), y + 210*(i//2),
            g, a, b, lvt=True)


OTA = [("VIP", "in"), ("VIN", "in"), ("CHOP", "in"), ("CHOP_N", "in"),
       ("VTAIL", "in"), ("PWRUP_1V8", "in"), ("PWRUP_N_1V8", "in"),
       (VDD, "in"), (VSS, "in"), ("VO", "out"), ("VCP", "out")]


def ota():
    s = Sheet("REYTEMP_OTA", OTA, SEARCH,
              "REYTEMP_OTA: current mirror OTA with choppers. CHOP swaps the "
              "two halves, the polarity from VIP to VO stays")
    P, PL, N = A + "PCH_11C5F0.sym", A + "LVT_PCH_11C5F0.sym", A + "NCH_4C5F0.sym"
    dev = lambda ref, name, n=1, **pins: Device(ref, bus(name, n), pins)
    pair = lambda name, n=1: dev(PL, name, n, B=VDD)
    load = lambda name, n=1: dev(N, name, n, B=VSS)
    fig = Figure(TIKZ / "reytemp_ota.tex", origin=(-600, 220),
                 nets={"V_IP": "VIP", "V_IN": "VIN", "G_A": "GA", "G_B": "GB",
                       "V_TAIL": "VTAIL", "V_O": "VO", "V_CP": "VCP",
                       "V_BP": "VBP"},
                 names={"DA": ("M1", "drain"), "DB": ("M2", "drain"),
                        "OA": ("M5", "drain"), "OB": ("M6", "drain"),
                        "D3": ("M11", "drain")})
    fig.draw(s, {
        "M1": pair("xp_in_a", NIN), "M2": pair("xp_in_b", NIN),
        "M3": load("xn_mir_a", 4), "M4": load("xn_mir_b", 4),
        "M5": load("xn_out1"), "M6": load("xn_out2"),
        "M7": dev(P, "xp_out1", B=VDD), "M8": dev(P, "xp_out2", B=VDD),
        "M9": pair("xp_in_c1"), "M10": pair("xp_in_c2"),
        "M11": load("xn_cbd1"), "M12": load("xn_cb", 3),
        "M13": dev(A + "PCH_4C1F2.sym", "xp_cb", 6, B=VDD,
                   S=VDD + ",CB[1:5]", D="CB[1:5],VCP"),
        "$5C$": dev(A + "CAPX1.sym", "xc_vo", NC_VO),
        "$3C$": dev(A + "CAPX1.sym", "xc_vcp", NC_VCP)})
    fig.box(s, (-9, 2.4), (-7.4, 4), "xn_chi")
    fig.box(s, (8.6, 5), (10.2, 6.6), "xn_cho")

    y = 640
    s.text("What the figure leaves out", -1400, y - 130, 0.5)
    part = lambda x, t: s.text(t, x, y - 60)
    x = -1400
    part(x, "Input chopper")
    switches(s, "xn_chi", x + 60, y + 90, [
        ("VIN", "GA", "CHOP_N"), ("VIP", "GB", "CHOP_N"),
        ("VIP", "GA", "CHOP"), ("VIN", "GB", "CHOP")])
    x += 560
    part(x, "Output chopper")
    switches(s, "xn_cho", x + 60, y + 90, [
        ("OA", "VBP", "CHOP_N"), ("OB", "VO", "CHOP_N"),
        ("OA", "VO", "CHOP"), ("OB", "VBP", "CHOP")])
    x += 560
    part(x, "Power down")
    for k, d in enumerate(("DA", "DB", "D3", "VIN", "VIP")):
        nch(s, "4C5F0", f"xn_off{k + 1}", x + 60 + 270*(k % 3), y + 90 + 190*(k//3),
            "PWRUP_N_1V8", d)
    for k, d in enumerate(("VBP", "VO", "VCP")):
        pch(s, "11C5F0", f"xp_pwr{k + 2}", x + 60 + 270*k, y + 500, "PWRUP_1V8",
            VDD, d)
    x += 900
    part(x, "Always off: a drain on the gates of the pair")
    pch(s, "2C5F0", "xp_tie1", x + 60, y + 90, VDD, VDD, "GA")
    pch(s, "2C5F0", "xp_tie2", x + 300, y + 90, VDD, VDD, "GB")
    x += 760
    part(x, "Fill and taps, for the layout")
    nch(s, "4C5F0", "xfill_n2b_0", x + 60, y + 90, VSS, VSS)
    pch(s, "11C5F0", "xfill_p_d", x + 300, y + 90, VDD, VDD, VDD, 5)
    for k, h in enumerate("ab"):
        pch(s, "11C5F0", f"xfill_pair_{h}", x + 540 + 240*k, y + 90, VDD, VDD, VDD,
            4 - NIN, True)
    taps(s, "xtap_a", x + 60, y + 320, 17)
    taps(s, "xtap_b", x + 300, y + 320, 17)
    return s


def pnp():
    s = Sheet("REYTEMP_PNP", [("E", "inout"), ("B", "in"), (VSS, "in")], SEARCH,
              "REYTEMP_PNP: one bipolar on the 8 um grid")
    s.inst("sky130_fd_pr/pnp_05v5.sym", "Q1", -1250, -500,
           "model=pnp_05v5_W3p40L3p40 spiceprefix=X m=1",
           emitter="E", base="B", collector=VSS)
    return s


def tappd():
    s = Sheet("REYTEMP_TAPPD", [("D", "inout"), ("G", "in"), (VDD, "in"),
                                (VSS, "in")], SEARCH,
              "REYTEMP_TAPPD: a tap cell with its nmos in use, to pull D down")
    s.inst(T + "NCHDL.sym", "xn0", -1200, -500, D="D", G="G", S=VSS, B=VSS)
    s.inst(T + "PCHDL.sym", "xp0", -900, -500, D=VDD, G=VDD, S=VDD, B=VDD)
    return s


def bip():
    s = Sheet("REYTEMP_BIP", [("VD1", "inout"), ("VD2", "inout"),
                              ("VB2", "in"), (VSS, "in")], SEARCH,
              "REYTEMP_BIP: Q1, and Q2 which is eight of them")
    cell(s, "REYTEMP_PNP", "xq1", -1250, -500, E="VD1", B=VSS, VSS=VSS)
    cell(s, "REYTEMP_PNP", bus("xq2", NMIR), -850, -500, E="VD2", B="VB2",
         VSS=VSS)
    s.text("VB2 at VDD turns Q2 off", -1400, -300, 0.3)
    return s


BIAS = [("PWRUP_1V8", "in"), ("PWRUP_N_1V8", "in"), ("SEL", "in"),
        ("SEL_N", "in"), ("CHOP", "in"), ("CHOP_N", "in"), ("SWAP", "in"),
        ("SWAP_N", "in"), (VDD, "in"), (VSS, "in"), ("LPI", "in"),
        ("IT", "out"), ("IBC[1:0]", "out"), ("VC", "out"), ("LPO", "out")]


def bias():
    s = Sheet("REYTEMP_BIAS", BIAS, SEARCH,
              "REYTEMP_BIAS: the loop makes VR1 = VC. SEL low: I = Delta V / R1. "
              "SEL high: I = VC / (R1 + R2)")
    y = -560
    x = -1250
    s.text("Current mirror. SWAP trades the places of xp_src_m0 and "
           "xp_src_m1", x - 60, y - 150)
    pch(s, "4C5F0", "xp_src_a", x, y, "LPI", VDD, "SA", NMIR)
    pch(s, "4C1F2", "xp_cas_a", x, y + 210, "VCP", "SA", "VC", NMIR)
    for i, d in enumerate(("I0", "I1")):
        pch(s, "4C5F0", f"xp_src_m{i}", x + 220 + 200*i, y, "LPI", VDD, f"SB{i}")
        pch(s, "4C1F2", f"xp_cas_m{i}", x + 220 + 200*i, y + 210, "VCP",
            f"SB{i}", d)
    pch(s, "4C5F0", "xp_src_c", x + 660, y, "LPI", VDD, "SC[1:0]", 2)
    pch(s, "4C1F2", "xp_cas_c", x + 660, y + 210, "VCP", "SC[1:0]",
        "IBC[1:0]", 2)
    s.text("Bipolars and resistors", x - 60, y + 330)
    cell(s, "REYTEMP_BIP", "xq0", x + 160, y + 470, VD1="VC", VD2="VD2",
         VB2="VB2", VSS=VSS)
    string(s, "xr_one", x + 520, y + 430, "VR1", "VD2", "RA", NR1)
    string(s, "xr_two", x + 520, y + 560, "VD2", "RB0", "RB", NR2)
    string(s, "xr_z", x + 520, y + 690, "LPI", "LPZ", "RZ", NRZ)
    nch(s, "4C5F0", "xn_su0", x + 900, y + 430, "VR1", "VR1", "VD2")
    x = -200
    s.text("Amplifier", x - 60, y - 150)
    cell(s, "REYTEMP_OTA", "xota0", x + 200, y + 110, VIP="VR1", VIN="VC",
         CHOP="CHOP", CHOP_N="CHOP_N", PWRUP_1V8="PWRUP_1V8",
         PWRUP_N_1V8="PWRUP_N_1V8", VTAIL="VTAIL", VO="LPO", VCP="VCP",
         **{VDD: VDD, VSS: VSS})
    x = 420
    s.text("Selects the current: no switch stands in the way of Delta V",
           x - 60, y - 150)
    nch(s, "11C5F0", "xn_sel1", x, y, "SEL_N", "VB2")
    pch(s, "2C5F0", "xp_sel1", x + 260, y, "SEL_N", VDD, "VB2")
    nch(s, "11C5F0", "xn_sel2", x + 520, y, "SEL", "RB0")
    s.text("Swap", x + 940, y - 150)
    switches(s, "xn_swp", x + 1000, y, [
        ("I0", "VR1", "SWAP_N"), ("I1", "IT", "SWAP_N"),
        ("I0", "IT", "SWAP"), ("I1", "VR1", "SWAP")])
    s.text("Tail of the amplifier", x + 940, y + 400)
    pch(s, "11C5F0", "xp_tail0", x + 1000, y + 540, "PWRUP_N_1V8", VDD, "VDS")
    string(s, "xr_tail", x + 1300, y + 540, "VDS", "VTAIL", "RT", 2)
    s.text("Startup", x - 60, y + 130)
    pch(s, "2C5F0", "xp_su1", x, y + 270, "VSU", "VDS", "VSU")
    pch(s, "2C5F0", "xp_su2", x + 260, y + 270, "VC", "VSU", "VC")
    s.text("Always off: a drain on the gates of the mirror, and fill",
           x + 1700, y - 150)
    pch(s, "2C5F0", "xp_tie1", x + 1760, y, VDD, VDD, "LPI")
    pch(s, "2C5F0", "xp_tie2", x + 2000, y, VDD, VDD, "LPI")
    for i, c in enumerate(("cas1", "cas2")):
        pch(s, "4C1F2", f"xfill_{c}_0", x + 1760 + 240*i, y + 250, VDD, VDD, VDD)
    pch(s, "2C5F0", "xfill_start", x + 2240, y + 250, VDD, VDD, VDD, 3)
    s.text("Compensation", x - 60, y + 400)
    #- the first ones are above the resistors
    cap(s, "xc_lpa", x + 40, y + 540, VDD, "LPZ", 8)
    cap(s, "xc_lpb", x + 40, y + 700, VDD, "LPZ", NC_LPI - 8)
    taps(s, "xtap_c", x + 600, y + 700, 16)
    cell(s, "REYTEMP_TAPPD", "xtap_vsu", x + 860, y + 700, D="VSU",
         G="PWRUP_N_1V8", **{VDD: VDD, VSS: VSS})
    cap(s, "xc_vdt", x + 300, y + 540, VSS, "VD2", NC_VD2)
    cap(s, "xc_vdb", x + 300, y + 860, VSS, "VD2", NC_VD2B)
    return s


CMP = [("VC", "in"), ("IT", "inout"), ("RST", "in"), ("START", "in"),
       ("IBC", "in"),
       ("PWRUP_1V8", "in"),
       ("PWRUP_N_1V8", "in"), (VDD, "in"), (VSS, "in"), ("RST_N", "out"),
       ("Q", "out")]


def cmp():
    s = Sheet("REYTEMP_CMP", CMP, SEARCH,
              "REYTEMP_CMP: half of the oscillator. IT charges the capacitor on VT "
              "while RST is low. When VT reaches VC, RST_N goes low")
    y = -560
    x = -1300
    s.text("Capacitor, switch and reset", x - 60, y - 150)
    cap(s, "xc_osc", x + 40, y + 60, VSS, "VT", NC_OSC)
    nch(s, "2C5F0", "xn_rst1", x + 260, y, "RST", "VT")
    nch(s, "2C5F0", "xn_rst2", x + 260, y + 210, "PWRUP_N_1V8", "VT")
    nch(s, "2C5F0", "xn_steer1", x, y + 420, "RST_N", "IT", "VT", lvt=True)
    s.text("Taps below the capacitor", x - 60, y + 560)
    taps(s, "xtap_side", x + 40, y + 660, 7)
    x = -700
    s.text("Bias", x - 60, y - 150)
    pch(s, "2C5F0", "xp_tail1", x, y, "VBP", VDD, "VBP")
    pch(s, "2C5F0", "xp_off1", x + 260, y, "PWRUP_1V8", VDD, "VBP")
    nch(s, "2C5F0", "xn_bias1", x, y + 210, "IBC", "IBC")
    nch(s, "2C5F0", "xn_bias_m", x + 260, y + 210, "IBC", "VBP", n=4)
    nch(s, "2C5F0", "xn_off1", x, y + 420, "PWRUP_N_1V8", "IBC")
    nch(s, "2C5F0", "xn_off4", x + 260, y + 420, "PWRUP_N_1V8", "VO1")
    x = -100
    s.text("Differential pair", x - 60, y - 150)
    pch(s, "2C5F0", "xp_tail_m", x + 130, y, "VBP", VDD, "VS", 3)
    pch(s, "8C5F0", "xp_in1", x, y + 210, "VC", "VS", "VN", 1, True)
    pch(s, "8C5F0", "xp_in2", x + 260, y + 210, "VT", "VS", "VO1", 1, True)
    nch(s, "2C5F0", "xn_load1", x, y + 420, "VN", "VN")
    nch(s, "2C5F0", "xn_load2", x + 260, y + 420, "VN", "VO1")
    nch(s, "2C5F0", "xn_off2", x, y + 630, "PWRUP_N_1V8", "VN")
    x = 500
    s.text("Second stage", x - 60, y - 150)
    pch(s, "2C5F0", "xp_tail2", x, y, "VBP", VDD, "CMPO")
    nch(s, "2C1F2", "xn_gain1", x, y + 210, "VO1", "CMPO")
    nch(s, "2C5F0", "xn_off3", x + 260, y + 210, "PWRUP_N_1V8", "CMPO")
    s.text("Its half of the latch. START high sets RST_N low", x - 60, y + 330)
    gate(s, "ORX1", "xlogic0", x, y + 450, A="CMPO", B="START", Y="SET")
    gate(s, "NRX1", "xlogic1", x + 240, y + 450, A="SET", B="RST", Y="RST_N")
    gate(s, "BFX1", "xlogic2", x + 480, y + 450, A="RST", Y="Q")
    return s


def osc():
    s = Sheet("REYTEMP_OSC",
              [("IT", "in"), ("IBC[1:0]", "in"), ("VC", "in"),
               ("PWRUP_1V8", "in"), ("PWRUP_N_1V8", "in"), (VDD, "in"),
               (VSS, "in"), ("OSC", "out")], SEARCH,
              "REYTEMP_OSC: two halves that reset each other. The current IT "
              "goes to the capacitor of the one that is not in reset")
    y = -460
    p = {VDD: VDD, VSS: VSS, "PWRUP_1V8": "PWRUP_1V8",
         "PWRUP_N_1V8": "PWRUP_N_1V8", "VC": "VC", "IT": "IT"}
    cell(s, "REYTEMP_CMP", "xcmp_a0", -1100, y, RST="RST_B", RST_N="RST_A",
         START=VSS, Q="OSC", IBC="IBC[1]", **p)
    cell(s, "REYTEMP_CMP", "xcmp_b0", -500, y, RST="RST_A", RST_N="RST_B",
         START="PWRUP_N_1V8", Q="OSC_N", IBC="IBC[0]", **p)
    return s


def sd():
    #- xda, xdb and xdc are the columns of the layout, from the bottom up
    s = Sheet("REYTEMP_SD",
              [("OSC", "in"), ("CK_1V8", "in"), ("SD_1V8", "in"), (VDD, "in"),
               (VSS, "in"), ("OSC_TEMP_1V8", "out"), ("BS_1V8", "out")],
              SEARCH,
              "REYTEMP_SD: samples the phase of the oscillator, and puts out "
              "the difference from the last sample")
    y = -480
    gate(s, "ANX1", "xdc0", -1300, y, A="CK_1V8", B="SD_1V8", Y="CK")
    gate(s, "IVX1", "xdc1", -1300, y + 200, A="SD_1V8", Y="SD_N")
    gate(s, "ANX2", "xdc2", -1000, y + 200, A="OSC", B="SD_N",
         Y="OSC_TEMP_1V8")
    s.text("SD high: the clock runs and OSC_TEMP is quiet. SD low: the "
           "sampler is off", -1400, y + 300, 0.3)
    x = -900
    for i, (d, q) in enumerate([("OSC", "Q1"), ("Q1", "Q2"), ("Q2", "Q3")]):
        gate(s, "DFQNX1", ("xda0", "xda1", "xdb1")[i], x + 260*i, y, D=d, CK="CK", Q=q)
    gate(s, "EOX1", "xdc3", x + 780, y, A="Q2", B="Q3", Y="DQ")
    gate(s, "DFQNX1", "xdb0", x + 1080, y, D="DQ", CK="CK", Q="Q4")
    gate(s, "BFX1", "xdc4", x + 1340, y, A="Q4", Y="BS_1V8")
    return s


def top():
    s = Sheet("REY_TEMP",
              [("PWRUP_1V8", "in"), ("SEL_REF_1V8", "in"), ("CHOP_1V8", "in"),
               ("SWAP_1V8", "in"), ("SD_1V8", "in"), ("CK_1V8", "in"), (VDD, "in"), (VSS, "in"),
               ("OSC_TEMP_1V8", "out"), ("BS_1V8", "out")], SEARCH,
              "REY_TEMP: temperature to frequency, and frequency to bitstream")
    y = -520
    for i, (a, n) in enumerate([("PWRUP_1V8", "PWRUP"), ("SEL_REF_1V8", "SEL"),
                                ("CHOP_1V8", "CHOP"),
                                ("SWAP_1V8", "SWAP")]):
        gate(s, "IVX1", f"xinv{chr(97 + i//2)}{2*(i % 2)}", -1320, y + 150*i, A=a, Y=n + "_N")
        gate(s, "IVX1", f"xinv{chr(97 + i//2)}{2*(i % 2) + 1}", -1000, y + 150*i, A=n + "_N", Y=n + "_B")
    p = {VDD: VDD, VSS: VSS}
    cell(s, "REYTEMP_BIAS", "xbias0", -500, y + 130, PWRUP_1V8="PWRUP_B",
         PWRUP_N_1V8="PWRUP_N", SEL="SEL_B", SEL_N="SEL_N", CHOP="CHOP_B",
         CHOP_N="CHOP_N", SWAP="SWAP_B", SWAP_N="SWAP_N", LPI="LPI",
         LPO="LPI", VC="VC", IT="IT", **{"IBC[1:0]": "IBC[1:0]"}, **p)
    cell(s, "REYTEMP_OSC", "xosc0", 50, y + 130, PWRUP_1V8="PWRUP_B",
         PWRUP_N_1V8="PWRUP_N", VC="VC", OSC="OSC", IT="IT",
         **{"IBC[1:0]": "IBC[1:0]"}, **p)
    cell(s, "REYTEMP_SD", "xsd0", 600, y + 130, OSC="OSC", CK_1V8="CK_1V8",
         SD_1V8="SD_1V8", OSC_TEMP_1V8="OSC_TEMP_1V8", BS_1V8="BS_1V8", **p)
    return s


#- in the order of rtl/REYTEMP_CTRL.pnl.v, since a netlist goes by position
CTRL = [("auto_i", "in"), ("bs", "in"), ("busy", "out"), ("chop", "out"),
        ("chop_i", "in"), ("clk", "in"), ("done", "out"), ("long_i", "in"),
        ("pwrup", "out"), ("pwrup_i", "in"), ("rst_n", "in"), ("sd", "out"),
        ("sd_i", "in"), ("start_i", "in"), ("swap", "out"), ("swap_i", "in"),
        ("VPWR", "in"), ("VGND", "in"), ("data[7:0]", "out"),
        ("mon[3:0]", "out"), ("oe[7:0]", "out")]


def ctrl(out):
    """The symbol of REYTEMP_CTRL, which has no schematic but Verilog."""
    Sheet("REYTEMP_CTRL", CTRL, SEARCH, "").write(out)
    (Path(out) / "REYTEMP_CTRL.sch").unlink()
    sym = Path(out) / "REYTEMP_CTRL.sym"
    pins = " ".join("@@" + name for name, _ in CTRL)
    sym.write_text(sym.read_text()
                   .replace("type=subcircuit", "type=primitive")
                   .replace("@pinlist @symname", f"{pins} @symname"))


def tt():
    c = "tt_um_rey_temp_analogicus"
    s = Sheet(c, [("uio_oe[7:0]", "out"), ("VDPWR", "in"), ("VGND", "in"),
                  ("ui_in[7:0]", "in"), ("uio_in[7:0]", "in"), ("ena", "in"),
                  ("rst_n", "in"), ("clk", "in"), ("uo_out[7:0]", "out"),
                  ("uio_out[7:0]", "out")], SEARCH,
              f"{c}: REY_TEMP and its control in a Tiny Tapeout tile")
    cell(s, "REYTEMP_CTRL", "x2", -1100, -300, VPWR="VDPWR", VGND="VGND",
         pwrup_i="ui_in[0]", chop_i="ui_in[2]", swap_i="ui_in[3]",
         sd_i="ui_in[4]", auto_i="ui_in[5]", start_i="ui_in[6]",
         long_i="ui_in[7]", clk="clk", rst_n="rst_n", bs="uo_out[1]",
         busy="uo_out[2]", done="uo_out[3]", pwrup="PWRUP", chop="CHOP",
         swap="SWAP", sd="SD", **{"mon[3:0]": "uo_out[7:4]",
                                  "data[7:0]": "uio_out[7:0]",
                                  "oe[7:0]": "uio_oe[7:0]"})
    cell(s, "REY_TEMP", "x1", -400, -300, **{VDD: "VDPWR", VSS: "VGND"},
         PWRUP_1V8="PWRUP", SEL_REF_1V8="ui_in[1]", CHOP_1V8="CHOP",
         SWAP_1V8="SWAP", SD_1V8="SD", CK_1V8="clk",
         OSC_TEMP_1V8="uo_out[0]", BS_1V8="uo_out[1]")
    s.text("Antenna diode. The other inputs have theirs in REYTEMP_CTRL",
           -1400, 80)
    s.inst("sky130_fd_pr/diode.sym", "D0", -1300, 210,
           "model=diode_pw2nd_05v5 area=2.025e11 perim=1.8e6 spiceprefix=X",
           d0="VGND", d1="ui_in[1]")
    return s


@click.command()
def main():
    """Write all the schematics and symbols."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    out = DESIGN / LIB
    #- the bottom cells first: a sheet reads the symbols of its children
    for f in (ota, pnp, bip, tappd, bias, cmp, osc, sd, top):
        f().write(str(out))
    ctrl(str(out))
    tt().write(str(out), symbol=False)


if __name__ == "__main__":
    main()
