v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {REYTEMP_BIP: Q1, and Q2 which is eight of them} -1450 -820 0 0 0.5 0.5 {}
C {devices/iopin.sym} -1400 -740 0 0 {name=p0 lab=VD1}
C {devices/iopin.sym} -1240 -740 0 0 {name=p1 lab=VD2}
C {devices/ipin.sym} -1080 -740 0 0 {name=p2 lab=VB2}
C {devices/ipin.sym} -920 -740 0 0 {name=p3 lab=VSS}
C {sky130_fd_pr/pnp_05v5.sym} -1250 -500 0 0 {name=Q1 model=pnp_05v5_W3p40L3p40 spiceprefix=X m=1}
C {devices/lab_pin.sym} -1230 -530 1 0 {name=l1 sig_type=std_logic lab=VD1}
C {devices/lab_pin.sym} -1270 -500 0 0 {name=l2 sig_type=std_logic lab=VSS}
C {devices/lab_pin.sym} -1230 -470 3 0 {name=l3 sig_type=std_logic lab=VSS}
C {sky130_fd_pr/pnp_05v5.sym} -950 -500 0 0 {name=Q2[7:0] model=pnp_05v5_W3p40L3p40 spiceprefix=X m=1}
C {devices/lab_pin.sym} -930 -530 1 0 {name=l4 sig_type=std_logic lab=VD2}
C {devices/lab_pin.sym} -970 -500 0 0 {name=l5 sig_type=std_logic lab=VB2}
C {devices/lab_pin.sym} -930 -470 3 0 {name=l6 sig_type=std_logic lab=VSS}
T {VB2 at VDD turns Q2 off} -1400 -400 0 0 0.3 0.3 {}
P 4 5 -1490 -860 -830 -860 -830 -340 -1490 -340 -1490 -860 {dash=4}
