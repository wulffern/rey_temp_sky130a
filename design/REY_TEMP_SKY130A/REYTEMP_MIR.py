"""REYTEMP_MIR: the pmos of REYTEMP_BIAS, five columns, 40 x 32 um.

A block of the layout only: the transistors are in the schematic of
REYTEMP_BIAS.

    row  cas1    src1    src2    cas2    start
     6   cas_c0  tie1    tie2    cas_c1  tail0
     5   cas_m0  src_c0  src_c1  cas_m1  su1
     4   cas_a   src_m0  src_m1  cas_a   su2
     3   cas_a   src_a   src_a   cas_a   sel1
     2   cas_a   src_a   src_a   cas_a   fill
     1   cas_a   src_a   src_a   cas_a   fill
     0   fill    src_a   src_a   fill    fill

The two transistors that SWAP trades are beside each other, and src2 and cas2
are the mirror image of src1 and cas1. The gates on LPI have a drain on M1, of
a transistor that is always off. Fill transistors go at the bottom.
"""
from cicpy.core.path import (PITCH, left_of_pins, pin, right_of_pins,
                             tab_lane)
from cicpy.sidecar import Mirror, SidecarCell, Stack

TWO, TALL = "2cuts,1vcuts", "1cuts,2vcuts"


class _Col(Stack):
    group = "pmos"
    blocked = [("VDD_1V8", "the guard ring carries it")]
    #- {net: device} where the level above meets the net
    meet = {}

    def afterPorts(self, entry):
        for net, name in self.meet.items():
            #- the drain of a diode, not its gate
            pins = {q.childName: q for q in self.layout.
                    getInstanceFromInstanceName(name).children
                    if q.isPort() and q.name == net}
            pin_ = pins.get("D") or next(iter(pins.values()))
            self.layout.updatePort(net, pin_.get().getCopy(), routeLayer="M1")


class REYTEMP_MIR(SidecarCell):

    place = {"grid": 8}

    class cas1(_Col):
        match = r"^(xp_cas_a<[0-3]>|xp_cas_m0|xp_cas_c<0>|xfill_cas1_0)$"
        order = ["xfill_cas1_0", r"xp_cas_a<[0-3]>", "xp_cas_m0", "xp_cas_c<0>"]
        meet = {"SA": "xp_cas_a<1>", "VC": "xp_cas_a<2>", "VCP": "xp_cas_a<3>"}
        paths = [dict(net="VCP", layer="M1", steps=[("trunk", tab_lane())]),
                 dict(net="VC", layer="M1", steps=[("trunk", right_of_pins())]),
                 dict(net="SA", layer="M1", steps=[("trunk", left_of_pins())])]

    class src1(Mirror):
        group = "pmos"
        out, off = [r"xp_src_a<[0-3]>", "xp_src_m0", "xp_src_c<0>"], "xp_tie1"
        paths = [dict(net="SA", layer="M1", steps=[("trunk", right_of_pins())])]

    class src2(Mirror):
        group = "pmos"
        out, off = [r"xp_src_a<[4-7]>", "xp_src_m1", "xp_src_c<1>"], "xp_tie2"
        paths = [dict(net="SA", layer="M1", steps=[("trunk", right_of_pins())])]

    class cas2(_Col):
        match = r"^(xp_cas_a<[4-7]>|xp_cas_m1|xp_cas_c<1>|xfill_cas2_0)$"
        order = ["xfill_cas2_0", r"xp_cas_a<[4-7]>", "xp_cas_m1", "xp_cas_c<1>"]
        meet = {"SA": "xp_cas_a<5>", "VC": "xp_cas_a<6>", "VCP": "xp_cas_a<7>"}
        paths = [dict(net="VCP", layer="M1", steps=[("trunk", tab_lane())]),
                 dict(net="VC", layer="M1", steps=[("trunk", right_of_pins())]),
                 dict(net="SA", layer="M1", steps=[("trunk", left_of_pins())])]

    class start(_Col):
        match = r"^(xp_su\d|xp_sel1|xp_tail0|xfill_start<\d>)$"
        order = [r"xfill_start<\d>", "xp_sel1", "xp_su2", "xp_su1", "xp_tail0"]
        meet = {"VC": "xp_su2", "VDS": "xp_tail0"}
        blocked = _Col.blocked + [("VC", "tied in the cell")]
        #- VSU down past the source of su1, to the upper source of su2
        paths = [dict(net="VSU", layer="M1", start=("xp_su1", "VSU"),
                      stop=("xp_su2", "VSU"), steps=[
                          ("movex", pin("xp_sel1", "VB2", "x2") - 0.25 * PITCH),
                          ("movey", pin("xp_su2", "VSU", "y") + 16 / 3 * PITCH),
                          ("movex", pin("xp_su2", "VSU", "x"))]),
                 dict(net="VDS", layer="M1", start=("xp_su1", "VDS"),
                      stop=("xp_tail0", "VDS"), options=TWO, steps=[
                          ("up", "M2"), ("movey", pin("xp_tail0", "VDS", "y")),
                          ("down", "M1"), ("end",)])]

    rows = [[cas1, src1, src2, cas2, start]]
    supplies = [{"net": "VDD_1V8"}]
    routes = []

    @property
    def paths(self):
        """Lines across on M3, at the height of the pins of the cascodes. A
        source goes to that height on M2."""
        out = []
        for net, y, ends in (
                ("SA", "xcas1", ("xcas1", "xsrc1", "xsrc2", "xcas2")),
                ("SB0", "xcas1", ("xcas1", "xsrc1")),
                ("SB1", "xcas2", ("xsrc2", "xcas2")),
                ("SC<0>", "xcas1", ("xcas1", "xsrc1")),
                ("SC<1>", "xcas2", ("xsrc2", "xcas2")),
                ("VC", "xcas1", ("xcas1", "xcas2", "xstart")),
                ("VCP", "xcas1", ("xcas1", "xcas2")),
                ("LPI", "xsrc1", ("xsrc1", "xsrc2"))):
            via = TALL if net in ("VCP", "LPI") else TWO
            for k, col in enumerate(ends):
                up = [("up", "M2"), ("movey", pin(y, net, "y"))] \
                    if col.startswith("xsrc") and net != "LPI" else []
                #- beside the drains in the start-up column, for VB2
                if col == "xstart":
                    up = [("up", "M3"), ("movex", pin(col, net, "x")
                                         + 4 * PITCH), ("down", "M2"),
                          ("movey", pin(y, net, "y"))]
                out.append(dict(
                    net=net, start=(col, net), stop=(ends[-1 if not k else 0],
                                                     net), options=via,
                    steps=up + [("up", "M3")] + (
                        [] if k else [("movex", pin(ends[-1], net, "x")
                                       + (4 if net == "VC" else 0) * PITCH)])))
        return out

    def afterPlace(self, layout):
        "The right half turned over."
        super().afterPlace(layout)
        for name in ("xsrc2", "xcas2"):
            inst = layout.getInstanceFromInstanceName(name)
            x, y = int(inst.x1), int(inst.y1)
            inst.setAngle("MY")
            inst.moveTo(x, y)
            inst.updateBoundingRect()
        layout.updateBoundingRect()

    def afterRoute(self, layout):
        """The supply bar, on the guard rings. Not up the last one, where the
        plates of capacitors come down at the level above."""
        super().afterRoute(layout)
        a, b = (layout.getInstanceFromInstanceName(n)
                for n in ("xcas1", "xsrc1"))
        col = int(b.x1 - a.x1)
        layout.addGuardBar("VDD_1V8", "top", [
            (int(a.x1) + k * col, a.y1, a.y2) for k in range(5)])
