"""REYTEMP_RES: the resistors of REYTEMP_BIAS, 64 x 32 um, with 32 of the
capacitors above.

A block of the layout only: the resistors are in the schematic of REYTEMP_BIAS.

    row  low       second   third     one
     6   two<4>    two<5>   two<17>   one<0>
     5   two<3>    two<6>   two<16>   one<1>
     4   two<2>    two<7>   two<15>   one<2>
     3   two<1>    two<8>   two<14>   one<3>
     2   two<0>    two<9>   two<13>   one<4>
     1   tail<1>   two<10>  two<12>   one<5>
     0   tail<0>   two<11>  dummy     dummy

The string goes up the first column, down the next, up the third and down the
last, from RB0 to VR1, with VD2 between the last two. The links in a column are
on M1, and those between the columns on M3.

Two capacitors stand beside each other above each column: on LPI above the
first, with the lower plate on VDD_1V8, and on VD2 above the others.
"""
from cicpy.core.path import PITCH, pin, tab_lane
from cicpy.sidecar import SidecarCell, Stack

TWO, TALL = "2cuts,1vcuts", "1cuts,2vcuts"


class _Res(Stack):
    group = "res"
    fill = False
    turned = True
    links = ()

    def afterPlace(self, entry):
        """P above N where the string goes up, so that the links are short
        verticals after each other in one lane."""
        for inst in self.instances if self.turned else ():
            x, y = int(inst.x1), int(inst.y1)
            inst.setAngle("MX")
            inst.moveTo(x, y)
            inst.updateBoundingRect()
        self.updateBoundingRect()

    blocked = [("VSS", "the guard ring carries it")]


def _links(nets):
    return [dict(net=n, layer="M1", steps=[("trunk", tab_lane())])
            for n in nets]


def _dummy(self, entry):
    "Both ends of the dummy to its own guard ring."
    self.layout.addConnectivityRoute("M1", "^VSS$", "-|--", "", 1, "",
                                     r"^xr_dum<\d>$")


class _Caps(Stack):
    group = "cap"
    fill = False
    ongrid = False

    def beforeRoute(self, entry):
        "The plates are joined at the level above."
        return True


class REYTEMP_RES(SidecarCell):

    place = {"grid": 8}

    class low(_Res):
        match = r"^(xr_tail<\d>|xr_two<[0-4]>)$"
        order = [r"xr_tail<\d>", r"xr_two<[0-4]>"]
        paths = _links(["RT<1>", "RB<1>", "RB<2>", "RB<3>", "RB<4>"])

    class second(_Res):
        match = r"^xr_two<([5-9]|1[01])>$"
        order = [f"xr_two<{k}>" for k in range(11, 4, -1)]
        turned = False
        paths = _links([f"RB<{k}>" for k in range(6, 12)])

    class third(_Res):
        match = r"^(xr_dum<0>|xr_two<1[2-7]>)$"
        order = ["xr_dum<0>"] + [f"xr_two<{k}>" for k in range(12, 18)]
        paths = _links([f"RB<{k}>" for k in range(13, 18)])
        beforeRoute = _dummy

    class one(_Res):
        match = r"^(xr_dum<1>|xr_one<\d>)$"
        order = ["xr_dum<1>"] + [f"xr_one<{k}>" for k in range(5, -1, -1)]
        turned = False
        paths = _links([f"RA<{k}>" for k in range(1, 6)])
        beforeRoute = _dummy

    class c0(_Caps):
        match = r"^xc_lpa<[0-3]>$"

    class c1(_Caps):
        match = r"^xc_lpa<[4-7]>$"

    class c2(_Caps):
        match = r"^xc_vdt<[0-3]>$"

    class c3(_Caps):
        match = r"^xc_vdt<[4-7]>$"

    class c4(_Caps):
        match = r"^xc_vdt<([89]|1[01])>$"

    class c5(_Caps):
        match = r"^xc_vdt<1[2-5]>$"

    class c6(_Caps):
        match = r"^xc_vdt<1[6-9]>$"

    class c7(_Caps):
        match = r"^xc_vdt<2[0-3]>$"

    rows = [[low, second, third, one, c0, c1, c2, c3, c4, c5, c6, c7]]
    supplies = [{"net": "VSS"}]
    routes = []

    @property
    def paths(self):
        out = []
        for net, a, b in (("RB<5>", "xlow", "xsecond"),
                          ("RB<12>", "xsecond", "xthird"),
                          ("VD2", "xthird", "xone")):
            out += [dict(net=net, start=(a, net), stop=(b, net), options=TWO,
                         steps=[("up", "M3"), ("movex", pin(b, net, "x"))]),
                    dict(net=net, start=(b, net), stop=(a, net), options=TWO,
                         steps=[("up", "M3"), ("movey", pin(a, net, "y"))])]
        #- the plates: over the height of the string, and across at the pins
        low, high = pin("xlow", "VTAIL", "y"), pin("xlow", "RB<5>", "y")
        for net, cols in (("LPI", (0, 1)), ("VDD_1V8", (0, 1)),
                          ("VD2", range(2, 8)), ("VSS", range(2, 8))):
            for k in cols:
                out += [dict(net=net, start=(f"xc{k}", net),
                             stop=(f"xc{k}", net), steps=[("movey", y)])
                        for y in (low, high)]
            out.append(dict(net=net, start=(f"xc{cols[0]}", net),
                            stop=(f"xc{cols[-1]}", net), steps=[
                                ("movex", pin(f"xc{cols[-1]}", net, "x"))]))
        #- the via keeps its distance to the plates, on the outer half of the
        #- ring
        out_to = lambda n: ("movex", pin("xc7", "VSS", "x") + n * PITCH)
        return out + [
            #- over the upper end of the plates, and down to the string on M2
            dict(net="VD2", start=("xc4", "VD2"), stop=("xthird", "VD2"),
                 options=TWO, steps=[
                     ("movey", pin("xthird", "VD2", "y") + 7.25 * PITCH),
                     ("down", "M2"),
                     ("movey", pin("xthird", "VD2", "y")), ("up", "M3")]),
            dict(net="VSS", start=("xc7", "VSS"), stop=("xc7", "VSS"),
                 options=TALL, steps=[
                     ("movey", low), out_to(85 / 12), ("down", "M1")])]

    def afterPlace(self, layout):
        "The capacitors above the resistors, two and two."
        super().afterPlace(layout)
        inst = layout.getInstanceFromInstanceName
        x, y, step = int(inst("xlow").x1), int(inst("xlow").y1), \
            int(inst("xsecond").x1 - inst("xlow").x1) // 2
        for k in range(8):
            inst(f"xc{k}").moveTo(x + k * step, y)
        layout.updateBoundingRect()
