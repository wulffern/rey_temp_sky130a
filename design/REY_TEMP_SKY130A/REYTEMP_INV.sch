v {xschem version=3.0.0 file_version=1.2 }
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 0 0 0 {name=p0 lab=CHOP_1V8}
C {devices/iopin.sym} 0 20 0 0 {name=p1 lab=CHOP_B}
C {devices/iopin.sym} 0 40 0 0 {name=p2 lab=CHOP_N}
C {devices/iopin.sym} 0 60 0 0 {name=p3 lab=PWRUP_1V8}
C {devices/iopin.sym} 0 80 0 0 {name=p4 lab=PWRUP_B}
C {devices/iopin.sym} 0 100 0 0 {name=p5 lab=PWRUP_N}
C {devices/iopin.sym} 0 120 0 0 {name=p6 lab=SEL_B}
C {devices/iopin.sym} 0 140 0 0 {name=p7 lab=SEL_N}
C {devices/iopin.sym} 0 160 0 0 {name=p8 lab=SEL_REF_1V8}
C {devices/iopin.sym} 0 180 0 0 {name=p9 lab=SWAP_1V8}
C {devices/iopin.sym} 0 200 0 0 {name=p10 lab=SWAP_B}
C {devices/iopin.sym} 0 220 0 0 {name=p11 lab=SWAP_N}
C {devices/iopin.sym} 0 240 0 0 {name=p12 lab=VDD_1V8}
C {devices/iopin.sym} 0 260 0 0 {name=p13 lab=VSS}
C {REY_TR_SKY130A/REYTR_IVX1_CV.sym} 400 0 0 0 {name=Xxinva0}
N 380.0 0.0 400.0 0.0 {lab=PWRUP_1V8}
C {devices/lab_pin.sym} 380.0 0.0 0 0 {name=l0 sig_type=std_logic lab=PWRUP_1V8 }
N 500.0 0.0 480.0 0.0 {lab=PWRUP_N}
C {devices/lab_pin.sym} 500.0 0.0 2 0 {name=l1 sig_type=std_logic lab=PWRUP_N }
N 440.0 -60.0 440.0 -40.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 440.0 -60.0 1 0 {name=l2 sig_type=std_logic lab=VDD_1V8 }
N 440.0 60.0 440.0 40.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 60.0 3 0 {name=l3 sig_type=std_logic lab=VSS }
C {REY_TR_SKY130A/REYTR_IVX1_CV.sym} 400 190 0 0 {name=Xxinva1}
N 380.0 190.0 400.0 190.0 {lab=PWRUP_N}
C {devices/lab_pin.sym} 380.0 190.0 0 0 {name=l4 sig_type=std_logic lab=PWRUP_N }
N 500.0 190.0 480.0 190.0 {lab=PWRUP_B}
C {devices/lab_pin.sym} 500.0 190.0 2 0 {name=l5 sig_type=std_logic lab=PWRUP_B }
N 440.0 130.0 440.0 150.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 440.0 130.0 1 0 {name=l6 sig_type=std_logic lab=VDD_1V8 }
N 440.0 250.0 440.0 230.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 250.0 3 0 {name=l7 sig_type=std_logic lab=VSS }
C {REY_TR_SKY130A/REYTR_IVX1_CV.sym} 400 380 0 0 {name=Xxinva2}
N 380.0 380.0 400.0 380.0 {lab=SEL_REF_1V8}
C {devices/lab_pin.sym} 380.0 380.0 0 0 {name=l8 sig_type=std_logic lab=SEL_REF_1V8 }
N 500.0 380.0 480.0 380.0 {lab=SEL_N}
C {devices/lab_pin.sym} 500.0 380.0 2 0 {name=l9 sig_type=std_logic lab=SEL_N }
N 440.0 320.0 440.0 340.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 440.0 320.0 1 0 {name=l10 sig_type=std_logic lab=VDD_1V8 }
N 440.0 440.0 440.0 420.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 440.0 3 0 {name=l11 sig_type=std_logic lab=VSS }
C {REY_TR_SKY130A/REYTR_IVX1_CV.sym} 400 570 0 0 {name=Xxinva3}
N 380.0 570.0 400.0 570.0 {lab=SEL_N}
C {devices/lab_pin.sym} 380.0 570.0 0 0 {name=l12 sig_type=std_logic lab=SEL_N }
N 500.0 570.0 480.0 570.0 {lab=SEL_B}
C {devices/lab_pin.sym} 500.0 570.0 2 0 {name=l13 sig_type=std_logic lab=SEL_B }
N 440.0 510.0 440.0 530.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 440.0 510.0 1 0 {name=l14 sig_type=std_logic lab=VDD_1V8 }
N 440.0 630.0 440.0 610.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 630.0 3 0 {name=l15 sig_type=std_logic lab=VSS }
C {REY_TR_SKY130A/REYTR_IVX1_CV.sym} 400 760 0 0 {name=Xxinvb0}
N 380.0 760.0 400.0 760.0 {lab=CHOP_1V8}
C {devices/lab_pin.sym} 380.0 760.0 0 0 {name=l16 sig_type=std_logic lab=CHOP_1V8 }
N 500.0 760.0 480.0 760.0 {lab=CHOP_N}
C {devices/lab_pin.sym} 500.0 760.0 2 0 {name=l17 sig_type=std_logic lab=CHOP_N }
N 440.0 700.0 440.0 720.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 440.0 700.0 1 0 {name=l18 sig_type=std_logic lab=VDD_1V8 }
N 440.0 820.0 440.0 800.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 820.0 3 0 {name=l19 sig_type=std_logic lab=VSS }
C {REY_TR_SKY130A/REYTR_IVX1_CV.sym} 400 950 0 0 {name=Xxinvb1}
N 380.0 950.0 400.0 950.0 {lab=CHOP_N}
C {devices/lab_pin.sym} 380.0 950.0 0 0 {name=l20 sig_type=std_logic lab=CHOP_N }
N 500.0 950.0 480.0 950.0 {lab=CHOP_B}
C {devices/lab_pin.sym} 500.0 950.0 2 0 {name=l21 sig_type=std_logic lab=CHOP_B }
N 440.0 890.0 440.0 910.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 440.0 890.0 1 0 {name=l22 sig_type=std_logic lab=VDD_1V8 }
N 440.0 1010.0 440.0 990.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 1010.0 3 0 {name=l23 sig_type=std_logic lab=VSS }
C {REY_TR_SKY130A/REYTR_IVX1_CV.sym} 900 0 0 0 {name=Xxinvb2}
N 880.0 0.0 900.0 0.0 {lab=SWAP_1V8}
C {devices/lab_pin.sym} 880.0 0.0 0 0 {name=l24 sig_type=std_logic lab=SWAP_1V8 }
N 1000.0 0.0 980.0 0.0 {lab=SWAP_N}
C {devices/lab_pin.sym} 1000.0 0.0 2 0 {name=l25 sig_type=std_logic lab=SWAP_N }
N 940.0 -60.0 940.0 -40.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 940.0 -60.0 1 0 {name=l26 sig_type=std_logic lab=VDD_1V8 }
N 940.0 60.0 940.0 40.0 {lab=VSS}
C {devices/lab_pin.sym} 940.0 60.0 3 0 {name=l27 sig_type=std_logic lab=VSS }
C {REY_TR_SKY130A/REYTR_IVX1_CV.sym} 900 190 0 0 {name=Xxinvb3}
N 880.0 190.0 900.0 190.0 {lab=SWAP_N}
C {devices/lab_pin.sym} 880.0 190.0 0 0 {name=l28 sig_type=std_logic lab=SWAP_N }
N 1000.0 190.0 980.0 190.0 {lab=SWAP_B}
C {devices/lab_pin.sym} 1000.0 190.0 2 0 {name=l29 sig_type=std_logic lab=SWAP_B }
N 940.0 130.0 940.0 150.0 {lab=VDD_1V8}
C {devices/lab_pin.sym} 940.0 130.0 1 0 {name=l30 sig_type=std_logic lab=VDD_1V8 }
N 940.0 250.0 940.0 230.0 {lab=VSS}
C {devices/lab_pin.sym} 940.0 250.0 3 0 {name=l31 sig_type=std_logic lab=VSS }
