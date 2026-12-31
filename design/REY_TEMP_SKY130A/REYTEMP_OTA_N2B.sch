v {xschem version=3.0.0 file_version=1.2 }
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 0 0 0 {name=p0 lab=CHOP}
C {devices/iopin.sym} 0 20 0 0 {name=p1 lab=CHOP_N}
C {devices/iopin.sym} 0 40 0 0 {name=p2 lab=D3}
C {devices/iopin.sym} 0 60 0 0 {name=p3 lab=GB}
C {devices/iopin.sym} 0 80 0 0 {name=p4 lab=OB}
C {devices/iopin.sym} 0 100 0 0 {name=p5 lab=PWRUP_N_1V8}
C {devices/iopin.sym} 0 120 0 0 {name=p6 lab=VBP}
C {devices/iopin.sym} 0 140 0 0 {name=p7 lab=VIN}
C {devices/iopin.sym} 0 160 0 0 {name=p8 lab=VIP}
C {devices/iopin.sym} 0 180 0 0 {name=p9 lab=VO}
C {devices/iopin.sym} 0 200 0 0 {name=p10 lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 400 0 0 0 {name=Xxfill_n2b_0}
N 440.0 -50.0 440.0 -30.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 -50.0 1 0 {name=l0 sig_type=std_logic lab=VSS }
N 380.0 0.0 400.0 0.0 {lab=VSS}
C {devices/lab_pin.sym} 380.0 0.0 0 0 {name=l1 sig_type=std_logic lab=VSS }
N 440.0 50.0 440.0 30.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 50.0 3 0 {name=l2 sig_type=std_logic lab=VSS }
N 460.0 0.0 440.0 0.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 0.0 2 0 {name=l3 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 400 170 0 0 {name=Xxn_cbd1}
N 440.0 120.0 440.0 140.0 {lab=D3}
C {devices/lab_pin.sym} 440.0 120.0 1 0 {name=l4 sig_type=std_logic lab=D3 }
N 380.0 170.0 400.0 170.0 {lab=D3}
C {devices/lab_pin.sym} 380.0 170.0 0 0 {name=l5 sig_type=std_logic lab=D3 }
N 440.0 220.0 440.0 200.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 220.0 3 0 {name=l6 sig_type=std_logic lab=VSS }
N 460.0 170.0 440.0 170.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 170.0 2 0 {name=l7 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 400 340 0 0 {name=Xxn_chi1}
N 440.0 290.0 440.0 310.0 {lab=VIP}
C {devices/lab_pin.sym} 440.0 290.0 1 0 {name=l8 sig_type=std_logic lab=VIP }
N 380.0 340.0 400.0 340.0 {lab=CHOP_N}
C {devices/lab_pin.sym} 380.0 340.0 0 0 {name=l9 sig_type=std_logic lab=CHOP_N }
N 440.0 390.0 440.0 370.0 {lab=GB}
C {devices/lab_pin.sym} 440.0 390.0 3 0 {name=l10 sig_type=std_logic lab=GB }
N 460.0 340.0 440.0 340.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 340.0 2 0 {name=l11 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 400 510 0 0 {name=Xxn_chi3}
N 440.0 460.0 440.0 480.0 {lab=VIN}
C {devices/lab_pin.sym} 440.0 460.0 1 0 {name=l12 sig_type=std_logic lab=VIN }
N 380.0 510.0 400.0 510.0 {lab=CHOP}
C {devices/lab_pin.sym} 380.0 510.0 0 0 {name=l13 sig_type=std_logic lab=CHOP }
N 440.0 560.0 440.0 540.0 {lab=GB}
C {devices/lab_pin.sym} 440.0 560.0 3 0 {name=l14 sig_type=std_logic lab=GB }
N 460.0 510.0 440.0 510.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 510.0 2 0 {name=l15 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 400 680 0 0 {name=Xxn_cho1}
N 440.0 630.0 440.0 650.0 {lab=OB}
C {devices/lab_pin.sym} 440.0 630.0 1 0 {name=l16 sig_type=std_logic lab=OB }
N 380.0 680.0 400.0 680.0 {lab=CHOP_N}
C {devices/lab_pin.sym} 380.0 680.0 0 0 {name=l17 sig_type=std_logic lab=CHOP_N }
N 440.0 730.0 440.0 710.0 {lab=VO}
C {devices/lab_pin.sym} 440.0 730.0 3 0 {name=l18 sig_type=std_logic lab=VO }
N 460.0 680.0 440.0 680.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 680.0 2 0 {name=l19 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 400 850 0 0 {name=Xxn_cho3}
N 440.0 800.0 440.0 820.0 {lab=OB}
C {devices/lab_pin.sym} 440.0 800.0 1 0 {name=l20 sig_type=std_logic lab=OB }
N 380.0 850.0 400.0 850.0 {lab=CHOP}
C {devices/lab_pin.sym} 380.0 850.0 0 0 {name=l21 sig_type=std_logic lab=CHOP }
N 440.0 900.0 440.0 880.0 {lab=VBP}
C {devices/lab_pin.sym} 440.0 900.0 3 0 {name=l22 sig_type=std_logic lab=VBP }
N 460.0 850.0 440.0 850.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 850.0 2 0 {name=l23 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 900 0 0 0 {name=Xxn_off3}
N 940.0 -50.0 940.0 -30.0 {lab=D3}
C {devices/lab_pin.sym} 940.0 -50.0 1 0 {name=l24 sig_type=std_logic lab=D3 }
N 880.0 0.0 900.0 0.0 {lab=PWRUP_N_1V8}
C {devices/lab_pin.sym} 880.0 0.0 0 0 {name=l25 sig_type=std_logic lab=PWRUP_N_1V8 }
N 940.0 50.0 940.0 30.0 {lab=VSS}
C {devices/lab_pin.sym} 940.0 50.0 3 0 {name=l26 sig_type=std_logic lab=VSS }
N 960.0 0.0 940.0 0.0 {lab=VSS}
C {devices/lab_pin.sym} 960.0 0.0 2 0 {name=l27 sig_type=std_logic lab=VSS }
