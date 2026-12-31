v {xschem version=3.0.0 file_version=1.2 }
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 0 0 0 {name=p0 lab=CHOP}
C {devices/iopin.sym} 0 20 0 0 {name=p1 lab=CHOP_N}
C {devices/iopin.sym} 0 40 0 0 {name=p2 lab=LPO}
C {devices/iopin.sym} 0 60 0 0 {name=p3 lab=PWRUP_1V8}
C {devices/iopin.sym} 0 80 0 0 {name=p4 lab=PWRUP_N_1V8}
C {devices/iopin.sym} 0 100 0 0 {name=p5 lab=VC}
C {devices/iopin.sym} 0 120 0 0 {name=p6 lab=VCP}
C {devices/iopin.sym} 0 140 0 0 {name=p7 lab=VDD_1V8}
C {devices/iopin.sym} 0 160 0 0 {name=p8 lab=VR1}
C {devices/iopin.sym} 0 180 0 0 {name=p9 lab=VSS}
C {devices/iopin.sym} 0 200 0 0 {name=p10 lab=VTAIL}
C {REY_TEMP_SKY130A/REYTEMP_OTA.sym} 400 0 0 0 {name=Xxota0}
N 230.0 -170.0 250.0 -170.0 {lab=VR1}
C {devices/lab_pin.sym} 230.0 -170.0 0 0 {name=l0 sig_type=std_logic lab=VR1 }
N 230.0 -150.0 250.0 -150.0 {lab=VC}
C {devices/lab_pin.sym} 230.0 -150.0 0 0 {name=l1 sig_type=std_logic lab=VC }
N 230.0 -130.0 250.0 -130.0 {lab=CHOP}
C {devices/lab_pin.sym} 230.0 -130.0 0 0 {name=l2 sig_type=std_logic lab=CHOP }
N 230.0 -110.0 250.0 -110.0 {lab=CHOP_N}
C {devices/lab_pin.sym} 230.0 -110.0 0 0 {name=l3 sig_type=std_logic lab=CHOP_N }
N 230.0 -90.0 250.0 -90.0 {lab=VTAIL}
C {devices/lab_pin.sym} 230.0 -90.0 0 0 {name=l4 sig_type=std_logic lab=VTAIL }
N 230.0 -70.0 250.0 -70.0 {lab=PWRUP_1V8}
C {devices/lab_pin.sym} 230.0 -70.0 0 0 {name=l5 sig_type=std_logic lab=PWRUP_1V8 }
N 230.0 -50.0 250.0 -50.0 {lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 230.0 -50.0 0 0 {name=l6 sig_type=std_logic lab=PWRUP_N_1V8 }
N 230.0 -30.0 250.0 -30.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 230.0 -30.0 0 0 {name=l7 sig_type=std_logic lab=VDD_1V8 }
N 230.0 -10.0 250.0 -10.0 {lab=VSS}
C {devices/lab_pin.sym} 230.0 -10.0 0 0 {name=l8 sig_type=std_logic lab=VSS }
N 570.0 -170.0 550.0 -170.0 {lab=LPO}
C {devices/lab_pin.sym} 570.0 -170.0 2 0 {name=l9 sig_type=std_logic lab=LPO }
N 570.0 -150.0 550.0 -150.0 {lab=VCP}
C {devices/lab_pin.sym} 570.0 -150.0 2 0 {name=l10 sig_type=std_logic lab=VCP }
