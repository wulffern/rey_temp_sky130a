v {xschem version=3.0.0 file_version=1.2 }
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 0 0 0 {name=p0 lab=CHOP_B}
C {devices/iopin.sym} 0 20 0 0 {name=p1 lab=CHOP_N}
C {devices/iopin.sym} 0 40 0 0 {name=p2 lab=IBC<0>}
C {devices/iopin.sym} 0 60 0 0 {name=p3 lab=IBC<1>}
C {devices/iopin.sym} 0 80 0 0 {name=p4 lab=IT}
C {devices/iopin.sym} 0 100 0 0 {name=p5 lab=PWRUP_B}
C {devices/iopin.sym} 0 120 0 0 {name=p6 lab=PWRUP_N}
C {devices/iopin.sym} 0 140 0 0 {name=p7 lab=SEL_B}
C {devices/iopin.sym} 0 160 0 0 {name=p8 lab=SEL_N}
C {devices/iopin.sym} 0 180 0 0 {name=p9 lab=SWAP_B}
C {devices/iopin.sym} 0 200 0 0 {name=p10 lab=SWAP_N}
C {devices/iopin.sym} 0 220 0 0 {name=p11 lab=VC}
C {devices/iopin.sym} 0 240 0 0 {name=p12 lab=VDD_1V8}
C {devices/iopin.sym} 0 260 0 0 {name=p13 lab=VSS}
C {REY_TEMP_SKY130A/REYTEMP_BIAS.sym} 400 0 0 0 {name=Xxbias0}
N 230.0 -210.0 250.0 -210.0 {lab=PWRUP_B}
C {devices/lab_pin.sym} 230.0 -210.0 0 0 {name=l0 sig_type=std_logic lab=PWRUP_B }
N 230.0 -190.0 250.0 -190.0 {lab=PWRUP_N}
C {devices/lab_pin.sym} 230.0 -190.0 0 0 {name=l1 sig_type=std_logic lab=PWRUP_N }
N 230.0 -170.0 250.0 -170.0 {lab=SEL_B}
C {devices/lab_pin.sym} 230.0 -170.0 0 0 {name=l2 sig_type=std_logic lab=SEL_B }
N 230.0 -150.0 250.0 -150.0 {lab=SEL_N}
C {devices/lab_pin.sym} 230.0 -150.0 0 0 {name=l3 sig_type=std_logic lab=SEL_N }
N 230.0 -130.0 250.0 -130.0 {lab=CHOP_B}
C {devices/lab_pin.sym} 230.0 -130.0 0 0 {name=l4 sig_type=std_logic lab=CHOP_B }
N 230.0 -110.0 250.0 -110.0 {lab=CHOP_N}
C {devices/lab_pin.sym} 230.0 -110.0 0 0 {name=l5 sig_type=std_logic lab=CHOP_N }
N 230.0 -90.0 250.0 -90.0 {lab=SWAP_B}
C {devices/lab_pin.sym} 230.0 -90.0 0 0 {name=l6 sig_type=std_logic lab=SWAP_B }
N 230.0 -70.0 250.0 -70.0 {lab=SWAP_N}
C {devices/lab_pin.sym} 230.0 -70.0 0 0 {name=l7 sig_type=std_logic lab=SWAP_N }
N 230.0 -50.0 250.0 -50.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 230.0 -50.0 0 0 {name=l8 sig_type=std_logic lab=VDD_1V8 }
N 230.0 -30.0 250.0 -30.0 {lab=VSS}
C {devices/lab_pin.sym} 230.0 -30.0 0 0 {name=l9 sig_type=std_logic lab=VSS }
N 230.0 -10.0 250.0 -10.0 {lab=LPI}
C {devices/lab_pin.sym} 230.0 -10.0 0 0 {name=l10 sig_type=std_logic lab=LPI }
N 570.0 -210.0 550.0 -210.0 {lab=IT}
C {devices/lab_pin.sym} 570.0 -210.0 2 0 {name=l11 sig_type=std_logic lab=IT }
N 570.0 -190.0 550.0 -190.0 {lab=IBC[1:0]}
C {devices/lab_pin.sym} 570.0 -190.0 2 0 {name=l12 sig_type=std_logic lab=IBC[1:0] }
N 570.0 -170.0 550.0 -170.0 {lab=VC}
C {devices/lab_pin.sym} 570.0 -170.0 2 0 {name=l13 sig_type=std_logic lab=VC }
N 570.0 -150.0 550.0 -150.0 {lab=LPI}
C {devices/lab_pin.sym} 570.0 -150.0 2 0 {name=l14 sig_type=std_logic lab=LPI }
