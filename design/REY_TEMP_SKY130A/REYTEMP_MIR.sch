v {xschem version=3.0.0 file_version=1.2 }
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 0 0 0 {name=p0 lab=I0}
C {devices/iopin.sym} 0 20 0 0 {name=p1 lab=I1}
C {devices/iopin.sym} 0 40 0 0 {name=p2 lab=IBC<0>}
C {devices/iopin.sym} 0 60 0 0 {name=p3 lab=IBC<1>}
C {devices/iopin.sym} 0 80 0 0 {name=p4 lab=LPI}
C {devices/iopin.sym} 0 100 0 0 {name=p5 lab=PWRUP_N_1V8}
C {devices/iopin.sym} 0 120 0 0 {name=p6 lab=SEL_N}
C {devices/iopin.sym} 0 140 0 0 {name=p7 lab=VB2}
C {devices/iopin.sym} 0 160 0 0 {name=p8 lab=VC}
C {devices/iopin.sym} 0 180 0 0 {name=p9 lab=VCP}
C {devices/iopin.sym} 0 200 0 0 {name=p10 lab=VDD_1V8}
C {devices/iopin.sym} 0 220 0 0 {name=p11 lab=VDS}
C {devices/iopin.sym} 0 240 0 0 {name=p12 lab=VSU}
C {REY_TEMP_SKY130A/REYTEMP_MIR_CAS1.sym} 400 0 0 0 {name=Xxcas1}
N 360.0 0.0 380.0 0.0 {lab=I0}
C {devices/lab_pin.sym} 360.0 0.0 0 0 {name=l0 sig_type=std_logic lab=I0 }
N 360.0 20.0 380.0 20.0 {lab=IBC<0>}
C {devices/lab_pin.sym} 360.0 20.0 0 0 {name=l1 sig_type=std_logic lab=IBC<0> }
N 360.0 40.0 380.0 40.0 {lab=SA}
C {devices/lab_pin.sym} 360.0 40.0 0 0 {name=l2 sig_type=std_logic lab=SA }
N 360.0 60.0 380.0 60.0 {lab=SB0}
C {devices/lab_pin.sym} 360.0 60.0 0 0 {name=l3 sig_type=std_logic lab=SB0 }
N 360.0 80.0 380.0 80.0 {lab=SC<0>}
C {devices/lab_pin.sym} 360.0 80.0 0 0 {name=l4 sig_type=std_logic lab=SC<0> }
N 360.0 100.0 380.0 100.0 {lab=VC}
C {devices/lab_pin.sym} 360.0 100.0 0 0 {name=l5 sig_type=std_logic lab=VC }
N 360.0 120.0 380.0 120.0 {lab=VCP}
C {devices/lab_pin.sym} 360.0 120.0 0 0 {name=l6 sig_type=std_logic lab=VCP }
N 360.0 140.0 380.0 140.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 360.0 140.0 0 0 {name=l7 sig_type=std_logic lab=VDD_1V8 }
C {REY_TEMP_SKY130A/REYTEMP_MIR_SRC1.sym} 400 260 0 0 {name=Xxsrc1}
N 360.0 260.0 380.0 260.0 {lab=LPI}
C {devices/lab_pin.sym} 360.0 260.0 0 0 {name=l8 sig_type=std_logic lab=LPI }
N 360.0 280.0 380.0 280.0 {lab=SA}
C {devices/lab_pin.sym} 360.0 280.0 0 0 {name=l9 sig_type=std_logic lab=SA }
N 360.0 300.0 380.0 300.0 {lab=SB0}
C {devices/lab_pin.sym} 360.0 300.0 0 0 {name=l10 sig_type=std_logic lab=SB0 }
N 360.0 320.0 380.0 320.0 {lab=SC<0>}
C {devices/lab_pin.sym} 360.0 320.0 0 0 {name=l11 sig_type=std_logic lab=SC<0> }
N 360.0 340.0 380.0 340.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 360.0 340.0 0 0 {name=l12 sig_type=std_logic lab=VDD_1V8 }
C {REY_TEMP_SKY130A/REYTEMP_MIR_SRC2.sym} 400 460 0 0 {name=Xxsrc2}
N 360.0 460.0 380.0 460.0 {lab=LPI}
C {devices/lab_pin.sym} 360.0 460.0 0 0 {name=l13 sig_type=std_logic lab=LPI }
N 360.0 480.0 380.0 480.0 {lab=SA}
C {devices/lab_pin.sym} 360.0 480.0 0 0 {name=l14 sig_type=std_logic lab=SA }
N 360.0 500.0 380.0 500.0 {lab=SB1}
C {devices/lab_pin.sym} 360.0 500.0 0 0 {name=l15 sig_type=std_logic lab=SB1 }
N 360.0 520.0 380.0 520.0 {lab=SC<1>}
C {devices/lab_pin.sym} 360.0 520.0 0 0 {name=l16 sig_type=std_logic lab=SC<1> }
N 360.0 540.0 380.0 540.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 360.0 540.0 0 0 {name=l17 sig_type=std_logic lab=VDD_1V8 }
C {REY_TEMP_SKY130A/REYTEMP_MIR_CAS2.sym} 400 660 0 0 {name=Xxcas2}
N 360.0 660.0 380.0 660.0 {lab=I1}
C {devices/lab_pin.sym} 360.0 660.0 0 0 {name=l18 sig_type=std_logic lab=I1 }
N 360.0 680.0 380.0 680.0 {lab=IBC<1>}
C {devices/lab_pin.sym} 360.0 680.0 0 0 {name=l19 sig_type=std_logic lab=IBC<1> }
N 360.0 700.0 380.0 700.0 {lab=SA}
C {devices/lab_pin.sym} 360.0 700.0 0 0 {name=l20 sig_type=std_logic lab=SA }
N 360.0 720.0 380.0 720.0 {lab=SB1}
C {devices/lab_pin.sym} 360.0 720.0 0 0 {name=l21 sig_type=std_logic lab=SB1 }
N 360.0 740.0 380.0 740.0 {lab=SC<1>}
C {devices/lab_pin.sym} 360.0 740.0 0 0 {name=l22 sig_type=std_logic lab=SC<1> }
N 360.0 760.0 380.0 760.0 {lab=VC}
C {devices/lab_pin.sym} 360.0 760.0 0 0 {name=l23 sig_type=std_logic lab=VC }
N 360.0 780.0 380.0 780.0 {lab=VCP}
C {devices/lab_pin.sym} 360.0 780.0 0 0 {name=l24 sig_type=std_logic lab=VCP }
N 360.0 800.0 380.0 800.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 360.0 800.0 0 0 {name=l25 sig_type=std_logic lab=VDD_1V8 }
C {REY_TEMP_SKY130A/REYTEMP_MIR_START.sym} 400 920 0 0 {name=Xxstart}
N 360.0 920.0 380.0 920.0 {lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 360.0 920.0 0 0 {name=l26 sig_type=std_logic lab=PWRUP_N_1V8 }
N 360.0 940.0 380.0 940.0 {lab=SEL_N}
C {devices/lab_pin.sym} 360.0 940.0 0 0 {name=l27 sig_type=std_logic lab=SEL_N }
N 360.0 960.0 380.0 960.0 {lab=VB2}
C {devices/lab_pin.sym} 360.0 960.0 0 0 {name=l28 sig_type=std_logic lab=VB2 }
N 360.0 980.0 380.0 980.0 {lab=VC}
C {devices/lab_pin.sym} 360.0 980.0 0 0 {name=l29 sig_type=std_logic lab=VC }
N 360.0 1000.0 380.0 1000.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 360.0 1000.0 0 0 {name=l30 sig_type=std_logic lab=VDD_1V8 }
N 360.0 1020.0 380.0 1020.0 {lab=VDS}
C {devices/lab_pin.sym} 360.0 1020.0 0 0 {name=l31 sig_type=std_logic lab=VDS }
N 360.0 1040.0 380.0 1040.0 {lab=VSU}
C {devices/lab_pin.sym} 360.0 1040.0 0 0 {name=l32 sig_type=std_logic lab=VSU }
