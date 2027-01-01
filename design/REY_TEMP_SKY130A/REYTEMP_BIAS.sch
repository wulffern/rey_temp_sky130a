v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {REYTEMP_BIAS: the loop makes VR1 = VC. SEL low: I = Delta V / R1. SEL high: I = VC / (R1 + R2)} -1450 -820 0 0 0.5 0.5 {}
C {devices/ipin.sym} -1400 -740 0 0 {name=p0 lab=PWRUP_1V8}
C {devices/ipin.sym} -1240 -740 0 0 {name=p1 lab=PWRUP_N_1V8}
C {devices/ipin.sym} -1080 -740 0 0 {name=p2 lab=SEL}
C {devices/ipin.sym} -920 -740 0 0 {name=p3 lab=SEL_N}
C {devices/ipin.sym} -760 -740 0 0 {name=p4 lab=CHOP}
C {devices/ipin.sym} -600 -740 0 0 {name=p5 lab=CHOP_N}
C {devices/ipin.sym} -440 -740 0 0 {name=p6 lab=SWAP}
C {devices/ipin.sym} -280 -740 0 0 {name=p7 lab=SWAP_N}
C {devices/ipin.sym} -120 -740 0 0 {name=p8 lab=VDD_1V8}
C {devices/ipin.sym} 40 -740 0 0 {name=p9 lab=VSS}
C {devices/ipin.sym} 200 -740 0 0 {name=p10 lab=LPI}
C {devices/opin.sym} 360 -740 0 0 {name=p11 lab=IT}
C {devices/opin.sym} 520 -740 0 0 {name=p12 lab=IBC[1:0]}
C {devices/opin.sym} 680 -740 0 0 {name=p13 lab=VC}
C {devices/opin.sym} 840 -740 0 0 {name=p14 lab=LPO}
T {Current mirror. SWAP trades the places of xp_src_m0 and xp_src_m1} -1310 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_4C5F0.sym} -1250 -560 0 0 {name=xp_src_a[7:0]}
C {devices/lab_pin.sym} -1250 -560 0 0 {name=l1 sig_type=std_logic lab=LPI}
C {devices/lab_pin.sym} -1210 -590 1 0 {name=l2 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -1210 -530 3 0 {name=l3 sig_type=std_logic lab=SA}
C {devices/lab_pin.sym} -1210 -560 2 0 {name=l4 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_4C1F2.sym} -1250 -350 0 0 {name=xp_cas_a[7:0]}
C {devices/lab_pin.sym} -1250 -350 0 0 {name=l5 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} -1210 -380 1 0 {name=l6 sig_type=std_logic lab=SA}
C {devices/lab_pin.sym} -1210 -320 3 0 {name=l7 sig_type=std_logic lab=VC}
C {devices/lab_pin.sym} -1210 -350 2 0 {name=l8 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_4C5F0.sym} -1030 -560 0 0 {name=xp_src_m0}
C {devices/lab_pin.sym} -1030 -560 0 0 {name=l9 sig_type=std_logic lab=LPI}
C {devices/lab_pin.sym} -990 -590 1 0 {name=l10 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -990 -530 3 0 {name=l11 sig_type=std_logic lab=SB0}
C {devices/lab_pin.sym} -990 -560 2 0 {name=l12 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_4C1F2.sym} -1030 -350 0 0 {name=xp_cas_m0}
C {devices/lab_pin.sym} -1030 -350 0 0 {name=l13 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} -990 -380 1 0 {name=l14 sig_type=std_logic lab=SB0}
C {devices/lab_pin.sym} -990 -320 3 0 {name=l15 sig_type=std_logic lab=I0}
C {devices/lab_pin.sym} -990 -350 2 0 {name=l16 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_4C5F0.sym} -830 -560 0 0 {name=xp_src_m1}
C {devices/lab_pin.sym} -830 -560 0 0 {name=l17 sig_type=std_logic lab=LPI}
C {devices/lab_pin.sym} -790 -590 1 0 {name=l18 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -790 -530 3 0 {name=l19 sig_type=std_logic lab=SB1}
C {devices/lab_pin.sym} -790 -560 2 0 {name=l20 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_4C1F2.sym} -830 -350 0 0 {name=xp_cas_m1}
C {devices/lab_pin.sym} -830 -350 0 0 {name=l21 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} -790 -380 1 0 {name=l22 sig_type=std_logic lab=SB1}
C {devices/lab_pin.sym} -790 -320 3 0 {name=l23 sig_type=std_logic lab=I1}
C {devices/lab_pin.sym} -790 -350 2 0 {name=l24 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_4C5F0.sym} -590 -560 0 0 {name=xp_src_c[1:0]}
C {devices/lab_pin.sym} -590 -560 0 0 {name=l25 sig_type=std_logic lab=LPI}
C {devices/lab_pin.sym} -550 -590 1 0 {name=l26 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -550 -530 3 0 {name=l27 sig_type=std_logic lab=SC[1:0]}
C {devices/lab_pin.sym} -550 -560 2 0 {name=l28 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_4C1F2.sym} -590 -350 0 0 {name=xp_cas_c[1:0]}
C {devices/lab_pin.sym} -590 -350 0 0 {name=l29 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} -550 -380 1 0 {name=l30 sig_type=std_logic lab=SC[1:0]}
C {devices/lab_pin.sym} -550 -320 3 0 {name=l31 sig_type=std_logic lab=IBC[1:0]}
C {devices/lab_pin.sym} -550 -350 2 0 {name=l32 sig_type=std_logic lab=VDD_1V8}
T {Bipolars and resistors} -1310 -230 0 0 0.4 0.4 {}
C {REY_TEMP_SKY130A/REYTEMP_BIP.sym} -1090 -90 0 0 {name=xq0}
C {devices/lab_pin.sym} -1240 -160 0 0 {name=l33 sig_type=std_logic lab=VC}
C {devices/lab_pin.sym} -1240 -140 0 0 {name=l34 sig_type=std_logic lab=VD2}
C {devices/lab_pin.sym} -1240 -120 0 0 {name=l35 sig_type=std_logic lab=VB2}
C {devices/lab_pin.sym} -1240 -100 0 0 {name=l36 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_RES_36C2F0.sym} -730 -130 0 0 {name=xr_one[5:0]}
C {devices/lab_pin.sym} -690 -110 3 0 {name=l37 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -730 -130 0 0 {name=l38 sig_type=std_logic lab=VR1,RA[5:1]}
C {devices/lab_pin.sym} -650 -130 2 0 {name=l39 sig_type=std_logic lab=RA[5:1],VD2}
C {REY_ATR_SKY130A/REYATR_RES_36C2F0.sym} -730 0 0 0 {name=xr_two[17:0]}
C {devices/lab_pin.sym} -690 20 3 0 {name=l40 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -730 0 0 0 {name=l41 sig_type=std_logic lab=VD2,RB[17:1]}
C {devices/lab_pin.sym} -650 0 2 0 {name=l42 sig_type=std_logic lab=RB[17:1],RB0}
C {REY_ATR_SKY130A/REYATR_RES_36C2F0.sym} -730 130 0 0 {name=xr_z[1:0]}
C {devices/lab_pin.sym} -690 150 3 0 {name=l43 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -730 130 0 0 {name=l44 sig_type=std_logic lab=LPI,RZ[1]}
C {devices/lab_pin.sym} -650 130 2 0 {name=l45 sig_type=std_logic lab=RZ[1],LPZ}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} -350 -130 0 0 {name=xn_su0}
C {devices/lab_pin.sym} -350 -130 0 0 {name=l46 sig_type=std_logic lab=VR1}
C {devices/lab_pin.sym} -310 -160 1 0 {name=l47 sig_type=std_logic lab=VR1}
C {devices/lab_pin.sym} -310 -100 3 0 {name=l48 sig_type=std_logic lab=VD2}
C {devices/lab_pin.sym} -310 -130 2 0 {name=l49 sig_type=std_logic lab=VSS}
T {Amplifier} -260 -710 0 0 0.4 0.4 {}
C {REY_TEMP_SKY130A/REYTEMP_OTA.sym} 0 -450 0 0 {name=xota0}
C {devices/lab_pin.sym} -150 -620 0 0 {name=l50 sig_type=std_logic lab=VR1}
C {devices/lab_pin.sym} -150 -600 0 0 {name=l51 sig_type=std_logic lab=VC}
C {devices/lab_pin.sym} -150 -580 0 0 {name=l52 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -150 -560 0 0 {name=l53 sig_type=std_logic lab=CHOP_N}
C {devices/lab_pin.sym} -150 -520 0 0 {name=l54 sig_type=std_logic lab=PWRUP_1V8}
C {devices/lab_pin.sym} -150 -500 0 0 {name=l55 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} -150 -540 0 0 {name=l56 sig_type=std_logic lab=VTAIL}
C {devices/lab_pin.sym} 150 -620 2 0 {name=l57 sig_type=std_logic lab=LPO}
C {devices/lab_pin.sym} 150 -600 2 0 {name=l58 sig_type=std_logic lab=VCP}
C {devices/lab_pin.sym} -150 -480 0 0 {name=l59 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} -150 -460 0 0 {name=l60 sig_type=std_logic lab=VSS}
T {Selects the current: no switch stands in the way of Delta V} 360 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_NCH_11C5F0.sym} 420 -560 0 0 {name=xn_sel1}
C {devices/lab_pin.sym} 420 -560 0 0 {name=l61 sig_type=std_logic lab=SEL_N}
C {devices/lab_pin.sym} 460 -590 1 0 {name=l62 sig_type=std_logic lab=VB2}
C {devices/lab_pin.sym} 460 -530 3 0 {name=l63 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 460 -560 2 0 {name=l64 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} 680 -560 0 0 {name=xp_sel1}
C {devices/lab_pin.sym} 680 -560 0 0 {name=l65 sig_type=std_logic lab=SEL_N}
C {devices/lab_pin.sym} 720 -590 1 0 {name=l66 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 720 -530 3 0 {name=l67 sig_type=std_logic lab=VB2}
C {devices/lab_pin.sym} 720 -560 2 0 {name=l68 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_NCH_11C5F0.sym} 940 -560 0 0 {name=xn_sel2}
C {devices/lab_pin.sym} 940 -560 0 0 {name=l69 sig_type=std_logic lab=SEL}
C {devices/lab_pin.sym} 980 -590 1 0 {name=l70 sig_type=std_logic lab=RB0}
C {devices/lab_pin.sym} 980 -530 3 0 {name=l71 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 980 -560 2 0 {name=l72 sig_type=std_logic lab=VSS}
T {Swap} 1360 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 1420 -560 0 0 {name=xn_swp0}
C {devices/lab_pin.sym} 1420 -560 0 0 {name=l73 sig_type=std_logic lab=SWAP_N}
C {devices/lab_pin.sym} 1460 -590 1 0 {name=l74 sig_type=std_logic lab=I0}
C {devices/lab_pin.sym} 1460 -530 3 0 {name=l75 sig_type=std_logic lab=VR1}
C {devices/lab_pin.sym} 1460 -560 2 0 {name=l76 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 1660 -560 0 0 {name=xn_swp1}
C {devices/lab_pin.sym} 1660 -560 0 0 {name=l77 sig_type=std_logic lab=SWAP_N}
C {devices/lab_pin.sym} 1700 -590 1 0 {name=l78 sig_type=std_logic lab=I1}
C {devices/lab_pin.sym} 1700 -530 3 0 {name=l79 sig_type=std_logic lab=IT}
C {devices/lab_pin.sym} 1700 -560 2 0 {name=l80 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 1420 -350 0 0 {name=xn_swp2}
C {devices/lab_pin.sym} 1420 -350 0 0 {name=l81 sig_type=std_logic lab=SWAP}
C {devices/lab_pin.sym} 1460 -380 1 0 {name=l82 sig_type=std_logic lab=I0}
C {devices/lab_pin.sym} 1460 -320 3 0 {name=l83 sig_type=std_logic lab=IT}
C {devices/lab_pin.sym} 1460 -350 2 0 {name=l84 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 1660 -350 0 0 {name=xn_swp3}
C {devices/lab_pin.sym} 1660 -350 0 0 {name=l85 sig_type=std_logic lab=SWAP}
C {devices/lab_pin.sym} 1700 -380 1 0 {name=l86 sig_type=std_logic lab=I1}
C {devices/lab_pin.sym} 1700 -320 3 0 {name=l87 sig_type=std_logic lab=VR1}
C {devices/lab_pin.sym} 1700 -350 2 0 {name=l88 sig_type=std_logic lab=VSS}
T {Tail of the amplifier} 1360 -160 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_11C5F0.sym} 1420 -20 0 0 {name=xp_tail0}
C {devices/lab_pin.sym} 1420 -20 0 0 {name=l89 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 1460 -50 1 0 {name=l90 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1460 10 3 0 {name=l91 sig_type=std_logic lab=VDS}
C {devices/lab_pin.sym} 1460 -20 2 0 {name=l92 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_RES_36C2F0.sym} 1720 -20 0 0 {name=xr_tail[1:0]}
C {devices/lab_pin.sym} 1760 0 3 0 {name=l93 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 1720 -20 0 0 {name=l94 sig_type=std_logic lab=VDS,RT[1]}
C {devices/lab_pin.sym} 1800 -20 2 0 {name=l95 sig_type=std_logic lab=RT[1],VTAIL}
T {Startup} 360 -430 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} 420 -290 0 0 {name=xp_su1}
C {devices/lab_pin.sym} 420 -290 0 0 {name=l96 sig_type=std_logic lab=VSU}
C {devices/lab_pin.sym} 460 -320 1 0 {name=l97 sig_type=std_logic lab=VDS}
C {devices/lab_pin.sym} 460 -260 3 0 {name=l98 sig_type=std_logic lab=VSU}
C {devices/lab_pin.sym} 460 -290 2 0 {name=l99 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} 680 -290 0 0 {name=xp_su2}
C {devices/lab_pin.sym} 680 -290 0 0 {name=l100 sig_type=std_logic lab=VC}
C {devices/lab_pin.sym} 720 -320 1 0 {name=l101 sig_type=std_logic lab=VSU}
C {devices/lab_pin.sym} 720 -260 3 0 {name=l102 sig_type=std_logic lab=VC}
C {devices/lab_pin.sym} 720 -290 2 0 {name=l103 sig_type=std_logic lab=VDD_1V8}
T {Always off: a drain on the gates of the mirror, and fill} 2120 -710 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} 2180 -560 0 0 {name=xp_tie1}
C {devices/lab_pin.sym} 2180 -560 0 0 {name=l104 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2220 -590 1 0 {name=l105 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2220 -530 3 0 {name=l106 sig_type=std_logic lab=LPI}
C {devices/lab_pin.sym} 2220 -560 2 0 {name=l107 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} 2420 -560 0 0 {name=xp_tie2}
C {devices/lab_pin.sym} 2420 -560 0 0 {name=l108 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2460 -590 1 0 {name=l109 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2460 -530 3 0 {name=l110 sig_type=std_logic lab=LPI}
C {devices/lab_pin.sym} 2460 -560 2 0 {name=l111 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_4C1F2.sym} 2180 -310 0 0 {name=xfill_cas1_0}
C {devices/lab_pin.sym} 2180 -310 0 0 {name=l112 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2220 -340 1 0 {name=l113 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2220 -280 3 0 {name=l114 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2220 -310 2 0 {name=l115 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_4C1F2.sym} 2420 -310 0 0 {name=xfill_cas2_0}
C {devices/lab_pin.sym} 2420 -310 0 0 {name=l116 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2460 -340 1 0 {name=l117 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2460 -280 3 0 {name=l118 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2460 -310 2 0 {name=l119 sig_type=std_logic lab=VDD_1V8}
C {REY_ATR_SKY130A/REYATR_PCH_2C5F0.sym} 2660 -310 0 0 {name=xfill_start[2:0]}
C {devices/lab_pin.sym} 2660 -310 0 0 {name=l120 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2700 -340 1 0 {name=l121 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2700 -280 3 0 {name=l122 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 2700 -310 2 0 {name=l123 sig_type=std_logic lab=VDD_1V8}
T {Compensation} 360 -160 0 0 0.4 0.4 {}
C {REY_ATR_SKY130A/REYATR_CAPX1.sym} 460 -20 0 0 {name=xc_lpa[7:0]}
C {devices/lab_pin.sym} 460 -80 1 0 {name=l124 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 460 -10 3 0 {name=l125 sig_type=std_logic lab=LPZ}
C {REY_ATR_SKY130A/REYATR_CAPX1.sym} 460 140 0 0 {name=xc_lpb[2:0]}
C {devices/lab_pin.sym} 460 80 1 0 {name=l126 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 460 150 3 0 {name=l127 sig_type=std_logic lab=LPZ}
C {REY_TR_SKY130A/REYTR_TAPCELLB_CV.sym} 1020 140 0 0 {name=xtap_c[15:0]}
C {devices/lab_pin.sym} 1020 120 1 0 {name=l128 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1020 160 3 0 {name=l129 sig_type=std_logic lab=VSS}
C {REY_TEMP_SKY130A/REYTEMP_TAPPD.sym} 1280 140 0 0 {name=xtap_vsu}
C {devices/lab_pin.sym} 1130 70 0 0 {name=l130 sig_type=std_logic lab=VSU}
C {devices/lab_pin.sym} 1130 90 0 0 {name=l131 sig_type=std_logic lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 1130 110 0 0 {name=l132 sig_type=std_logic lab=VDD_1V8}
C {devices/lab_pin.sym} 1130 130 0 0 {name=l133 sig_type=std_logic lab=VSS}
C {REY_ATR_SKY130A/REYATR_CAPX1.sym} 720 -20 0 0 {name=xc_vdt[23:0]}
C {devices/lab_pin.sym} 720 -80 1 0 {name=l134 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 720 -10 3 0 {name=l135 sig_type=std_logic lab=VD2}
C {REY_ATR_SKY130A/REYATR_CAPX1.sym} 720 300 0 0 {name=xc_vdb[8:0]}
C {devices/lab_pin.sym} 720 240 1 0 {name=l136 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} 720 310 3 0 {name=l137 sig_type=std_logic lab=VD2}
P 4 5 -1540 -860 2820 -860 2820 400 -1540 400 -1540 -860 {dash=4}
