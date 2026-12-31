v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {REYTEMP_OSC: the latch sends IT to one capacitor while it holds the other at VSS} -1450 -820 0 0 0.5 0.5 {}
C {devices/ipin.sym} -1400 -740 0 0 {name=p0 lab=IT}
C {devices/ipin.sym} -1240 -740 0 0 {name=p1 lab=IBC[1:0]}
C {devices/ipin.sym} -1080 -740 0 0 {name=p2 lab=VC}
C {devices/ipin.sym} -920 -740 0 0 {name=p3 lab=PWRUP_1V8}
C {devices/ipin.sym} -760 -740 0 0 {name=p4 lab=PWRUP_N_1V8}
C {devices/ipin.sym} -600 -740 0 0 {name=p5 lab=VDD_1V8}
C {devices/ipin.sym} -440 -740 0 0 {name=p6 lab=VSS}
C {devices/opin.sym} -280 -740 0 0 {name=p7 lab=OSC}
C {REY_TEMP_SKY130A/REYTEMP_CMP.sym} -1100 -500 0 0 {name=xcmp_a0}
C {devices/lab_pin.sym} -1250 -630 0 0 {name=l1 sig_type=std_logic lab=RST_B}
C {devices/lab_pin.sym} -950 -650 2 0 {name=l2 sig_type=std_logic lab=CMPO_A}
C {devices/lab_pin.sym} -1250 -610 0 0 {name=l3 sig_type=std_logic lab=VTA}
C {devices/lab_pin.sym} -1250 -590 0 0 {name=l4 sig_type=std_logic lab=IBC[1]}
C {devices/lab_pin.sym} -1250 -530 0 0 {name=l5 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1250 -510 0 0 {name=l6 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -1250 -570 0 0 {name=l7 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} -1250 -550 0 0 {name=l8 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -1250 -650 0 0 {name=l9 sig_type=std_logic lab=VC}
C {REY_TEMP_SKY130A/REYTEMP_CMP.sym} -1100 -240 0 0 {name=xcmp_b0}
C {devices/lab_pin.sym} -1250 -370 0 0 {name=l10 sig_type=std_logic lab=RST_A}
C {devices/lab_pin.sym} -950 -390 2 0 {name=l11 sig_type=std_logic lab=CMPO_B}
C {devices/lab_pin.sym} -1250 -350 0 0 {name=l12 sig_type=std_logic lab=VTB}
C {devices/lab_pin.sym} -1250 -330 0 0 {name=l13 sig_type=std_logic lab=IBC[0]}
C {devices/lab_pin.sym} -1250 -270 0 0 {name=l14 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1250 -250 0 0 {name=l15 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -1250 -310 0 0 {name=l16 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} -1250 -290 0 0 {name=l17 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -1250 -390 0 0 {name=l18 sig_type=std_logic lab=VC}
C {REY_TEMP_SKY130A/REYTEMP_TGS.sym} -1100 20 0 0 {name=xt_st0}
C {devices/lab_pin.sym} -1250 -70 0 0 {name=l19 sig_type=std_logic lab=IT}
C {devices/lab_pin.sym} -950 -70 2 0 {name=l20 sig_type=std_logic lab=VTA}
C {devices/lab_pin.sym} -1250 -50 0 0 {name=l21 sig_type=std_logic lab=RST_A}
C {devices/lab_pin.sym} -1250 -30 0 0 {name=l22 sig_type=std_logic lab=RST_B}
C {devices/lab_pin.sym} -1250 -10 0 0 {name=l23 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1250 10 0 0 {name=l24 sig_type=std_logic lab=VSS}
C {REY_TEMP_SKY130A/REYTEMP_TGS.sym} -700 20 0 0 {name=xt_st1}
C {devices/lab_pin.sym} -850 -70 0 0 {name=l25 sig_type=std_logic lab=IT}
C {devices/lab_pin.sym} -550 -70 2 0 {name=l26 sig_type=std_logic lab=VTB}
C {devices/lab_pin.sym} -850 -50 0 0 {name=l27 sig_type=std_logic lab=RST_B}
C {devices/lab_pin.sym} -850 -30 0 0 {name=l28 sig_type=std_logic lab=RST_A}
C {devices/lab_pin.sym} -850 -10 0 0 {name=l29 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -850 10 0 0 {name=l30 sig_type=std_logic lab=VSS}
C {REY_TR_SKY130A/REYTR_BFX1_CV.sym} -700 -500 0 0 {name=xl_buf0}
C {devices/lab_pin.sym} -660 -540 2 0 {name=l31 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -660 -460 2 0 {name=l32 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -700 -500 0 0 {name=l33 sig_type=std_logic lab=CMPO_A}
C {devices/lab_pin.sym} -620 -500 2 0 {name=l34 sig_type=std_logic lab=SA}
C {REY_TR_SKY130A/REYTR_ORX1_CV.sym} -700 -240 0 0 {name=xl_or0}
C {devices/lab_pin.sym} -660 -290 2 0 {name=l35 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -660 -210 2 0 {name=l36 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -700 -260 0 0 {name=l37 sig_type=std_logic lab=CMPO_B}
C {devices/lab_pin.sym} -700 -240 0 0 {name=l38 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -610 -250 2 0 {name=l39 sig_type=std_logic lab=SB}
C {REY_TR_SKY130A/REYTR_NRX1_CV.sym} -400 -500 0 0 {name=xl_nor0}
C {devices/lab_pin.sym} -360 -550 2 0 {name=l40 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -360 -470 2 0 {name=l41 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -400 -520 0 0 {name=l42 sig_type=std_logic lab=RST_B}
C {devices/lab_pin.sym} -400 -500 0 0 {name=l43 sig_type=std_logic lab=SA}
C {devices/lab_pin.sym} -310 -510 2 0 {name=l44 sig_type=std_logic lab=RST_A}
C {REY_TR_SKY130A/REYTR_NRX1_CV.sym} -400 -240 0 0 {name=xl_nor1}
C {devices/lab_pin.sym} -360 -290 2 0 {name=l45 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -360 -210 2 0 {name=l46 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -400 -260 0 0 {name=l47 sig_type=std_logic lab=SB}
C {devices/lab_pin.sym} -400 -240 0 0 {name=l48 sig_type=std_logic lab=RST_A}
C {devices/lab_pin.sym} -310 -250 2 0 {name=l49 sig_type=std_logic lab=RST_B}
C {REY_TR_SKY130A/REYTR_BFX1_CV.sym} -100 -240 0 0 {name=xl_buf1}
C {devices/lab_pin.sym} -60 -280 2 0 {name=l50 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -60 -200 2 0 {name=l51 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -100 -240 0 0 {name=l52 sig_type=std_logic lab=RST_B}
C {devices/lab_pin.sym} -20 -240 2 0 {name=l53 sig_type=std_logic lab=OSC}
P 4 5 -1490 -860 70 -860 70 170 -1490 170 -1490 -860 {dash=4}
