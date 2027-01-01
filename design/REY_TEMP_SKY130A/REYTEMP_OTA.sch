v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {REYTEMP_OTA: current mirror OTA with choppers. CHOP swaps the two halves, the polarity from VIP to VO stays} -1450 -820 0 0 0.5 0.5 {}
C {devices/ipin.sym} -1400 -740 0 0 {name=p0 lab=VIP}
C {devices/ipin.sym} -1240 -740 0 0 {name=p1 lab=VIN}
C {devices/ipin.sym} -1080 -740 0 0 {name=p2 lab=CHOP}
C {devices/ipin.sym} -920 -740 0 0 {name=p3 lab=CHOP_N}
C {devices/ipin.sym} -760 -740 0 0 {name=p4 lab=VTAIL}
C {devices/ipin.sym} -600 -740 0 0 {name=p5 lab=PWRUP_1V8}
C {devices/ipin.sym} -440 -740 0 0 {name=p6 lab=PWRUP_N_1V8}
C {devices/ipin.sym} -280 -740 0 0 {name=p7 lab=VDD_1V8}
C {devices/ipin.sym} -120 -740 0 0 {name=p8 lab=VSS}
C {devices/opin.sym} 40 -740 0 0 {name=p9 lab=VO}
C {devices/opin.sym} 200 -740 0 0 {name=p10 lab=VCP}
C {devices/lab_pin.sym} -600 220 3 0 {name=l1 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -640.0 160.0 0 0 {name=xn_mir_a[3:0]}
N -600 130 -600 100 {}
N -640 160 -670 160 {}
N -600 190 -600 220 {}
C {devices/lab_pin.sym} -600 160 2 0 {name=l2 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -360 220 3 0 {name=l3 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -320.0 160.0 0 1 {name=xn_mir_b[3:0]}
N -360 130 -360 100 {}
N -320 160 -290 160 {}
N -360 190 -360 220 {}
C {devices/lab_pin.sym} -360 160 0 0 {name=l4 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} -640.0 -20.0 0 0 {name=xp_in_a[1:0]}
N -600 -50 -600 -80 {}
N -640 -20 -670 -20 {}
N -600 10 -600 40 {}
C {devices/lab_pin.sym} -600 -20 2 0 {name=l5 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} -320.0 -20.0 0 1 {name=xp_in_b[1:0]}
N -360 -50 -360 -80 {}
N -320 -20 -290 -20 {}
N -360 10 -360 40 {}
C {devices/lab_pin.sym} -360 -20 0 0 {name=l6 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -840 220 3 0 {name=l7 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -800.0 160.0 0 1 {name=xn_out1}
N -840 130 -840 100 {}
N -800 160 -770 160 {}
N -840 190 -840 220 {}
C {devices/lab_pin.sym} -840 160 0 0 {name=l8 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -120 220 3 0 {name=l9 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -160.0 160.0 0 0 {name=xn_out2}
N -120 130 -120 100 {}
N -160 160 -190 160 {}
N -120 190 -120 220 {}
C {devices/lab_pin.sym} -120 160 2 0 {name=l10 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} -800.0 -400.0 0 1 {name=xp_out1}
N -840 -430 -840 -460 {}
N -800 -400 -770 -400 {}
N -840 -370 -840 -340 {}
C {devices/lab_pin.sym} -840 -400 0 0 {name=l11 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -840 -460 1 0 {name=l12 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} -160.0 -400.0 0 0 {name=xp_out2}
N -120 -430 -120 -460 {}
N -160 -400 -190 -400 {}
N -120 -370 -120 -340 {}
C {devices/lab_pin.sym} -120 -400 2 0 {name=l13 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -120 -460 1 0 {name=l14 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_CAPX1.sym} 240.0 -275.0 0 0 {name=xc_vo[4:0]}
N 240 -265 240 -240 {}
N 240 -335 240 -360 {}
C {devices/lab_pin.sym} 240 -360 1 0 {name=l15 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 420 220 3 0 {name=l16 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 460.0 160.0 0 1 {name=xn_cbd1}
N 420 130 420 100 {}
N 460 160 490 160 {}
N 420 190 420 220 {}
C {devices/lab_pin.sym} 420 160 0 0 {name=l17 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} 260.0 -20.0 0 0 {name=xp_in_c1}
N 300 -50 300 -80 {}
N 260 -20 230 -20 {}
N 300 10 300 40 {}
C {devices/lab_pin.sym} 300 -20 2 0 {name=l18 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} 580.0 -20.0 0 1 {name=xp_in_c2}
N 540 -50 540 -80 {}
N 580 -20 610 -20 {}
N 540 10 540 40 {}
C {devices/lab_pin.sym} 540 -20 0 0 {name=l19 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 840 220 3 0 {name=l20 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 800.0 160.0 0 0 {name=xn_cb[2:0]}
N 840 130 840 100 {}
N 800 160 770 160 {}
N 840 190 840 220 {}
C {devices/lab_pin.sym} 840 160 2 0 {name=l21 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_PCH_4C1F2.sym} 800.0 -50.0 0 0 {name=xp_cb[5:0]}
C {devices/lab_pin.sym} 840 -80 2 0 {name=l22 sig_type=std_logic lab=VDD_1V8,CB[1:5]}
N 800 -50 770 -50 {}
C {devices/lab_pin.sym} 840 -20 2 0 {name=l23 sig_type=std_logic lab=CB[1:5],VCP}
C {devices/lab_pin.sym} 840 -50 2 0 {name=l24 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 840 -110 1 0 {name=l25 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_CAPX1.sym} 1080.0 25.0 0 0 {name=xc_vcp[2:0]}
N 1080 35 1080 60 {}
N 1080 -35 1080 -60 {}
C {devices/lab_pin.sym} 1080 -60 1 0 {name=l26 sig_type=std_logic lab=VDD_1V8}
N -600 100 -600 70 {}
N -600 70 -600 40 {}
N -360 100 -360 70 {}
N -360 70 -360 40 {}
N -600 -80 -600 -110 {}
N -600 -110 -480 -110 {}
N -480 -110 -360 -110 {}
N -360 -110 -360 -80 {}
N -480 -110 -480 -150 {}
N -770 160 -670 160 {}
N -670 160 -670 70 {}
N -670 70 -600 70 {}
N -190 160 -290 160 {}
N -290 160 -290 70 {}
N -290 70 -360 70 {}
N -840 100 -840 -180 {}
N -840 -180 -840 -340 {}
N -120 100 -120 -240 {}
N -120 -240 -120 -340 {}
N -770 -400 -480 -400 {}
N -480 -400 -190 -400 {}
N -480 -400 -480 -350 {}
N -840 -180 40 -180 {}
N -120 -240 40 -240 {}
N 160 -180 210 -180 {}
N 160 -240 240 -240 {}
N 240 -240 280 -240 {}
N -1280 -50 -1320 -50 {}
N -1280 10 -1320 10 {}
N -1160 -50 -1110 -50 {}
N -1160 10 -1110 10 {}
N 420 100 420 70 {}
N 300 40 300 70 {}
N 300 70 420 70 {}
N 420 70 490 70 {}
N 490 70 540 70 {}
N 540 70 540 40 {}
N 300 -80 300 -110 {}
N 300 -110 420 -110 {}
N 420 -110 540 -110 {}
N 540 -110 540 -80 {}
N 420 -110 420 -150 {}
N 770 160 490 160 {}
N 490 160 490 70 {}
N 840 100 840 60 {}
N 840 60 840 10 {}
N 770 -50 770 60 {}
N 770 60 840 60 {}
N 840 60 1080 60 {}
N 1080 60 1120 60 {}
C {devices/lab_pin.sym} -670 -20 0 0 {name=l27 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -290 -20 2 0 {name=l28 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} -480 -150 0 0 {name=l29 sig_type=std_logic lab=VTAIL}
C {devices/lab_pin.sym} -480 -350 0 0 {name=l30 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} 210 -180 2 0 {name=l31 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} 280 -240 2 0 {name=l32 sig_type=std_logic lab=VO}
C {devices/lab_pin.sym} -1320 -50 0 0 {name=l33 sig_type=std_logic lab=VIN}
C {devices/lab_pin.sym} -1320 10 0 0 {name=l34 sig_type=std_logic lab=VIP}
C {devices/lab_pin.sym} -1110 -50 2 0 {name=l35 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -1110 10 2 0 {name=l36 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} 230 -20 0 0 {name=l37 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} 610 -20 2 0 {name=l38 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} 420 -150 0 0 {name=l39 sig_type=std_logic lab=VTAIL}
C {devices/lab_pin.sym} 1120 60 2 0 {name=l40 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} -600 40 2 0 {name=l41 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -360 40 2 0 {name=l42 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} -840 100 2 0 {name=l43 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} -120 100 2 0 {name=l44 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} 420 100 2 0 {name=l45 sig_type=std_logic lab=D3}
P 4 5 -1280 40 -1160 40 -1160 -80 -1280 -80 -1280 40 {}
L 4 -1280 40 -1160 -80 {dash=4}
L 4 -1280 -80 -1160 40 {dash=4}
T {xn_chi} -1280 -110 0 0 0.35 0.35 {}
P 4 5 40 -160 160 -160 160 -280 40 -280 40 -160 {}
L 4 40 -160 160 -280 {dash=4}
L 4 40 -280 160 -160 {dash=4}
T {xn_cho} 40 -310 0 0 0.35 0.35 {}
T {What the figure leaves out} -1400 510 0 0 0.5 0.5 {}
T {Input chopper} -1400 580 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -1340 730 0 0 {name=xn_chi0}
C {devices/lab_pin.sym} -1340 730 0 0 {name=l46 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -1300 700 1 0 {name=l47 sig_type=std_logic lab=VIN}
C {devices/lab_pin.sym} -1300 760 3 0 {name=l48 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -1300 730 2 0 {name=l49 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -1100 730 0 0 {name=xn_chi1}
C {devices/lab_pin.sym} -1100 730 0 0 {name=l50 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -1060 700 1 0 {name=l51 sig_type=std_logic lab=VIP}
C {devices/lab_pin.sym} -1060 760 3 0 {name=l52 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} -1060 730 2 0 {name=l53 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -1340 940 0 0 {name=xn_chi2}
C {devices/lab_pin.sym} -1340 940 0 0 {name=l54 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -1300 910 1 0 {name=l55 sig_type=std_logic lab=VIP}
C {devices/lab_pin.sym} -1300 970 3 0 {name=l56 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -1300 940 2 0 {name=l57 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -1100 940 0 0 {name=xn_chi3}
C {devices/lab_pin.sym} -1100 940 0 0 {name=l58 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -1060 910 1 0 {name=l59 sig_type=std_logic lab=VIN}
C {devices/lab_pin.sym} -1060 970 3 0 {name=l60 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} -1060 940 2 0 {name=l61 sig_type=std_logic lab=VSS}
T {Output chopper} -840 580 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -780 730 0 0 {name=xn_cho0}
C {devices/lab_pin.sym} -780 730 0 0 {name=l62 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -740 700 1 0 {name=l63 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} -740 760 3 0 {name=l64 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -740 730 2 0 {name=l65 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -540 730 0 0 {name=xn_cho1}
C {devices/lab_pin.sym} -540 730 0 0 {name=l66 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -500 700 1 0 {name=l67 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} -500 760 3 0 {name=l68 sig_type=std_logic lab=VO}
C {devices/lab_pin.sym} -500 730 2 0 {name=l69 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -780 940 0 0 {name=xn_cho2}
C {devices/lab_pin.sym} -780 940 0 0 {name=l70 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -740 910 1 0 {name=l71 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} -740 970 3 0 {name=l72 sig_type=std_logic lab=VO}
C {devices/lab_pin.sym} -740 940 2 0 {name=l73 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -540 940 0 0 {name=xn_cho3}
C {devices/lab_pin.sym} -540 940 0 0 {name=l74 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -500 910 1 0 {name=l75 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} -500 970 3 0 {name=l76 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -500 940 2 0 {name=l77 sig_type=std_logic lab=VSS}
T {Power down} -280 580 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -220 730 0 0 {name=xn_off1}
C {devices/lab_pin.sym} -220 730 0 0 {name=l78 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -180 700 1 0 {name=l79 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -180 760 3 0 {name=l80 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -180 730 2 0 {name=l81 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 50 730 0 0 {name=xn_off2}
C {devices/lab_pin.sym} 50 730 0 0 {name=l82 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 90 700 1 0 {name=l83 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} 90 760 3 0 {name=l84 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 90 730 2 0 {name=l85 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 320 730 0 0 {name=xn_off3}
C {devices/lab_pin.sym} 320 730 0 0 {name=l86 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 360 700 1 0 {name=l87 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 360 760 3 0 {name=l88 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 360 730 2 0 {name=l89 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -220 920 0 0 {name=xn_off4}
C {devices/lab_pin.sym} -220 920 0 0 {name=l90 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -180 890 1 0 {name=l91 sig_type=std_logic lab=VIN}
C {devices/lab_pin.sym} -180 950 3 0 {name=l92 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -180 920 2 0 {name=l93 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 50 920 0 0 {name=xn_off5}
C {devices/lab_pin.sym} 50 920 0 0 {name=l94 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 90 890 1 0 {name=l95 sig_type=std_logic lab=VIP}
C {devices/lab_pin.sym} 90 950 3 0 {name=l96 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 90 920 2 0 {name=l97 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} -220 1140 0 0 {name=xp_pwr2}
C {devices/lab_pin.sym} -220 1140 0 0 {name=l98 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} -180 1110 1 0 {name=l99 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -180 1170 3 0 {name=l100 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -180 1140 2 0 {name=l101 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} 50 1140 0 0 {name=xp_pwr3}
C {devices/lab_pin.sym} 50 1140 0 0 {name=l102 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} 90 1110 1 0 {name=l103 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 90 1170 3 0 {name=l104 sig_type=std_logic lab=VO}
C {devices/lab_pin.sym} 90 1140 2 0 {name=l105 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} 320 1140 0 0 {name=xp_pwr4}
C {devices/lab_pin.sym} 320 1140 0 0 {name=l106 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} 360 1110 1 0 {name=l107 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 360 1170 3 0 {name=l108 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} 360 1140 2 0 {name=l109 sig_type=std_logic lab=VDD_1V8}
T {Always off: a drain on the gates of the pair} 620 580 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} 680 730 0 0 {name=xp_tie1}
C {devices/lab_pin.sym} 680 730 0 0 {name=l110 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 720 700 1 0 {name=l111 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 720 760 3 0 {name=l112 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} 720 730 2 0 {name=l113 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} 920 730 0 0 {name=xp_tie2}
C {devices/lab_pin.sym} 920 730 0 0 {name=l114 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 960 700 1 0 {name=l115 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 960 760 3 0 {name=l116 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} 960 730 2 0 {name=l117 sig_type=std_logic lab=VDD_1V8}
T {Fill and taps, for the layout} 1380 580 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 1440 730 0 0 {name=xfill_n2b_0}
C {devices/lab_pin.sym} 1440 730 0 0 {name=l118 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 1480 700 1 0 {name=l119 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 1480 760 3 0 {name=l120 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 1480 730 2 0 {name=l121 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} 1680 730 0 0 {name=xfill_p_d[4:0]}
C {devices/lab_pin.sym} 1680 730 0 0 {name=l122 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1720 700 1 0 {name=l123 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1720 760 3 0 {name=l124 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1720 730 2 0 {name=l125 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} 1920 730 0 0 {name=xfill_pair_a[1:0]}
C {devices/lab_pin.sym} 1920 730 0 0 {name=l126 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1960 700 1 0 {name=l127 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1960 760 3 0 {name=l128 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1960 730 2 0 {name=l129 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} 2160 730 0 0 {name=xfill_pair_b[1:0]}
C {devices/lab_pin.sym} 2160 730 0 0 {name=l130 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2200 700 1 0 {name=l131 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2200 760 3 0 {name=l132 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2200 730 2 0 {name=l133 sig_type=std_logic lab=VDD_1V8}
C {REY_TR_SKY130A/REYTR_TAPCELLB_CV.sym} 1440 960 0 0 {name=xtap_a[16:0]}
C {devices/lab_pin.sym} 1440 940 1 0 {name=l134 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1440 980 3 0 {name=l135 sig_type=std_logic lab=VSS}
C {REY_TR_SKY130A/REYTR_TAPCELLB_CV.sym} 1680 960 0 0 {name=xtap_b[16:0]}
C {devices/lab_pin.sym} 1680 940 1 0 {name=l136 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1680 980 3 0 {name=l137 sig_type=std_logic lab=VSS}
P 4 5 -1490 -860 2320 -860 2320 1260 -1490 1260 -1490 -860 {dash=4}
