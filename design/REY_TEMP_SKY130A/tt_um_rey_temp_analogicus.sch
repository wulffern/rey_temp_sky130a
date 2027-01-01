v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {tt_um_rey_temp_analogicus: REY_TEMP and its control in a Tiny Tapeout tile} -1450 -820 0 0 0.5 0.5 {}
C {devices/opin.sym} -1400 -740 0 0 {name=p0 lab=uio_oe[7:0]}
C {devices/ipin.sym} -1200 -740 0 0 {name=p1 lab=VDPWR}
C {devices/ipin.sym} -1040 -740 0 0 {name=p2 lab=VGND}
C {devices/ipin.sym} -880 -740 0 0 {name=p3 lab=ui_in[7:0]}
C {devices/ipin.sym} -720 -740 0 0 {name=p4 lab=uio_in[7:0]}
C {devices/ipin.sym} -560 -740 0 0 {name=p5 lab=ena}
C {devices/ipin.sym} -400 -740 0 0 {name=p6 lab=rst_n}
C {devices/ipin.sym} -240 -740 0 0 {name=p7 lab=clk}
C {devices/opin.sym} -80 -740 0 0 {name=p8 lab=uo_out[7:0]}
C {devices/opin.sym} 80 -740 0 0 {name=p9 lab=uio_out[7:0]}
C {REY_TEMP_SKY130A/REYTEMP_CTRL.sym} -1100 -300 0 0 {name=x2}
C {devices/lab_pin.sym} -1250 -330 0 0 {name=l1 sig_type=std_logic lab=VDPWR}
C {devices/lab_pin.sym} -1250 -310 0 0 {name=l2 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} -1250 -430 0 0 {name=l3 sig_type=std_logic lab=ui_in[0]}
C {devices/lab_pin.sym} -1250 -490 0 0 {name=l4 sig_type=std_logic lab=ui_in[2]}
C {devices/lab_pin.sym} -1250 -350 0 0 {name=l5 sig_type=std_logic lab=ui_in[3]}
C {devices/lab_pin.sym} -1250 -390 0 0 {name=l6 sig_type=std_logic lab=ui_in[4]}
C {devices/lab_pin.sym} -1250 -530 0 0 {name=l7 sig_type=std_logic lab=ui_in[5]}
C {devices/lab_pin.sym} -1250 -370 0 0 {name=l8 sig_type=std_logic lab=ui_in[6]}
C {devices/lab_pin.sym} -1250 -450 0 0 {name=l9 sig_type=std_logic lab=ui_in[7]}
C {devices/lab_pin.sym} -1250 -470 0 0 {name=l10 sig_type=std_logic lab=clk}
C {devices/lab_pin.sym} -1250 -410 0 0 {name=l11 sig_type=std_logic lab=rst_n}
C {devices/lab_pin.sym} -1250 -510 0 0 {name=l12 sig_type=std_logic lab=uo_out[1]}
C {devices/lab_pin.sym} -950 -530 2 0 {name=l13 sig_type=std_logic lab=uo_out[2]}
C {devices/lab_pin.sym} -950 -490 2 0 {name=l14 sig_type=std_logic lab=uo_out[3]}
C {devices/lab_pin.sym} -950 -470 2 0 {name=l15 sig_type=std_logic lab=PWRUP}
C {devices/lab_pin.sym} -950 -510 2 0 {name=l16 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -950 -430 2 0 {name=l17 sig_type=std_logic lab=SWAP}
C {devices/lab_pin.sym} -950 -450 2 0 {name=l18 sig_type=std_logic lab=SD}
C {devices/lab_pin.sym} -950 -390 2 0 {name=l19 sig_type=std_logic lab=uo_out[7:4]}
C {devices/lab_pin.sym} -950 -410 2 0 {name=l20 sig_type=std_logic lab=uio_out[7:0]}
C {devices/lab_pin.sym} -950 -370 2 0 {name=l21 sig_type=std_logic lab=uio_oe[7:0]}
C {REY_TEMP_SKY130A/REY_TEMP.sym} -400 -300 0 0 {name=x1}
C {devices/lab_pin.sym} -550 -330 0 0 {name=l22 sig_type=std_logic lab=VDPWR}
C {devices/lab_pin.sym} -550 -310 0 0 {name=l23 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} -550 -450 0 0 {name=l24 sig_type=std_logic lab=PWRUP}
C {devices/lab_pin.sym} -550 -430 0 0 {name=l25 sig_type=std_logic lab=ui_in[1]}
C {devices/lab_pin.sym} -550 -410 0 0 {name=l26 sig_type=std_logic lab=CHOP}
C {devices/lab_pin.sym} -550 -390 0 0 {name=l27 sig_type=std_logic lab=SWAP}
C {devices/lab_pin.sym} -550 -370 0 0 {name=l28 sig_type=std_logic lab=SD}
C {devices/lab_pin.sym} -550 -350 0 0 {name=l29 sig_type=std_logic lab=clk}
C {devices/lab_pin.sym} -250 -450 2 0 {name=l30 sig_type=std_logic lab=uo_out[0]}
C {devices/lab_pin.sym} -250 -430 2 0 {name=l31 sig_type=std_logic lab=uo_out[1]}
T {Antenna diode. The other inputs have theirs in REYTEMP_CTRL} -1400 80 0 0 0.4 0.4 {}
C {sky130_fd_pr/diode.sym} -1300 210 0 0 {name=D0 model=diode_pw2nd_05v5 area=2.025e11 perim=1.8e6 spiceprefix=X}
C {devices/lab_pin.sym} -1300 240 3 0 {name=l32 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} -1300 180 1 0 {name=l33 sig_type=std_logic lab=ui_in[1]}
P 4 5 -1490 -860 240 -860 240 340 -1490 340 -1490 -860 {dash=4}
