v {xschem version=3.0.0 file_version=1.2 }
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 0 0 0 {name=p0 lab=IBC<0>}
C {devices/iopin.sym} 0 20 0 0 {name=p1 lab=IBC<1>}
C {devices/iopin.sym} 0 40 0 0 {name=p2 lab=IT}
C {devices/iopin.sym} 0 60 0 0 {name=p3 lab=OSC}
C {devices/iopin.sym} 0 80 0 0 {name=p4 lab=PWRUP_B}
C {devices/iopin.sym} 0 100 0 0 {name=p5 lab=PWRUP_N}
C {devices/iopin.sym} 0 120 0 0 {name=p6 lab=VC}
C {devices/iopin.sym} 0 140 0 0 {name=p7 lab=VDD_1V8}
C {devices/iopin.sym} 0 160 0 0 {name=p8 lab=VSS}
C {REY_TEMP_SKY130A/REYTEMP_OSC.sym} 400 0 0 0 {name=Xxosc0}
N 230.0 -130.0 250.0 -130.0 {lab=IT}
C {devices/lab_pin.sym} 230.0 -130.0 0 0 {name=l0 sig_type=std_logic lab=IT }
N 230.0 -110.0 250.0 -110.0 {lab=IBC[1:0]}
C {devices/lab_pin.sym} 230.0 -110.0 0 0 {name=l1 sig_type=std_logic lab=IBC[1:0] }
N 230.0 -90.0 250.0 -90.0 {lab=VC}
C {devices/lab_pin.sym} 230.0 -90.0 0 0 {name=l2 sig_type=std_logic lab=VC }
N 230.0 -70.0 250.0 -70.0 {lab=PWRUP_B}
C {devices/lab_pin.sym} 230.0 -70.0 0 0 {name=l3 sig_type=std_logic lab=PWRUP_B }
N 230.0 -50.0 250.0 -50.0 {lab=PWRUP_N}
C {devices/lab_pin.sym} 230.0 -50.0 0 0 {name=l4 sig_type=std_logic lab=PWRUP_N }
N 230.0 -30.0 250.0 -30.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 230.0 -30.0 0 0 {name=l5 sig_type=std_logic lab=VDD_1V8 }
N 230.0 -10.0 250.0 -10.0 {lab=VSS}
C {devices/lab_pin.sym} 230.0 -10.0 0 0 {name=l6 sig_type=std_logic lab=VSS }
N 570.0 -130.0 550.0 -130.0 {lab=OSC}
C {devices/lab_pin.sym} 570.0 -130.0 2 0 {name=l7 sig_type=std_logic lab=OSC }
