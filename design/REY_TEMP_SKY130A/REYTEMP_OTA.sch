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
C {devices/ipin.sym} -760 -740 0 0 {name=p4 lab=PWRUP_1V8}
C {devices/ipin.sym} -600 -740 0 0 {name=p5 lab=PWRUP_N_1V8}
C {devices/ipin.sym} -440 -740 0 0 {name=p6 lab=VDD_1V8}
C {devices/ipin.sym} -280 -740 0 0 {name=p7 lab=VSS}
C {devices/opin.sym} -120 -740 0 0 {name=p8 lab=VO}
C {devices/opin.sym} 40 -740 0 0 {name=p9 lab=VCP}
T {Input chopper} -1400 -710 0 0 0.4 0.4 {}
C {REY_TEMP_SKY130A/REYTEMP_TG.sym} -1150 -520 0 0 {name=xt_in0}
C {devices/lab_pin.sym} -1300 -610 0 0 {name=l1 sig_type=std_logic lab=VIN}
C {devices/lab_pin.sym} -1000 -610 2 0 {name=l2 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -1300 -590 0 0 {name=l3 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -1300 -570 0 0 {name=l4 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -1300 -550 0 0 {name=l5 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1300 -530 0 0 {name=l6 sig_type=std_logic lab=VSS}
C {REY_TEMP_SKY130A/REYTEMP_TG.sym} -1150 -280 0 0 {name=xt_in1}
C {devices/lab_pin.sym} -1300 -370 0 0 {name=l7 sig_type=std_logic lab=VIP}
C {devices/lab_pin.sym} -1000 -370 2 0 {name=l8 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} -1300 -350 0 0 {name=l9 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -1300 -330 0 0 {name=l10 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -1300 -310 0 0 {name=l11 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1300 -290 0 0 {name=l12 sig_type=std_logic lab=VSS}
C {REY_TEMP_SKY130A/REYTEMP_TG.sym} -1150 -40 0 0 {name=xt_in2}
C {devices/lab_pin.sym} -1300 -130 0 0 {name=l13 sig_type=std_logic lab=VIP}
C {devices/lab_pin.sym} -1000 -130 2 0 {name=l14 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -1300 -110 0 0 {name=l15 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -1300 -90 0 0 {name=l16 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -1300 -70 0 0 {name=l17 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1300 -50 0 0 {name=l18 sig_type=std_logic lab=VSS}
C {REY_TEMP_SKY130A/REYTEMP_TG.sym} -1150 200 0 0 {name=xt_in3}
C {devices/lab_pin.sym} -1300 110 0 0 {name=l19 sig_type=std_logic lab=VIN}
C {devices/lab_pin.sym} -1000 110 2 0 {name=l20 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} -1300 130 0 0 {name=l21 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -1300 150 0 0 {name=l22 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -1300 170 0 0 {name=l23 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1300 190 0 0 {name=l24 sig_type=std_logic lab=VSS}
T {Tail and input pair} -760 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} -600 -560 0 0 {name=xp_pwr1}
C {devices/lab_pin.sym} -600 -560 0 0 {name=l25 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -560 -590 1 0 {name=l26 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -560 -530 3 0 {name=l27 sig_type=std_logic lab=VDS}
C {devices/lab_pin.sym} -560 -560 2 0 {name=l28 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_RES_36C2F0.sym} -640 -400 0 0 {name=xr_tail[1:0]}
C {devices/lab_pin.sym} -600 -380 3 0 {name=l29 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -640 -400 0 0 {name=l30 sig_type=std_logic lab=VDS,RT[1]}
C {devices/lab_pin.sym} -560 -400 2 0 {name=l31 sig_type=std_logic lab=RT[1],VS}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} -700 -220 0 0 {name=xp_in_a[3:0]}
C {devices/lab_pin.sym} -700 -220 0 0 {name=l32 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} -660 -250 1 0 {name=l33 sig_type=std_logic lab=VS}
C {devices/lab_pin.sym} -660 -190 3 0 {name=l34 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -660 -220 2 0 {name=l35 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} -460 -220 0 0 {name=xp_in_b[3:0]}
C {devices/lab_pin.sym} -460 -220 0 0 {name=l36 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} -420 -250 1 0 {name=l37 sig_type=std_logic lab=VS}
C {devices/lab_pin.sym} -420 -190 3 0 {name=l38 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} -420 -220 2 0 {name=l39 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -700 -20 0 0 {name=xn_mir_a[3:0]}
C {devices/lab_pin.sym} -700 -20 0 0 {name=l40 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -660 -50 1 0 {name=l41 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -660 10 3 0 {name=l42 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -660 -20 2 0 {name=l43 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -460 -20 0 0 {name=xn_mir_b[3:0]}
C {devices/lab_pin.sym} -460 -20 0 0 {name=l44 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} -420 -50 1 0 {name=l45 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} -420 10 3 0 {name=l46 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -420 -20 2 0 {name=l47 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -700 180 0 0 {name=xn_off1}
C {devices/lab_pin.sym} -700 180 0 0 {name=l48 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -660 150 1 0 {name=l49 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -660 210 3 0 {name=l50 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -660 180 2 0 {name=l51 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -460 180 0 0 {name=xn_off2}
C {devices/lab_pin.sym} -460 180 0 0 {name=l52 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -420 150 1 0 {name=l53 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} -420 210 3 0 {name=l54 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -420 180 2 0 {name=l55 sig_type=std_logic lab=VSS}
T {Output branches} -180 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} -120 -560 0 0 {name=xp_out1}
C {devices/lab_pin.sym} -120 -560 0 0 {name=l56 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -80 -590 1 0 {name=l57 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -80 -530 3 0 {name=l58 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} -80 -560 2 0 {name=l59 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} 120 -560 0 0 {name=xp_out2}
C {devices/lab_pin.sym} 120 -560 0 0 {name=l60 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} 160 -590 1 0 {name=l61 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 160 -530 3 0 {name=l62 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} 160 -560 2 0 {name=l63 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -120 -350 0 0 {name=xn_out1}
C {devices/lab_pin.sym} -120 -350 0 0 {name=l64 sig_type=std_logic lab=DA}
C {devices/lab_pin.sym} -80 -380 1 0 {name=l65 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} -80 -320 3 0 {name=l66 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -80 -350 2 0 {name=l67 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 120 -350 0 0 {name=xn_out2}
C {devices/lab_pin.sym} 120 -350 0 0 {name=l68 sig_type=std_logic lab=DB}
C {devices/lab_pin.sym} 160 -380 1 0 {name=l69 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} 160 -320 3 0 {name=l70 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 160 -350 2 0 {name=l71 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} -120 -130 0 0 {name=xp_pwr2}
C {devices/lab_pin.sym} -120 -130 0 0 {name=l72 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} -80 -160 1 0 {name=l73 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -80 -100 3 0 {name=l74 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} -80 -130 2 0 {name=l75 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} 120 -130 0 0 {name=xp_pwr3}
C {devices/lab_pin.sym} 120 -130 0 0 {name=l76 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} 160 -160 1 0 {name=l77 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 160 -100 3 0 {name=l78 sig_type=std_logic lab=VO}
C {devices/lab_pin.sym} 160 -130 2 0 {name=l79 sig_type=std_logic lab=VDD_1V8}
T {Output chopper} 420 -710 0 0 0.4 0.4 {}
C {REY_TEMP_SKY130A/REYTEMP_TG.sym} 620 -520 0 0 {name=xt_out0}
C {devices/lab_pin.sym} 470 -610 0 0 {name=l80 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} 770 -610 2 0 {name=l81 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} 470 -590 0 0 {name=l82 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} 470 -570 0 0 {name=l83 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} 470 -550 0 0 {name=l84 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 470 -530 0 0 {name=l85 sig_type=std_logic lab=VSS}
C {REY_TEMP_SKY130A/REYTEMP_TG.sym} 620 -280 0 0 {name=xt_out1}
C {devices/lab_pin.sym} 470 -370 0 0 {name=l86 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} 770 -370 2 0 {name=l87 sig_type=std_logic lab=VO}
C {devices/lab_pin.sym} 470 -350 0 0 {name=l88 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} 470 -330 0 0 {name=l89 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} 470 -310 0 0 {name=l90 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 470 -290 0 0 {name=l91 sig_type=std_logic lab=VSS}
C {REY_TEMP_SKY130A/REYTEMP_TG.sym} 620 -40 0 0 {name=xt_out2}
C {devices/lab_pin.sym} 470 -130 0 0 {name=l92 sig_type=std_logic lab=OA}
C {devices/lab_pin.sym} 770 -130 2 0 {name=l93 sig_type=std_logic lab=VO}
C {devices/lab_pin.sym} 470 -110 0 0 {name=l94 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} 470 -90 0 0 {name=l95 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} 470 -70 0 0 {name=l96 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 470 -50 0 0 {name=l97 sig_type=std_logic lab=VSS}
C {REY_TEMP_SKY130A/REYTEMP_TG.sym} 620 200 0 0 {name=xt_out3}
C {devices/lab_pin.sym} 470 110 0 0 {name=l98 sig_type=std_logic lab=OB}
C {devices/lab_pin.sym} 770 110 2 0 {name=l99 sig_type=std_logic lab=VBP}
C {devices/lab_pin.sym} 470 130 0 0 {name=l100 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} 470 150 0 0 {name=l101 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} 470 170 0 0 {name=l102 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 470 190 0 0 {name=l103 sig_type=std_logic lab=VSS}
T {Cascode bias} 1070 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_4C1F2.sym} 1000 -560 0 0 {name=xp_cb[5:0]}
C {devices/lab_pin.sym} 1000 -560 0 0 {name=l104 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} 1040 -560 2 0 {name=l105 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1040 -590 1 0 {name=l106 sig_type=std_logic lab=VDD_1V8,CB[1:5]}
C {devices/lab_pin.sym} 1040 -530 3 0 {name=l107 sig_type=std_logic lab=CB[1:5],VCP}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 1000 -330 0 0 {name=xn_cb[2:0]}
C {devices/lab_pin.sym} 1000 -330 0 0 {name=l108 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1040 -360 1 0 {name=l109 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} 1040 -300 3 0 {name=l110 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 1040 -330 2 0 {name=l111 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} 1240 -560 0 0 {name=xp_pwr4}
C {devices/lab_pin.sym} 1240 -560 0 0 {name=l112 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} 1280 -590 1 0 {name=l113 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1280 -530 3 0 {name=l114 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} 1280 -560 2 0 {name=l115 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} 1000 -120 0 0 {name=xp_in_c1}
C {devices/lab_pin.sym} 1000 -120 0 0 {name=l116 sig_type=std_logic lab=GA}
C {devices/lab_pin.sym} 1040 -150 1 0 {name=l117 sig_type=std_logic lab=VS}
C {devices/lab_pin.sym} 1040 -90 3 0 {name=l118 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1040 -120 2 0 {name=l119 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_LVT_PCH_11C5F0.sym} 1240 -120 0 0 {name=xp_in_c2}
C {devices/lab_pin.sym} 1240 -120 0 0 {name=l120 sig_type=std_logic lab=GB}
C {devices/lab_pin.sym} 1280 -150 1 0 {name=l121 sig_type=std_logic lab=VS}
C {devices/lab_pin.sym} 1280 -90 3 0 {name=l122 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1280 -120 2 0 {name=l123 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 1000 90 0 0 {name=xn_cbd1}
C {devices/lab_pin.sym} 1000 90 0 0 {name=l124 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1040 60 1 0 {name=l125 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1040 120 3 0 {name=l126 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 1040 90 2 0 {name=l127 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 1240 90 0 0 {name=xn_off3}
C {devices/lab_pin.sym} 1240 90 0 0 {name=l128 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 1280 60 1 0 {name=l129 sig_type=std_logic lab=D3}
C {devices/lab_pin.sym} 1280 120 3 0 {name=l130 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 1280 90 2 0 {name=l131 sig_type=std_logic lab=VSS}
P 4 5 -1490 -860 1400 -860 1400 350 -1490 350 -1490 -860 {dash=4}
