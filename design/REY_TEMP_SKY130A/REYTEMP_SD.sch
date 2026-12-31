v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {REYTEMP_SD: samples the phase of the oscillator, and puts out the difference from the last sample} -1450 -820 0 0 0.5 0.5 {}
C {devices/ipin.sym} -1400 -740 0 0 {name=p0 lab=OSC}
C {devices/ipin.sym} -1240 -740 0 0 {name=p1 lab=CK_1V8}
C {devices/ipin.sym} -1080 -740 0 0 {name=p2 lab=SD_1V8}
C {devices/ipin.sym} -920 -740 0 0 {name=p3 lab=VDD_1V8}
C {devices/ipin.sym} -760 -740 0 0 {name=p4 lab=VSS}
C {devices/opin.sym} -600 -740 0 0 {name=p5 lab=OSC_TEMP_1V8}
C {devices/opin.sym} -430 -740 0 0 {name=p6 lab=BS_1V8}
C {REY_TR_SKY130A/REYTR_ANX1_CV.sym} -1300 -480 0 0 {name=xd_and0}
C {devices/lab_pin.sym} -1260 -530 2 0 {name=l1 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1260 -450 2 0 {name=l2 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -1300 -500 0 0 {name=l3 sig_type=std_logic lab=CK_1V8}
C {devices/lab_pin.sym} -1300 -480 0 0 {name=l4 sig_type=std_logic lab=SD_1V8}
C {devices/lab_pin.sym} -1210 -490 2 0 {name=l5 sig_type=std_logic lab=CK}
C {REY_TR_SKY130A/REYTR_IVX1_CV.sym} -1300 -280 0 0 {name=xd_inv0}
C {devices/lab_pin.sym} -1260 -320 2 0 {name=l6 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1260 -240 2 0 {name=l7 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -1300 -280 0 0 {name=l8 sig_type=std_logic lab=SD_1V8}
C {devices/lab_pin.sym} -1220 -280 2 0 {name=l9 sig_type=std_logic lab=SD_N}
C {REY_TR_SKY130A/REYTR_ANX2_CV.sym} -1000 -280 0 0 {name=xd_and1}
C {devices/lab_pin.sym} -960 -330 2 0 {name=l10 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -960 -250 2 0 {name=l11 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -1000 -300 0 0 {name=l12 sig_type=std_logic lab=OSC}
C {devices/lab_pin.sym} -1000 -280 0 0 {name=l13 sig_type=std_logic lab=SD_N}
C {devices/lab_pin.sym} -910 -290 2 0 {name=l14 sig_type=std_logic lab=OSC_TEMP_1V8}
T {SD high: the clock runs and OSC_TEMP is quiet. SD low: the sampler is off} -1400 -180 0 0 0.3 0.3 {}
C {REY_TR_SKY130A/REYTR_DFQNX1_CV.sym} -900 -480 0 0 {name=xd_ff1}
C {devices/lab_pin.sym} -840 -570 2 0 {name=l15 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -840 -450 2 0 {name=l16 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -900 -540 0 0 {name=l17 sig_type=std_logic lab=OSC}
C {devices/lab_pin.sym} -900 -480 0 0 {name=l18 sig_type=std_logic lab=CK}
C {devices/lab_pin.sym} -800 -540 2 0 {name=l19 sig_type=std_logic lab=Q1}
C {REY_TR_SKY130A/REYTR_DFQNX1_CV.sym} -640 -480 0 0 {name=xd_ff2}
C {devices/lab_pin.sym} -580 -570 2 0 {name=l20 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -580 -450 2 0 {name=l21 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -640 -540 0 0 {name=l22 sig_type=std_logic lab=Q1}
C {devices/lab_pin.sym} -640 -480 0 0 {name=l23 sig_type=std_logic lab=CK}
C {devices/lab_pin.sym} -540 -540 2 0 {name=l24 sig_type=std_logic lab=Q2}
C {REY_TR_SKY130A/REYTR_DFQNX1_CV.sym} -380 -480 0 0 {name=xd_ff3}
C {devices/lab_pin.sym} -320 -570 2 0 {name=l25 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -320 -450 2 0 {name=l26 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -380 -540 0 0 {name=l27 sig_type=std_logic lab=Q2}
C {devices/lab_pin.sym} -380 -480 0 0 {name=l28 sig_type=std_logic lab=CK}
C {devices/lab_pin.sym} -280 -540 2 0 {name=l29 sig_type=std_logic lab=Q3}
C {REY_TR_SKY130A/REYTR_EOX1_CV.sym} -120 -480 0 0 {name=xd_xor0}
C {devices/lab_pin.sym} -140 -420 2 0 {name=l30 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -140 -400 2 0 {name=l31 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -140 -480 0 0 {name=l32 sig_type=std_logic lab=Q2}
C {devices/lab_pin.sym} -140 -460 0 0 {name=l33 sig_type=std_logic lab=Q3}
C {devices/lab_pin.sym} -140 -440 0 0 {name=l34 sig_type=std_logic lab=DQ}
C {REY_TR_SKY130A/REYTR_DFQNX1_CV.sym} 180 -480 0 0 {name=xd_ff4}
C {devices/lab_pin.sym} 240 -570 2 0 {name=l35 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 240 -450 2 0 {name=l36 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 180 -540 0 0 {name=l37 sig_type=std_logic lab=DQ}
C {devices/lab_pin.sym} 180 -480 0 0 {name=l38 sig_type=std_logic lab=CK}
C {devices/lab_pin.sym} 280 -540 2 0 {name=l39 sig_type=std_logic lab=Q4}
C {REY_TR_SKY130A/REYTR_BFX1_CV.sym} 440 -480 0 0 {name=xd_buf0}
C {devices/lab_pin.sym} 480 -520 2 0 {name=l40 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 480 -440 2 0 {name=l41 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 440 -480 0 0 {name=l42 sig_type=std_logic lab=Q4}
C {devices/lab_pin.sym} 520 -480 2 0 {name=l43 sig_type=std_logic lab=BS_1V8}
P 4 5 -1490 -860 630 -860 630 -120 -1490 -120 -1490 -860 {dash=4}
