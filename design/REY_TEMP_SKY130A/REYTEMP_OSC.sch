v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {REYTEMP_OSC: two halves that reset each other. The current IT goes to the capacitor of the one that is not in reset} -1450 -820 0 0 0.5 0.5 {}
C {devices/ipin.sym} -1400 -740 0 0 {name=p0 lab=IT}
C {devices/ipin.sym} -1240 -740 0 0 {name=p1 lab=IBC[1:0]}
C {devices/ipin.sym} -1080 -740 0 0 {name=p2 lab=VC}
C {devices/ipin.sym} -920 -740 0 0 {name=p3 lab=PWRUP_1V8}
C {devices/ipin.sym} -760 -740 0 0 {name=p4 lab=PWRUP_N_1V8}
C {devices/ipin.sym} -600 -740 0 0 {name=p5 lab=VDD_1V8}
C {devices/ipin.sym} -440 -740 0 0 {name=p6 lab=VSS}
C {devices/opin.sym} -280 -740 0 0 {name=p7 lab=OSC}
C {REY_TEMP_SKY130A/REYTEMP_CMP.sym} -1100 -460 0 0 {name=xcmp_a0}
C {devices/lab_pin.sym} -1250 -590 0 0 {name=l1 sig_type=std_logic lab=RST_B}
C {devices/lab_pin.sym} -950 -630 2 0 {name=l2 sig_type=std_logic lab=RST_A}
C {devices/lab_pin.sym} -1250 -570 0 0 {name=l3 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -950 -610 2 0 {name=l4 sig_type=std_logic lab=OSC}
C {devices/lab_pin.sym} -1250 -550 0 0 {name=l5 sig_type=std_logic lab=IBC[1]}
C {devices/lab_pin.sym} -1250 -490 0 0 {name=l6 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1250 -470 0 0 {name=l7 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -1250 -530 0 0 {name=l8 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} -1250 -510 0 0 {name=l9 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -1250 -630 0 0 {name=l10 sig_type=std_logic lab=VC}
C {devices/lab_pin.sym} -1250 -610 0 0 {name=l11 sig_type=std_logic lab=IT}
C {REY_TEMP_SKY130A/REYTEMP_CMP.sym} -500 -460 0 0 {name=xcmp_b0}
C {devices/lab_pin.sym} -650 -590 0 0 {name=l12 sig_type=std_logic lab=RST_A}
C {devices/lab_pin.sym} -350 -630 2 0 {name=l13 sig_type=std_logic lab=RST_B}
C {devices/lab_pin.sym} -650 -570 0 0 {name=l14 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -350 -610 2 0 {name=l15 sig_type=std_logic lab=OSC_N}
C {devices/lab_pin.sym} -650 -550 0 0 {name=l16 sig_type=std_logic lab=IBC[0]}
C {devices/lab_pin.sym} -650 -490 0 0 {name=l17 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -650 -470 0 0 {name=l18 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -650 -530 0 0 {name=l19 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} -650 -510 0 0 {name=l20 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -650 -630 0 0 {name=l21 sig_type=std_logic lab=VC}
C {devices/lab_pin.sym} -650 -610 0 0 {name=l22 sig_type=std_logic lab=IT}
P 4 5 -1490 -860 30 -860 30 -230 -1490 -230 -1490 -860 {dash=4}
