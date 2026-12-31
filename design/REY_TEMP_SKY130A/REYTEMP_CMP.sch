v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {REYTEMP_CMP: half of the oscillator. IT charges the capacitor on VT while RST is low. When VT reaches VC, RST_N goes low} -1450 -820 0 0 0.5 0.5 {}
C {devices/ipin.sym} -1400 -740 0 0 {name=p0 lab=VC}
C {devices/iopin.sym} -1240 -740 0 0 {name=p1 lab=IT}
C {devices/ipin.sym} -1080 -740 0 0 {name=p2 lab=RST}
C {devices/ipin.sym} -920 -740 0 0 {name=p3 lab=START}
C {devices/ipin.sym} -760 -740 0 0 {name=p4 lab=IBC}
C {devices/ipin.sym} -600 -740 0 0 {name=p5 lab=PWRUP_1V8}
C {devices/ipin.sym} -440 -740 0 0 {name=p6 lab=PWRUP_N_1V8}
C {devices/ipin.sym} -280 -740 0 0 {name=p7 lab=VDD_1V8}
C {devices/ipin.sym} -120 -740 0 0 {name=p8 lab=VSS}
C {devices/opin.sym} 40 -740 0 0 {name=p9 lab=RST_N}
C {devices/opin.sym} 200 -740 0 0 {name=p10 lab=Q}
T {Capacitor, switch and reset} -1360 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_CAPX1.sym} -1260 -500 0 0 {name=xc_osc[4:0]}
C {devices/lab_pin.sym} -1260 -560 1 0 {name=l1 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -1260 -490 3 0 {name=l2 sig_type=std_logic lab=VT}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} -1040 -560 0 0 {name=xn_rst1}
C {devices/lab_pin.sym} -1040 -560 0 0 {name=l3 sig_type=std_logic lab=RST}
C {devices/lab_pin.sym} -1000 -590 1 0 {name=l4 sig_type=std_logic lab=VT}
C {devices/lab_pin.sym} -1000 -530 3 0 {name=l5 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -1000 -560 2 0 {name=l6 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} -1040 -350 0 0 {name=xn_rst2}
C {devices/lab_pin.sym} -1040 -350 0 0 {name=l7 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -1000 -380 1 0 {name=l8 sig_type=std_logic lab=VT}
C {devices/lab_pin.sym} -1000 -320 3 0 {name=l9 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -1000 -350 2 0 {name=l10 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -1300 -140 0 0 {name=xn_steer1}
C {devices/lab_pin.sym} -1300 -140 0 0 {name=l11 sig_type=std_logic lab=RST_N}
C {devices/lab_pin.sym} -1260 -170 1 0 {name=l12 sig_type=std_logic lab=IT}
C {devices/lab_pin.sym} -1260 -110 3 0 {name=l13 sig_type=std_logic lab=VT}
C {devices/lab_pin.sym} -1260 -140 2 0 {name=l14 sig_type=std_logic lab=VSS}
T {Taps below the capacitor} -1360 0 0 0 0.4 0.4 {}
C {REY_TR_SKY130A/REYTR_TAPCELLB_CV.sym} -1260 100 0 0 {name=xtap_side[6:0]}
C {devices/lab_pin.sym} -1260 80 1 0 {name=l15 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1260 120 3 0 {name=l16 sig_type=std_logic lab=VSS}
T {Bias} -760 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} -700 -560 0 0 {name=xp_tail1}
C {devices/lab_pin.sym} -700 -560 0 0 {name=l17 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -660 -590 1 0 {name=l18 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -660 -530 3 0 {name=l19 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -660 -560 2 0 {name=l20 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} -440 -560 0 0 {name=xp_off1}
C {devices/lab_pin.sym} -440 -560 0 0 {name=l21 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} -400 -590 1 0 {name=l22 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -400 -530 3 0 {name=l23 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -400 -560 2 0 {name=l24 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} -700 -350 0 0 {name=xn_bias1}
C {devices/lab_pin.sym} -700 -350 0 0 {name=l25 sig_type=std_logic lab=IBC}
C {devices/lab_pin.sym} -660 -380 1 0 {name=l26 sig_type=std_logic lab=IBC}
C {devices/lab_pin.sym} -660 -320 3 0 {name=l27 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -660 -350 2 0 {name=l28 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} -440 -350 0 0 {name=xn_bias_m[3:0]}
C {devices/lab_pin.sym} -440 -350 0 0 {name=l29 sig_type=std_logic lab=IBC}
C {devices/lab_pin.sym} -400 -380 1 0 {name=l30 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -400 -320 3 0 {name=l31 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -400 -350 2 0 {name=l32 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} -700 -140 0 0 {name=xn_off1}
C {devices/lab_pin.sym} -700 -140 0 0 {name=l33 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -660 -170 1 0 {name=l34 sig_type=std_logic lab=IBC}
C {devices/lab_pin.sym} -660 -110 3 0 {name=l35 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -660 -140 2 0 {name=l36 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} -440 -140 0 0 {name=xn_off4}
C {devices/lab_pin.sym} -440 -140 0 0 {name=l37 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -400 -170 1 0 {name=l38 sig_type=std_logic lab=VO1}
C {devices/lab_pin.sym} -400 -110 3 0 {name=l39 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -400 -140 2 0 {name=l40 sig_type=std_logic lab=VSS}
T {Differential pair} -160 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} 30 -560 0 0 {name=xp_tail_m[2:0]}
C {devices/lab_pin.sym} 30 -560 0 0 {name=l41 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} 70 -590 1 0 {name=l42 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 70 -530 3 0 {name=l43 sig_type=std_logic lab=VS}
C {devices/lab_pin.sym} 70 -560 2 0 {name=l44 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_8C5F0.sym} -100 -350 0 0 {name=xp_in1}
C {devices/lab_pin.sym} -100 -350 0 0 {name=l45 sig_type=std_logic lab=VC}
C {devices/lab_pin.sym} -60 -380 1 0 {name=l46 sig_type=std_logic lab=VS}
C {devices/lab_pin.sym} -60 -320 3 0 {name=l47 sig_type=std_logic lab=VN}
C {devices/lab_pin.sym} -60 -350 2 0 {name=l48 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_8C5F0.sym} 160 -350 0 0 {name=xp_in2}
C {devices/lab_pin.sym} 160 -350 0 0 {name=l49 sig_type=std_logic lab=VT}
C {devices/lab_pin.sym} 200 -380 1 0 {name=l50 sig_type=std_logic lab=VS}
C {devices/lab_pin.sym} 200 -320 3 0 {name=l51 sig_type=std_logic lab=VO1}
C {devices/lab_pin.sym} 200 -350 2 0 {name=l52 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} -100 -140 0 0 {name=xn_load1}
C {devices/lab_pin.sym} -100 -140 0 0 {name=l53 sig_type=std_logic lab=VN}
C {devices/lab_pin.sym} -60 -170 1 0 {name=l54 sig_type=std_logic lab=VN}
C {devices/lab_pin.sym} -60 -110 3 0 {name=l55 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -60 -140 2 0 {name=l56 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} 160 -140 0 0 {name=xn_load2}
C {devices/lab_pin.sym} 160 -140 0 0 {name=l57 sig_type=std_logic lab=VN}
C {devices/lab_pin.sym} 200 -170 1 0 {name=l58 sig_type=std_logic lab=VO1}
C {devices/lab_pin.sym} 200 -110 3 0 {name=l59 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 200 -140 2 0 {name=l60 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} -100 70 0 0 {name=xn_off2}
C {devices/lab_pin.sym} -100 70 0 0 {name=l61 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -60 40 1 0 {name=l62 sig_type=std_logic lab=VN}
C {devices/lab_pin.sym} -60 100 3 0 {name=l63 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -60 70 2 0 {name=l64 sig_type=std_logic lab=VSS}
T {Second stage} 440 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} 500 -560 0 0 {name=xp_tail2}
C {devices/lab_pin.sym} 500 -560 0 0 {name=l65 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} 540 -590 1 0 {name=l66 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 540 -530 3 0 {name=l67 sig_type=std_logic lab=CMPO}
C {devices/lab_pin.sym} 540 -560 2 0 {name=l68 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_NCH_2C1F2.sym} 500 -350 0 0 {name=xn_gain1}
C {devices/lab_pin.sym} 500 -350 0 0 {name=l69 sig_type=std_logic lab=VO1}
C {devices/lab_pin.sym} 540 -380 1 0 {name=l70 sig_type=std_logic lab=CMPO}
C {devices/lab_pin.sym} 540 -320 3 0 {name=l71 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 540 -350 2 0 {name=l72 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_2C5F0.sym} 760 -350 0 0 {name=xn_off3}
C {devices/lab_pin.sym} 760 -350 0 0 {name=l73 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 800 -380 1 0 {name=l74 sig_type=std_logic lab=CMPO}
C {devices/lab_pin.sym} 800 -320 3 0 {name=l75 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 800 -350 2 0 {name=l76 sig_type=std_logic lab=VSS}
T {Its half of the latch. START high sets RST_N low} 440 -230 0 0 0.4 0.4 {}
C {REY_TR_SKY130A/REYTR_ORX1_CV.sym} 500 -110 0 0 {name=xlogic0}
C {devices/lab_pin.sym} 540 -160 2 0 {name=l77 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 540 -80 2 0 {name=l78 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 500 -130 0 0 {name=l79 sig_type=std_logic lab=CMPO}
C {devices/lab_pin.sym} 500 -110 0 0 {name=l80 sig_type=std_logic lab=START}
C {devices/lab_pin.sym} 590 -120 2 0 {name=l81 sig_type=std_logic lab=SET}
C {REY_TR_SKY130A/REYTR_NRX1_CV.sym} 740 -110 0 0 {name=xlogic1}
C {devices/lab_pin.sym} 780 -160 2 0 {name=l82 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 780 -80 2 0 {name=l83 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 740 -130 0 0 {name=l84 sig_type=std_logic lab=SET}
C {devices/lab_pin.sym} 740 -110 0 0 {name=l85 sig_type=std_logic lab=RST}
C {devices/lab_pin.sym} 830 -120 2 0 {name=l86 sig_type=std_logic lab=RST_N}
C {REY_TR_SKY130A/REYTR_BFX1_CV.sym} 980 -110 0 0 {name=xlogic2}
C {devices/lab_pin.sym} 1020 -150 2 0 {name=l87 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1020 -70 2 0 {name=l88 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 980 -110 0 0 {name=l89 sig_type=std_logic lab=RST}
C {devices/lab_pin.sym} 1060 -110 2 0 {name=l90 sig_type=std_logic lab=Q}
P 4 5 -1490 -860 1140 -860 1140 210 -1490 210 -1490 -860 {dash=4}
