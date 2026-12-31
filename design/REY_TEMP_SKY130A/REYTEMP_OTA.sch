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
T {Input chopper} -1400 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -1300 -560 0 0 {name=xn_chi0}
C {devices/lab_pin.sym} -1300 -560 0 0 {name=l1 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -1260 -590 1 0 {name=l2 sig_type=std_logic lab=VIN}
C {devices/lab_pin.sym} -1260 -530 3 0 {name=l3 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -1260 -560 2 0 {name=l4 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -1060 -560 0 0 {name=xn_chi1}
C {devices/lab_pin.sym} -1060 -560 0 0 {name=l5 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -1020 -590 1 0 {name=l6 sig_type=std_logic lab=VIP}
C {devices/lab_pin.sym} -1020 -530 3 0 {name=l7 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} -1020 -560 2 0 {name=l8 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -1300 -350 0 0 {name=xn_chi2}
C {devices/lab_pin.sym} -1300 -350 0 0 {name=l9 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -1260 -380 1 0 {name=l10 sig_type=std_logic lab=VIP}
C {devices/lab_pin.sym} -1260 -320 3 0 {name=l11 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -1260 -350 2 0 {name=l12 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} -1060 -350 0 0 {name=xn_chi3}
C {devices/lab_pin.sym} -1060 -350 0 0 {name=l13 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -1020 -380 1 0 {name=l14 sig_type=std_logic lab=VIN}
C {devices/lab_pin.sym} -1020 -320 3 0 {name=l15 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} -1020 -350 2 0 {name=l16 sig_type=std_logic lab=VSS}
T {Input pair and loads} -760 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} -700 -560 0 0 {name=xp_in_a[3:0]}
C {devices/lab_pin.sym} -700 -560 0 0 {name=l17 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -660 -590 1 0 {name=l18 sig_type=std_logic lab=VTAIL}
C {devices/lab_pin.sym} -660 -530 3 0 {name=l19 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -660 -560 2 0 {name=l20 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} -460 -560 0 0 {name=xp_in_b[3:0]}
C {devices/lab_pin.sym} -460 -560 0 0 {name=l21 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} -420 -590 1 0 {name=l22 sig_type=std_logic lab=VTAIL}
C {devices/lab_pin.sym} -420 -530 3 0 {name=l23 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} -420 -560 2 0 {name=l24 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -700 -350 0 0 {name=xn_mir_a[3:0]}
C {devices/lab_pin.sym} -700 -350 0 0 {name=l25 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -660 -380 1 0 {name=l26 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -660 -320 3 0 {name=l27 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -660 -350 2 0 {name=l28 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -460 -350 0 0 {name=xn_mir_b[3:0]}
C {devices/lab_pin.sym} -460 -350 0 0 {name=l29 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} -420 -380 1 0 {name=l30 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} -420 -320 3 0 {name=l31 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -420 -350 2 0 {name=l32 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -700 -140 0 0 {name=xn_off1}
C {devices/lab_pin.sym} -700 -140 0 0 {name=l33 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -660 -170 1 0 {name=l34 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -660 -110 3 0 {name=l35 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -660 -140 2 0 {name=l36 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -460 -140 0 0 {name=xn_off2}
C {devices/lab_pin.sym} -460 -140 0 0 {name=l37 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -420 -170 1 0 {name=l38 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} -420 -110 3 0 {name=l39 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -420 -140 2 0 {name=l40 sig_type=std_logic lab=VSS}
T {Output branches} -180 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} -120 -560 0 0 {name=xp_out1}
C {devices/lab_pin.sym} -120 -560 0 0 {name=l41 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -80 -590 1 0 {name=l42 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -80 -530 3 0 {name=l43 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} -80 -560 2 0 {name=l44 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} 120 -560 0 0 {name=xp_out2}
C {devices/lab_pin.sym} 120 -560 0 0 {name=l45 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} 160 -590 1 0 {name=l46 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 160 -530 3 0 {name=l47 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} 160 -560 2 0 {name=l48 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -120 -350 0 0 {name=xn_out1}
C {devices/lab_pin.sym} -120 -350 0 0 {name=l49 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -80 -380 1 0 {name=l50 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} -80 -320 3 0 {name=l51 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -80 -350 2 0 {name=l52 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 120 -350 0 0 {name=xn_out2}
C {devices/lab_pin.sym} 120 -350 0 0 {name=l53 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} 160 -380 1 0 {name=l54 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} 160 -320 3 0 {name=l55 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 160 -350 2 0 {name=l56 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} -120 -130 0 0 {name=xp_pwr2}
C {devices/lab_pin.sym} -120 -130 0 0 {name=l57 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} -80 -160 1 0 {name=l58 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -80 -100 3 0 {name=l59 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -80 -130 2 0 {name=l60 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} 120 -130 0 0 {name=xp_pwr3}
C {devices/lab_pin.sym} 120 -130 0 0 {name=l61 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} 160 -160 1 0 {name=l62 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 160 -100 3 0 {name=l63 sig_type=std_logic lab=VO}
C {devices/lab_pin.sym} 160 -130 2 0 {name=l64 sig_type=std_logic lab=VDD_1V8}
T {Output chopper} 420 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 480 -560 0 0 {name=xn_cho0}
C {devices/lab_pin.sym} 480 -560 0 0 {name=l65 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} 520 -590 1 0 {name=l66 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} 520 -530 3 0 {name=l67 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} 520 -560 2 0 {name=l68 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 720 -560 0 0 {name=xn_cho1}
C {devices/lab_pin.sym} 720 -560 0 0 {name=l69 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} 760 -590 1 0 {name=l70 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} 760 -530 3 0 {name=l71 sig_type=std_logic lab=VO}
C {devices/lab_pin.sym} 760 -560 2 0 {name=l72 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 480 -350 0 0 {name=xn_cho2}
C {devices/lab_pin.sym} 480 -350 0 0 {name=l73 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} 520 -380 1 0 {name=l74 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} 520 -320 3 0 {name=l75 sig_type=std_logic lab=VO}
C {devices/lab_pin.sym} 520 -350 2 0 {name=l76 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 720 -350 0 0 {name=xn_cho3}
C {devices/lab_pin.sym} 720 -350 0 0 {name=l77 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} 760 -380 1 0 {name=l78 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} 760 -320 3 0 {name=l79 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} 760 -350 2 0 {name=l80 sig_type=std_logic lab=VSS}
T {Cascode bias} 1070 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_4C1F2.sym} 1000 -560 0 0 {name=xp_cb[5:0]}
C {devices/lab_pin.sym} 1000 -560 0 0 {name=l81 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} 1040 -560 2 0 {name=l82 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1040 -590 1 0 {name=l83 sig_type=std_logic lab=VDD_1V8,CB[1:5]}
C {devices/lab_pin.sym} 1040 -530 3 0 {name=l84 sig_type=std_logic lab=CB[1:5],VCP}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 1000 -330 0 0 {name=xn_cb[2:0]}
C {devices/lab_pin.sym} 1000 -330 0 0 {name=l85 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1040 -360 1 0 {name=l86 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} 1040 -300 3 0 {name=l87 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 1040 -330 2 0 {name=l88 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} 1240 -560 0 0 {name=xp_pwr4}
C {devices/lab_pin.sym} 1240 -560 0 0 {name=l89 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} 1280 -590 1 0 {name=l90 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1280 -530 3 0 {name=l91 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} 1280 -560 2 0 {name=l92 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} 1000 -120 0 0 {name=xp_in_c1}
C {devices/lab_pin.sym} 1000 -120 0 0 {name=l93 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} 1040 -150 1 0 {name=l94 sig_type=std_logic lab=VTAIL}
C {devices/lab_pin.sym} 1040 -90 3 0 {name=l95 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1040 -120 2 0 {name=l96 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} 1240 -120 0 0 {name=xp_in_c2}
C {devices/lab_pin.sym} 1240 -120 0 0 {name=l97 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} 1280 -150 1 0 {name=l98 sig_type=std_logic lab=VTAIL}
C {devices/lab_pin.sym} 1280 -90 3 0 {name=l99 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1280 -120 2 0 {name=l100 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 1000 90 0 0 {name=xn_cbd1}
C {devices/lab_pin.sym} 1000 90 0 0 {name=l101 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1040 60 1 0 {name=l102 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1040 120 3 0 {name=l103 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 1040 90 2 0 {name=l104 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 1240 90 0 0 {name=xn_off3}
C {devices/lab_pin.sym} 1240 90 0 0 {name=l105 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 1280 60 1 0 {name=l106 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1280 120 3 0 {name=l107 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 1280 90 2 0 {name=l108 sig_type=std_logic lab=VSS}
T {Fill, for the layout grid} -60 40 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 0 140 0 0 {name=xfill_n2b_0}
C {devices/lab_pin.sym} 0 140 0 0 {name=l109 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 40 110 1 0 {name=l110 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 40 170 3 0 {name=l111 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 40 140 2 0 {name=l112 sig_type=std_logic lab=VSS}
T {Holds the inputs in power down} 0 300 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 60 440 0 0 {name=xn_off4}
C {devices/lab_pin.sym} 60 440 0 0 {name=l113 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 100 410 1 0 {name=l114 sig_type=std_logic lab=VIN}
C {devices/lab_pin.sym} 100 470 3 0 {name=l115 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 100 440 2 0 {name=l116 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 300 440 0 0 {name=xn_off5}
C {devices/lab_pin.sym} 300 440 0 0 {name=l117 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 340 410 1 0 {name=l118 sig_type=std_logic lab=VIP}
C {devices/lab_pin.sym} 340 470 3 0 {name=l119 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 340 440 2 0 {name=l120 sig_type=std_logic lab=VSS}
T {Taps below the capacitors} 540 40 0 0 0.4 0.4 {}
C {REY_TR_SKY130A/REYTR_TAPCELLB_CV.sym} 640 140 0 0 {name=xtap_a[16:0]}
C {devices/lab_pin.sym} 640 120 1 0 {name=l121 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 640 160 3 0 {name=l122 sig_type=std_logic lab=VSS}
C {REY_TR_SKY130A/REYTR_TAPCELLB_CV.sym} 880 140 0 0 {name=xtap_b[16:0]}
C {devices/lab_pin.sym} 880 120 1 0 {name=l123 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 880 160 3 0 {name=l124 sig_type=std_logic lab=VSS}
T {Always off: a drain on the gates of the pair} -880 440 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} -700 590 0 0 {name=xp_tie1}
C {devices/lab_pin.sym} -700 590 0 0 {name=l125 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -660 560 1 0 {name=l126 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -660 620 3 0 {name=l127 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -660 590 2 0 {name=l128 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} -440 590 0 0 {name=xp_tie2}
C {devices/lab_pin.sym} -440 590 0 0 {name=l129 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -400 560 1 0 {name=l130 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -400 620 3 0 {name=l131 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} -400 590 2 0 {name=l132 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} -100 590 0 0 {name=xfill_p_d[4:0]}
C {devices/lab_pin.sym} -100 590 0 0 {name=l133 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -60 560 1 0 {name=l134 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -60 620 3 0 {name=l135 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -60 590 2 0 {name=l136 sig_type=std_logic lab=VDD_1V8}
T {Compensation} -880 40 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_CAPX1.sym} -700 200 0 0 {name=xc_vo[4:0]}
C {devices/lab_pin.sym} -700 140 1 0 {name=l137 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -700 210 3 0 {name=l138 sig_type=std_logic lab=VO}
C {REY_ATR_SKY130A/REYATR_CAPX1.sym} -440 200 0 0 {name=xc_vcp[2:0]}
C {devices/lab_pin.sym} -440 140 1 0 {name=l139 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -440 210 3 0 {name=l140 sig_type=std_logic lab=VCP}
P 4 5 -1490 -860 1400 -860 1400 740 -1490 740 -1490 -860 {dash=4}
