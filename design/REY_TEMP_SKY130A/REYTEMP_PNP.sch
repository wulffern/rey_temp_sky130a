v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {REYTEMP_PNP: one bipolar on the 8 um grid} -1450 -820 0 0 0.5 0.5 {}
C {devices/iopin.sym} -1400 -740 0 0 {name=p0 lab=E}
C {devices/ipin.sym} -1240 -740 0 0 {name=p1 lab=B}
C {devices/ipin.sym} -1080 -740 0 0 {name=p2 lab=VSS}
C {sky130_fd_pr/pnp_05v5.sym} -1250 -500 0 0 {name=Q1 model=pnp_05v5_W3p40L3p40 spiceprefix=X m=1}
C {devices/lab_pin.sym} -1230 -530 1 0 {name=l1 sig_type=std_logic lab=E}
C {devices/lab_pin.sym} -1270 -500 0 0 {name=l2 sig_type=std_logic lab=B}
C {devices/lab_pin.sym} -1230 -470 3 0 {name=l3 sig_type=std_logic lab=VSS}
P 4 5 -1490 -860 -890 -860 -890 -380 -1490 -380 -1490 -860 {dash=4}
