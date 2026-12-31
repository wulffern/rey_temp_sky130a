v {xschem version=3.0.0 file_version=1.2 }
G {}
K {}
V {}
S {}
E {}
C {devices/iopin.sym} 0 0 0 0 {name=p0 lab=I0}
C {devices/iopin.sym} 0 20 0 0 {name=p1 lab=I1}
C {devices/iopin.sym} 0 40 0 0 {name=p2 lab=IT}
C {devices/iopin.sym} 0 60 0 0 {name=p3 lab=RB0}
C {devices/iopin.sym} 0 80 0 0 {name=p4 lab=SEL}
C {devices/iopin.sym} 0 100 0 0 {name=p5 lab=SEL_N}
C {devices/iopin.sym} 0 120 0 0 {name=p6 lab=SWAP}
C {devices/iopin.sym} 0 140 0 0 {name=p7 lab=SWAP_N}
C {devices/iopin.sym} 0 160 0 0 {name=p8 lab=VB2}
C {devices/iopin.sym} 0 180 0 0 {name=p9 lab=VD2}
C {devices/iopin.sym} 0 200 0 0 {name=p10 lab=VR1}
C {devices/iopin.sym} 0 220 0 0 {name=p11 lab=VSS}
C {REY_ATR_SKY130A/REYATR_NCH_11C5F0.sym} 400 0 0 0 {name=Xxn_sel1}
N 440.0 -50.0 440.0 -30.0 {lab=VB2}
C {devices/lab_pin.sym} 440.0 -50.0 1 0 {name=l0 sig_type=std_logic lab=VB2 }
N 380.0 0.0 400.0 0.0 {lab=SEL_N}
C {devices/lab_pin.sym} 380.0 0.0 0 0 {name=l1 sig_type=std_logic lab=SEL_N }
N 440.0 50.0 440.0 30.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 50.0 3 0 {name=l2 sig_type=std_logic lab=VSS }
N 460.0 0.0 440.0 0.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 0.0 2 0 {name=l3 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_NCH_11C5F0.sym} 400 170 0 0 {name=Xxn_sel2}
N 440.0 120.0 440.0 140.0 {lab=RB0}
C {devices/lab_pin.sym} 440.0 120.0 1 0 {name=l4 sig_type=std_logic lab=RB0 }
N 380.0 170.0 400.0 170.0 {lab=SEL}
C {devices/lab_pin.sym} 380.0 170.0 0 0 {name=l5 sig_type=std_logic lab=SEL }
N 440.0 220.0 440.0 200.0 {lab=VSS}
C {devices/lab_pin.sym} 440.0 220.0 3 0 {name=l6 sig_type=std_logic lab=VSS }
N 460.0 170.0 440.0 170.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 170.0 2 0 {name=l7 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_NCH_4C5F0.sym} 400 340 0 0 {name=Xxn_su0}
N 440.0 290.0 440.0 310.0 {lab=VR1}
C {devices/lab_pin.sym} 440.0 290.0 1 0 {name=l8 sig_type=std_logic lab=VR1 }
N 380.0 340.0 400.0 340.0 {lab=VR1}
C {devices/lab_pin.sym} 380.0 340.0 0 0 {name=l9 sig_type=std_logic lab=VR1 }
N 440.0 390.0 440.0 370.0 {lab=VD2}
C {devices/lab_pin.sym} 440.0 390.0 3 0 {name=l10 sig_type=std_logic lab=VD2 }
N 460.0 340.0 440.0 340.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 340.0 2 0 {name=l11 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 400 510 0 0 {name=Xxn_swp0}
N 440.0 460.0 440.0 480.0 {lab=I0}
C {devices/lab_pin.sym} 440.0 460.0 1 0 {name=l12 sig_type=std_logic lab=I0 }
N 380.0 510.0 400.0 510.0 {lab=SWAP_N}
C {devices/lab_pin.sym} 380.0 510.0 0 0 {name=l13 sig_type=std_logic lab=SWAP_N }
N 440.0 560.0 440.0 540.0 {lab=VR1}
C {devices/lab_pin.sym} 440.0 560.0 3 0 {name=l14 sig_type=std_logic lab=VR1 }
N 460.0 510.0 440.0 510.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 510.0 2 0 {name=l15 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 400 680 0 0 {name=Xxn_swp1}
N 440.0 630.0 440.0 650.0 {lab=I1}
C {devices/lab_pin.sym} 440.0 630.0 1 0 {name=l16 sig_type=std_logic lab=I1 }
N 380.0 680.0 400.0 680.0 {lab=SWAP_N}
C {devices/lab_pin.sym} 380.0 680.0 0 0 {name=l17 sig_type=std_logic lab=SWAP_N }
N 440.0 730.0 440.0 710.0 {lab=IT}
C {devices/lab_pin.sym} 440.0 730.0 3 0 {name=l18 sig_type=std_logic lab=IT }
N 460.0 680.0 440.0 680.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 680.0 2 0 {name=l19 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 400 850 0 0 {name=Xxn_swp2}
N 440.0 800.0 440.0 820.0 {lab=I0}
C {devices/lab_pin.sym} 440.0 800.0 1 0 {name=l20 sig_type=std_logic lab=I0 }
N 380.0 850.0 400.0 850.0 {lab=SWAP}
C {devices/lab_pin.sym} 380.0 850.0 0 0 {name=l21 sig_type=std_logic lab=SWAP }
N 440.0 900.0 440.0 880.0 {lab=IT}
C {devices/lab_pin.sym} 440.0 900.0 3 0 {name=l22 sig_type=std_logic lab=IT }
N 460.0 850.0 440.0 850.0 {lab=VSS}
C {devices/lab_pin.sym} 460.0 850.0 2 0 {name=l23 sig_type=std_logic lab=VSS }
C {REY_ATR_SKY130A/REYATR_LVT_NCH_2C5F0.sym} 900 0 0 0 {name=Xxn_swp3}
N 940.0 -50.0 940.0 -30.0 {lab=I1}
C {devices/lab_pin.sym} 940.0 -50.0 1 0 {name=l24 sig_type=std_logic lab=I1 }
N 880.0 0.0 900.0 0.0 {lab=SWAP}
C {devices/lab_pin.sym} 880.0 0.0 0 0 {name=l25 sig_type=std_logic lab=SWAP }
N 940.0 50.0 940.0 30.0 {lab=VR1}
C {devices/lab_pin.sym} 940.0 50.0 3 0 {name=l26 sig_type=std_logic lab=VR1 }
N 960.0 0.0 940.0 0.0 {lab=VSS}
C {devices/lab_pin.sym} 960.0 0.0 2 0 {name=l27 sig_type=std_logic lab=VSS }
