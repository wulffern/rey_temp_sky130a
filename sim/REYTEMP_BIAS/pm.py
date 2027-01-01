#!/usr/bin/env python3
"""Phase margin of the bandgap loop in 126 corners.

    python3 pm.py               the schematic, with the capacitance of the last layout
    python3 pm.py --view Lay    the extracted layout, make lpe CELL=REYTEMP_BIAS first

Seven process corners, -40, 25 and 125 C, 1.7 to 1.9 V, and SEL_REF low and high.
It fails when the worst one is below the limit.
"""
import os
from pathlib import Path
import click
import re,subprocess,sys,itertools,numpy as np
from concurrent.futures import ThreadPoolExecutor
R = str(Path(__file__).resolve().parents[2]) + "/"
OUT = Path("output_pm")
#- what the layout of 2026-12-31 added on each net, in fF, for the schematic
PAR = {"LPO":41.9,"VC":39.3,"LPI":97.1,"xdut.vd2":151.7,"xdut.vcp":65.2,"xdut.vr1":38.8,"xdut.vtail":26.2,"xdut.i0":10.4,"xdut.i1":5.8,"xdut.sa":17.6,
"xdut.xota0.da":21.3,"xdut.xota0.db":21.5,"xdut.xota0.d3":22.4,"xdut.xota0.ga":23.3,"xdut.xota0.gb":23.2,"xdut.xota0.oa":6.8,"xdut.xota0.ob":6.8,"xdut.xota0.vbp":19.7}
par=''.join(f"CP{i} {n} 0 {c}f\n" for i,(n,c) in enumerate(PAR.items()))
CORN=("tt","ss","ff","sf","fs","ll","hh"); TEMPS=(-40,25,125); VDDS=(1.7,1.8,1.9)
def netlist(view):
    return open(R+("work/lpe/REYTEMP_BIAS_lpe.spi" if view=="Lay" else "work/xsch/REYTEMP_BIAS.spice")).read()
def deck(net,corner,tag,extra,points,chop=0,swap=0):
    """points: list of (sel,T,V); extra: spice lines; nets vr1, vd2 are internal"""
    c=[]
    for k,(s,T,V) in enumerate(points):
        c+= [f"option temp={T}",f"alter VDD dc={V}",f"alter VPWR dc={V}",f"alter VSEL dc={V*s}",f"alter VSEN dc={V*(1-s)}",
             f"alter VCHO dc={V*chop}",f"alter VCHN dc={V*(1-chop)}",f"alter VSWA dc={V*swap}",f"alter VSWN dc={V*(1-swap)}",
             "op","let it=i(vit)*1e6","let vc0=v(vc)","alter i.X999.Ii acmag=0","alter v.X999.Vi acmag=1","ac dec 40 1k 300Meg","alter i.X999.Ii acmag=1","alter v.X999.Vi acmag=0","ac dec 40 1k 300Meg",
             f"let m=db(tian_loop())","let p=180*cph(tian_loop())/pi","let q=p-p[0]+180",
             "meas ac ug when m=0 fall=1","meas ac pm find q when m=0 fall=1","meas ac gn find m at=1k","meas ac gm find m when q=0",
             f'echo "RES {s} {T} {V}"',"destroy all"]
    nl='\n'.join(c)
    return f"""* pm
.lib "$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice" {corner}
{net}
.option TNOM=27 GMIN=1e-12 reltol=1e-5
.nodeset v(vc)=0.7 v(lpi)=0.7 v(lpo)=0.7
VDD VDD_1V8 0 1.8
VPWR PWRUP_1V8 0 1.8
VPWN PWRUP_N_1V8 0 0
VSEL SEL 0 0
VSEN SEL_N 0 1.8
VCHO CHOP 0 0
VCHN CHOP_N 0 1.8
VSWA SWAP 0 0
VSWN SWAP_N 0 1.8
VIT IT 0 0.4
VI0 IBC<0> 0 0.6
VI1 IBC<1> 0 0.6
CVC VC 0 80f
XDUT PWRUP_1V8 PWRUP_N_1V8 SEL SEL_N CHOP CHOP_N SWAP SWAP_N VDD_1V8 0 LPI IT IBC<1> IBC<0> VC LPO REYTEMP_BIAS
{extra}
.include {R}../cpdk/ngspice/tian_subckt.lib
X999 LPI LPO loopgainprobe
.control
unset askquit
{nl}
quit
.endc
.end
"""
def run1(a):
    net,corner,tag,extra,pts,kw=a
    f=str(OUT/f"{tag}_{corner}.spi"); open(f,"w").write(deck(net,corner,tag,extra,pts,**kw))
    o=subprocess.run(["ngspice","-b",f],capture_output=True,text=True); o=o.stdout+o.stderr; open(f[:-3]+"log","w").write(o)
    out=[]; cur={}
    for l in o.splitlines():
        m=re.match(r"\s*(ug|pm|gn|gm)\s*=\s*([-\d.e+]+)",l)
        if m: cur[m[1]]=float(m[2])
        m=re.match(r"RES (\d) (\S+) (\S+)",l)
        if m: out.append((corner,int(m[1]),int(m[2]),float(m[3]),cur.get('pm',np.nan),cur.get('ug',np.nan)/1e6,cur.get('gn',np.nan),cur.get('gm',np.nan))); cur={}
    return out
def sweep(net,tag,extra="",pts=None,corn=CORN,**kw):
    pts=pts or [(s,T,V) for s in(0,1) for T in TEMPS for V in VDDS]
    with ThreadPoolExecutor(7) as ex: return sum(ex.map(run1,[(net,c,tag,extra,pts,kw) for c in corn]),[])
def show(r,n=4):
    for s in (0,1):
        q=sorted([x for x in r if x[1]==s],key=lambda x:x[4]); 
        print(f" SEL {s}: n {len(q)} nan {sum(np.isnan(x[4]) for x in q)}"," | ".join(f"{x[0]} {x[2]}C {x[3]}V PM {x[4]:.1f} ug {x[5]:.1f}M A {x[6]:.0f} GM {x[7]:.0f}" for x in q[:n]))
@click.command()
@click.option("--view", type=click.Choice(["Sch", "Lay"]), default="Sch", show_default=True)
@click.option("--limit", default=45.0, show_default=True, help="Degrees")
def main(view, limit):
    OUT.mkdir(exist_ok=True)
    r = sweep(netlist(view), view, par if view == "Sch" else "")
    show(r)
    if not min(x[4] for x in r) >= limit:
        raise click.ClickException(f"below {limit} degrees")


if __name__ == "__main__":
    main()
