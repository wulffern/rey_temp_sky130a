"""REYTEMP_OTA: the chopped amplifier, ten columns, 80 x 32 um.

    row  n2a    n1a    c_a   p_c    pair_a pair_b   p_d    c_b   n1b    n2b
     6   cho2   out1   vo    pwr4   out1   out2   pwr3   vo    out2   cho1
     5   cho0   mir_a        cb<0>  tie1   tie2   pwr2         mir_b  cho3
     4   chi2   mir_a  vcp   cb<1>  in_a   in_b   fill   vo    mir_b  chi1
     3   chi0   mir_a        cb<2>  in_a   in_b   fill         mir_b  chi3
     2   cb     mir_a  vcp   cb<3>  in_c1  in_c2  fill   vo    mir_b  off3
     1   cb     off1         cb<4>  fill   fill   fill         off2   cbd1
     0   cb     off4   vcp   cb<5>  fill   fill   fill   vo    off5   fill

The order of the rows gives every net between the columns a
straight line of its own on M3. VDD_1V8 and VSS are bars on M3 along the upper
and the lower taps.
"""
from cicpy.core.path import (PITCH, landing, left_of_pins, pin, right_of_pins,
                             tab_lane)
from cicpy.sidecar import DiffPair, Mirror, SidecarCell, Stack

TWO, TALL = "2cuts,1vcuts", "1cuts,2vcuts"

#- from the drains of the top row to the middle of the taps above, in pitches
TAP = 16 / 3

GUARD = [("VSS", "the guard ring carries it"),
         ("VDD_1V8", "the guard ring carries it")]


def rail(net, where):
    return dict(net=net, layer="M1", steps=[("trunk", where)])


def beside(net, low, high):
    """On M1 from the drain of `low`, up beside its right end, to the pin of
    `high` in the row above."""
    return dict(net=net, layer="M1", start=(low, net), stop=(high, net),
                steps=[("movex", pin(low, net, "x2") - 0.25 * PITCH),
                       ("movey", pin(high, net, "y1") - 1.25 * PITCH),
                       ("movex", pin(high, net, "x")), ("end",)])


def lane(net, low, high, out=0):
    """On M2 over the gate of `low` and that of `high`, or `out` pitches to
    the right of them, where it passes the gates between."""
    side = [("movex", pin(low, net, "x") + out * PITCH)] if out else []
    back = [("down", "M1")] if out else []
    return dict(net=net, layer="M1", start=(low, net), stop=(high, net),
                options=TALL, steps=side + [
                    ("up", "M2"), ("movey", pin(high, net, "y"))]
                + back + [("end",)])


class _Col(Stack):
    #- {net: device} where the level above meets the net
    meet = {}
    #- nets that the level above meets on their lane
    lanes = ()

    blocked = GUARD

    def afterPorts(self, entry):
        for net, name in self.meet.items():
            inst = self.layout.getInstanceFromInstanceName(name)
            self.layout.updatePort(net, inst.instancePorts[net].get().getCopy(),
                                   routeLayer="M1")
        for net in self.lanes:
            bar = max((m for m in self.layout.flatMetal() if m.layer == "M2"
                       and m.isVertical() and m.net == net),
                      key=lambda m: m.height())
            self.layout.updatePort(net, bar.getCopy(), routeLayer="M2")


class _Caps(Stack):
    fill = False

    def beforeRoute(self, entry):
        "The plates are joined at the level above."
        return True


class _Taps(Stack):
    """The tap cells of rey_tr, with nmos and a ring on VSS to the left, and
    pmos and one on VDD_1V8 to the right."""
    group = "taps"
    fill = False
    ongrid = False
    blocked = GUARD


class REYTEMP_OTA(SidecarCell):

    place = {"grid": 8}

    class n2a(_Col):
        match = r"^(xn_cb<\d>|xn_ch[io][02])$"
        group = "nmos"
        order = [r"xn_cb<0>", r"xn_cb<1>", r"xn_cb<2>", "xn_chi0", "xn_chi2",
                 "xn_cho0", "xn_cho2"]
        meet = {"D3": r"xn_cb<0>", "GA": "xn_chi2", "OA": "xn_cho2"}
        lanes = ("CHOP", "CHOP_N")
        paths = [lane("CHOP", "xn_chi2", "xn_cho2", 1.5),
                 lane("CHOP_N", "xn_chi0", "xn_cho0"),
                 rail("D3", tab_lane()), rail("VCP", right_of_pins()),
                 rail("GA", left_of_pins()), rail("OA", right_of_pins())]

    class n1a(Mirror):
        group = "nmos"
        diode, out = r"xn_mir_a<\d>", "xn_out1"
        below = ["xn_off4", "xn_off1"]

    class c_a(_Caps):
        match = r"^(xc_vcp<\d>|xc_vo<0>)$"
        group = "cap"
        order = [r"xc_vcp<0>", r"xc_vcp<1>", r"xc_vcp<2>", r"xc_vo<0>"]

    class t_a(_Taps):
        match = r"^xtap_a<\d+>$"

    class pair(DiffPair):
        group = "pmos"
        a, b = r"xp_in_a<\d>", r"xp_in_b<\d>"
        off = "xp_tie1", "xp_tie2"
        below = [("xp_in_c1", "xp_in_c2")]
        above = [("xp_out1", "xp_out2")]

    class p_c(_Col):
        match = r"^(xp_cb<\d>|xp_pwr4)$"
        group = "pmos"
        order = [r"xp_cb<5>", r"xp_cb<4>", r"xp_cb<3>", r"xp_cb<2>",
                 r"xp_cb<1>", r"xp_cb<0>", "xp_pwr4"]
        meet = {"VCP": r"xp_cb<5>"}
        @property
        def paths(self):
            """The chain, each drain up beside its right end to the source
            above. The gates, and VCP on to the wide transistor on top, clear
            of its source."""
            edge = lambda name, net: ("movex", pin(name, net, "x2")
                                      - 0.25 * PITCH)
            to = lambda name, net: ("movey", pin(name, net, "y"))
            wire = lambda net, a, b, steps: dict(
                net=net, layer="M1", start=(a, net), stop=(b, net),
                steps=steps + [("end",)])
            out = []
            for k in range(1, 6):
                net, a, b = f"CB<{k}>", f"xp_cb<{6 - k}>", f"xp_cb<{5 - k}>"
                out.append(wire(net, a, b, [edge(a, net), to(b, net)]))
            top = "xp_pwr4"
            return out + [
                #- the height of the bulk pin is that of the drain
                wire("VCP", "xp_cb<5>", "xp_cb<0>",
                     [to("xp_cb<0>", "VDD_1V8")]),
                wire("VCP", "xp_cb<0>", top, [edge(top, "VCP"),
                                              to(top, "VCP")])]

    class p_d(_Col):
        match = r"^(xp_pwr[23]|xfill_p_d<\d+>)$"
        group = "pmos"
        order = [r"xfill_p_d<\d+>", "xp_pwr2", "xp_pwr3"]
        meet = {"PWRUP_1V8": "xp_pwr2"}
        paths = [rail("PWRUP_1V8", tab_lane())]

    class c_b(_Caps):
        match = r"^xc_vo<[1-4]>$"
        group = "cap"

    class t_b(_Taps):
        match = r"^xtap_b<\d+>$"

    class n1b(Mirror):
        group = "nmos"
        diode, out = r"xn_mir_b<\d>", "xn_out2"
        below = ["xn_off5", "xn_off2"]

    class n2b(_Col):
        match = r"^(xn_cbd1|xn_off3|xn_ch[io][13]|xfill_n2b_\d+)$"
        group = "nmos"
        order = ["xfill_n2b_0", "xn_cbd1", "xn_off3", "xn_chi3", "xn_chi1",
                 "xn_cho3", "xn_cho1"]
        meet = {"GB": "xn_chi1", "OB": "xn_cho1"}
        lanes = ("CHOP", "CHOP_N")
        paths = [lane("CHOP", "xn_chi3", "xn_cho3", 1.5),
                 lane("CHOP_N", "xn_chi1", "xn_cho1"),
                 rail("GB", left_of_pins()), rail("OB", right_of_pins())]

    rows = [[n2a, n1a, c_a, p_c, pair, p_d, c_b, n1b, n2b, t_a, t_b]]
    supplies = [{"net": "VDD_1V8"}, {"net": "VSS"}]
    routes = []

    @staticmethod
    def across(net, cols, y=None):
        """A line on M3 over the columns `cols`, [(column, via, how)]. `how`
        is where it meets the net: "" at its pin, "on" or "M2" after a move
        to the height `y` on the layer of the pin or on M2, and "rail" on the
        wire at the right end of its pin, "left" at the other end."""
        side = {"rail": lambda c: pin(c, net, "x2") - 0.25 * PITCH,
                "left": lambda c: pin(c, net, "x1") + 0.25 * PITCH}
        out, last = [], cols[-1][0]
        end = side.get(cols[-1][2], lambda c: pin(c, net, "x"))(last)
        for i, (col, via, how) in enumerate(cols):
            steps = [("up", "M2")] if how == "M2" else []
            if how in side:
                steps.append(("movex", side[how](col)))
            if how:
                steps.append(("movey", y))
            steps.append(("up", "M3"))
            if i == 0:
                steps.append(("movex", end))
            out.append(dict(net=net, start=(col, net), options=via,
                            stop=(last if i == 0 else cols[0][0], net),
                            steps=steps))
        return out

    @property
    def paths(self):
        "From the bottom up."
        a = self.across
        at = lambda col, net, n=0: pin(col, net, "y") + n * PITCH
        vin = lambda n: at("xn2a", "VIN", n)
        ycp = vin(-16.5)
        return (
            a("CHOP", [("xn2a", TALL, "on"), ("xn2b", TALL, "on")], vin(-22.3))
            + a("D3", [("xn2a", TALL, "on"), ("xpair_a", TWO, ""),
                       ("xpair_b", TWO, ""), ("xn2b", TWO, "M2")],
                at("xpair_a", "D3"))
            + a("VCP", [("xn2a", TALL, "rail"), ("xp_c", TALL, "on")], ycp)
            + a("PWRUP_N_1V8", [("xn1a", TALL, ""), ("xn1b", TALL, ""),
                                ("xn2b", TALL, "M2")],
                at("xn1a", "PWRUP_N_1V8"))
            #- between the lines of VIN and of GA
            + a("DA", [("xn1a", TALL, "on"), ("xpair_a", TALL, "rail")],
                at("xpair_a", "DA", 2.1))
            + a("DB", [("xn1b", TALL, "on"), ("xpair_b", TALL, "left")],
                at("xpair_b", "DB", 2.1))
            + a("CHOP_N", [("xn2a", TALL, "on"), ("xn2b", TALL, "on")],
                vin(-3.5))
            + a("VIN", [("xn2a", TWO, ""), ("xn1a", TWO, "M2"),
                        ("xn2b", TWO, "")], vin(0))
            + a("GA", [("xn2a", TWO, ""), ("xpair_a", TALL, "on")],
                at("xn2a", "GA"))
            + a("GB", [("xn2b", TWO, ""), ("xpair_b", TALL, "on")],
                at("xn2b", "GB"))
            + a("VIP", [("xn2a", TWO, ""), ("xn1b", TWO, "M2"),
                        ("xn2b", TWO, "")], at("xn2a", "VIP"))
            + a("VBP", [("xn2a", TWO, ""), ("xp_d", TWO, "M2"),
                        ("xn2b", TWO, "")], at("xn2a", "VBP"))
            #- inside the gates below, the same on both sides
            + [dict(net="VBP", start=(col, "VBP"), stop=("xn2a", "VBP"),
                    options=TWO, steps=[
                        ("movey", pin(col, "VBP", "y1") - 1.25 * PITCH),
                        ("movex", pin(col, "VBP", "x") + side * PITCH),
                        ("up", "M2"), ("movey", at("xn2a", "VBP")),
                        ("up", "M3")])
               for col, side in (("xpair_a", -1.5), ("xpair_b", 1.5))]
            + a("PWRUP_1V8", [("xp_c", TALL, "M2"), ("xp_d", TALL, "")],
                at("xp_d", "PWRUP_1V8"))
            + a("VO", [("xn2a", TWO, ""), ("xp_d", TWO, "M2"),
                       ("xn2b", TWO, "")], at("xn2a", "VO"))
            + a("OA", [("xn2a", TWO, ""), ("xn1a", TWO, ""), ("xpair_a", TWO, "")])
            + a("OB", [("xn2b", TWO, ""), ("xn1b", TWO, ""), ("xpair_b", TWO, "")])
            + self.capacitors(ycp, at("xn2a", "VO")))

    def capacitors(self, ycp, yo):
        """The upper plates out over the nmos beside them and down to the line
        of their net, the lower ones to the guard ring of the pmos."""
        up = lambda cap, net, col, over, y: dict(
            net=net, start=(cap, net), stop=(cap, net), options=TWO,
            steps=[("movey", y), ("movex", pin(col, over, "x")),
                   ("down", "M3")])
        vdd = lambda cap, col: dict(
            net="VDD_1V8", start=(cap, "VDD_1V8"), stop=(cap, "VDD_1V8"),
            options=TWO,
            steps=[("movey", pin("xn1a", "OA", "y") + TAP * PITCH),
                   ("movex", pin(col, "VDD_1V8", "x")), ("down", "M1")])
        return [up("xc_a", "VCP", "xn1a", "OA", ycp),
                up("xc_a", "VO", "xn1a", "OA", yo),
                up("xc_b", "VO", "xn1b", "OB", yo),
                #- and down over the other three
                dict(net="VO", start=("xc_b", "VO"), stop=("xc_b", "VO"),
                     steps=[("movey", pin("xn2a", "D3", "y"))]),
                vdd("xc_a", "xp_c"), vdd("xc_b", "xp_d")]

    def afterPlace(self, layout):
        """The b half is mirrored too, and the tap cells go below the capacitors,
        from the first row of transistors and up."""
        super().afterPlace(layout)
        for name, cap in (("xt_a", "xc_a"), ("xt_b", "xc_b")):
            tap, c = (layout.getInstanceFromInstanceName(n)
                      for n in (name, cap))
            row = int(c.y2 - c.y1) // 8
            tap.moveTo(int(c.x1), int(c.y1) + row // 2)
        for name in ("xp_d", "xt_b", "xn1b", "xn2b"):
            inst = layout.getInstanceFromInstanceName(name)
            x, y = int(inst.x1), int(inst.y1)
            inst.setAngle("MY")
            inst.moveTo(x, y)
            inst.updateBoundingRect()
        layout.updateBoundingRect()

    def afterRoute(self, layout):
        "The supply bars, on all the guard rings of their net."
        super().afterRoute(layout)
        a, a1, b = (layout.getInstanceFromInstanceName(n)
                    for n in ("xn2a", "xn1a", "xn2b"))
        col = int(a1.x1 - a.x1)
        at = lambda k: (int(a.x1) + k * col, a.y1, a.y2)
        layout.addGuardBar("VDD_1V8", "top", [at(k) for k in range(3, 8)],
                           bare=[at(k)[0] for k in (3, 7)])
        layout.addGuardBar("VSS", "bottom",
                           [at(k) for k in (0, 1, 2, 8, 9, 10)])
