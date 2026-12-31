v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {REYTEMP_TG: transmission gate, A to B when C is high} -1450 -820 0 0 0.5 0.5 {}
C {devices/iopin.sym} -1400 -740 0 0 {name=p0 lab=A}
C {devices/ipin.sym} -1240 -740 0 0 {name=p1 lab=C}
C {devices/ipin.sym} -1080 -740 0 0 {name=p2 lab=CN}
C {devices/ipin.sym} -920 -740 0 0 {name=p3 lab=VDD_1V8}
C {devices/ipin.sym} -760 -740 0 0 {name=p4 lab=VSS}
C {devices/opin.sym} -600 -740 0 0 {name=p5 lab=B}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} -1300 -500 0 0 {name=xn_sw0}
C {devices/lab_pin.sym} -1300 -500 0 0 {name=l1 sig_type=std_logic lab=C}
C {devices/lab_pin.sym} -1260 -530 1 0 {name=l2 sig_type=std_logic lab=A}
C {devices/lab_pin.sym} -1260 -470 3 0 {name=l3 sig_type=std_logic lab=B}
C {devices/lab_pin.sym} -1260 -500 2 0 {name=l4 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} -1050 -500 0 0 {name=xp_sw0}
C {devices/lab_pin.sym} -1050 -500 0 0 {name=l5 sig_type=std_logic lab=CN}
C {devices/lab_pin.sym} -1010 -530 1 0 {name=l6 sig_type=std_logic lab=B}
C {devices/lab_pin.sym} -1010 -470 3 0 {name=l7 sig_type=std_logic lab=A}
C {devices/lab_pin.sym} -1010 -500 2 0 {name=l8 sig_type=std_logic lab=VDD_1V8}
T {Long gates: the leakage of a short one is seen on the bandgap nodes at 125 C} -1400 -400 0 0 0.3 0.3 {}
P 4 5 -1490 -860 -530 -860 -530 -340 -1490 -340 -1490 -860 {dash=4}
