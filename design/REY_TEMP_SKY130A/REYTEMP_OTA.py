"""REYTEMP_OTA: the chopped amplifier, nine columns, 72 x 32 um.

    row  n2a    n1a    c_a   p_a    p_c    p_b    c_b   n1b    n2b
     6   cho2   out1   vo    out1   pwr4   out2   vo    out2   cho1
     5   cho0   mir_a        pwr2   cb<0>  pwr3         mir_b  cho3
     4   chi2   mir_a  vcp   in_a   cb<1>  in_b   vo    mir_b  chi1
     3   chi0   mir_a        in_a   cb<2>  in_b         mir_b  chi3
     2   cb     mir_a  vcp   in_a   cb<3>  in_b   vo    mir_b  off3
     1   cb     off1         in_a   cb<4>  in_b         off2   cbd1
     0   cb     fill   vcp   in_c1  cb<5>  in_c2  vo    fill   fill

The two halves that CHOP trades are each other's mirror image. The order of the
rows gives every net between the columns a straight line of its own on M3.
VDD_1V8 and VSS are bars on M3 along the upper and the lower taps.
"""
from cicpy.core.path import (PITCH, landing, left_of_pins, pin, right_of_pins,
                             tab_lane)
from cicpy.sidecar import SidecarCell, Stack

TWO, TALL = "2cuts,1vcuts", "1cuts,2vcuts"

#- from the drains of the top row to the middle of the taps above, in pitches
TAP = 16 / 3

GUARD = [("VSS", "the guard ring carries it"),
         ("VDD_1V8", "the guard ring carries it")]
CHOPPED = GUARD + [("CHOP", "a lane"), ("CHOP_N", "a lane")]


def rail(net, where):
    return dict(net=net, layer="M1", steps=[("trunk", where)])


def beside(net, low, high):
    """On M1 from the drain of `low`, up beside its right end, to the pin of
    `high` in the row above."""
    return dict(net=net, layer="M1", start=(low, net), stop=(high, net),
                steps=[("movex", pin(low, net, "x2") - 0.25 * PITCH),
                       ("movey", pin(high, net, "y1") - 1.25 * PITCH),
                       ("movex", pin(high, net, "x")), ("end",)])


class _Col(Stack):
    #- {net: device} where the level above meets the net
    meet = {}
    #- {net: device} the same, on the left end of its gate
    far = {}
    #- {net: (side, devices)} gates that a lane on M2 joins, over the others
    lanes = {}

    blocked = GUARD

    def gate(self, net, name, side):
        "One end of a gate. cicpy only gives the right one as a pin."
        inst = self.layout.getInstanceFromInstanceName(name)
        r = next(q.get() for q in inst.children
                 if q.isPort() and q.childName == "G")
        if side == "right":
            return r.getCopy()
        ends = [m for m in self.layout.flatMetal() if m.layer == r.layer
                and m.width() == r.width() and m.y1 == r.y1
                and inst.x1 + 2 * r.width() < m.x2 < r.x1]
        end = min(ends, key=lambda m: m.x1).getCopy()
        end.setNet(net)
        return end

    def beforeRoute(self, entry):
        for net, (side, names) in self.lanes.items():
            ends = [self.gate(net, n, side) for n in names]
            for a, b in zip(ends, ends[1:]):
                p = self.layout.path(net, "M1", start=[a], stop=[b],
                                     options=TALL)
                p.start()
                p.up()
                p.movey(landing("y"))
                p.end()

    def afterPorts(self, entry):
        for net, name in self.meet.items():
            inst = self.layout.getInstanceFromInstanceName(name)
            self.layout.updatePort(net, inst.instancePorts[net].get().getCopy(),
                                   routeLayer="M1")
        for net, name in self.far.items():
            self.layout.updatePort(net, self.gate(net, name, "left"),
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
        blocked = CHOPPED
        lanes = {"CHOP": ("left", ["xn_chi2", "xn_cho2"]),
                 "CHOP_N": ("right", ["xn_chi0", "xn_cho0"])}
        paths = [rail("D3", tab_lane()), rail("VCP", right_of_pins()),
                 rail("GA", left_of_pins()), rail("OA", right_of_pins())]

    class n1a(_Col):
        match = r"^(xn_mir_a<\d>|xn_off1|xn_out1|xfill_n1a_\d+)$"
        group = "nmos"
        order = ["xfill_n1a_0", "xn_off1", r"xn_mir_a<0>", r"xn_mir_a<1>",
                 r"xn_mir_a<2>", r"xn_mir_a<3>", "xn_out1"]
        meet = {"DA": r"xn_mir_a<0>"}

    class c_a(_Caps):
        match = r"^(xc_vcp<\d>|xc_vo<0>)$"
        group = "cap"
        order = [r"xc_vcp<0>", r"xc_vcp<1>", r"xc_vcp<2>", r"xc_vo<0>"]

    class t_a(_Taps):
        match = r"^xtap_a<\d+>$"

    class p_a(_Col):
        match = r"^(xp_in_a<\d>|xp_in_c1|xp_out1|xp_pwr2)$"
        group = "pmos"
        order = ["xp_in_c1", r"xp_in_a<0>", r"xp_in_a<1>", r"xp_in_a<2>",
                 r"xp_in_a<3>", "xp_pwr2", "xp_out1"]
        meet = {"DA": r"xp_in_a<1>", "VTAIL": r"xp_in_a<1>",
                "VBP": "xp_pwr2"}
        far = {"PWRUP_1V8": "xp_pwr2"}
        paths = [rail("DA", right_of_pins()), rail("GA", tab_lane()),
                 rail("VTAIL", left_of_pins()),
                 beside("VBP", "xp_pwr2", "xp_out1")]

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

    class p_b(_Col):
        match = r"^(xp_in_b<\d>|xp_in_c2|xp_out2|xp_pwr3)$"
        group = "pmos"
        order = ["xp_in_c2", r"xp_in_b<0>", r"xp_in_b<1>", r"xp_in_b<2>",
                 r"xp_in_b<3>", "xp_pwr3", "xp_out2"]
        meet = {"DB": r"xp_in_b<1>", "VTAIL": r"xp_in_b<1>"}
        far = {"PWRUP_1V8": "xp_pwr3"}
        paths = [rail("DB", right_of_pins()), rail("GB", tab_lane()),
                 rail("VTAIL", left_of_pins())]

    class c_b(_Caps):
        match = r"^xc_vo<[1-4]>$"
        group = "cap"

    class t_b(_Taps):
        match = r"^xtap_b<\d+>$"

    class n1b(_Col):
        match = r"^(xn_mir_b<\d>|xn_off2|xn_out2|xfill_n1b_\d+)$"
        group = "nmos"
        order = ["xfill_n1b_0", "xn_off2", r"xn_mir_b<0>", r"xn_mir_b<1>",
                 r"xn_mir_b<2>", r"xn_mir_b<3>", "xn_out2"]
        meet = {"DB": r"xn_mir_b<0>"}

    class n2b(_Col):
        match = r"^(xn_cbd1|xn_off3|xn_ch[io][13]|xfill_n2b_\d+)$"
        group = "nmos"
        order = ["xfill_n2b_0", "xn_cbd1", "xn_off3", "xn_chi3", "xn_chi1",
                 "xn_cho3", "xn_cho1"]
        meet = {"GB": "xn_chi1", "OB": "xn_cho1"}
        blocked = CHOPPED
        lanes = {"CHOP": ("left", ["xn_chi3", "xn_cho3"]),
                 "CHOP_N": ("right", ["xn_chi1", "xn_cho1"])}
        paths = [rail("GB", left_of_pins()), rail("OB", right_of_pins())]

    rows = [[n2a, n1a, c_a, p_a, p_c, p_b, c_b, n1b, n2b, t_a, t_b]]
    supplies = [{"net": "VDD_1V8"}, {"net": "VSS"}]
    routes = []

    @staticmethod
    def across(net, cols, y=None):
        """A line on M3 over the columns `cols`, [(column, via, how)]. `how`
        is where it meets the net: "" at its pin, "on" or "M2" after a move
        to the height `y` on the layer of the pin or on M2, and "rail" on the
        wire at the right end of its pin."""
        out, last = [], cols[-1][0]
        for i, (col, via, how) in enumerate(cols):
            steps = [("up", "M2")] if how == "M2" else []
            if how == "rail":
                steps.append(("movex", pin(col, net, "x2") - 0.25 * PITCH))
            if how:
                steps.append(("movey", y))
            steps.append(("up", "M3"))
            if i == 0:
                steps.append(("movex", pin(last, net, "x")))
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
            + a("D3", [("xn2a", TALL, "on"), ("xp_a", TWO, ""),
                       ("xp_b", TWO, ""), ("xn2b", TWO, "M2")],
                at("xp_a", "D3"))
            + a("VCP", [("xn2a", TALL, "rail"), ("xp_c", TALL, "on")], ycp)
            + a("PWRUP_N_1V8", [("xn1a", TALL, ""), ("xn1b", TALL, ""),
                                ("xn2b", TALL, "M2")],
                at("xn1a", "PWRUP_N_1V8"))
            + a("VTAIL", [("xp_a", TWO, ""), ("xp_b", TWO, "")])
            + a("DA", [("xn1a", TALL, "on"), ("xp_a", TWO, "")],
                at("xp_a", "DA"))
            + a("DB", [("xn1b", TALL, "on"), ("xp_b", TWO, "")],
                at("xp_b", "DB"))
            + a("CHOP_N", [("xn2a", TALL, "on"), ("xn2b", TALL, "on")],
                vin(-3.5))
            + a("VIN", [("xn2a", TWO, ""), ("xn2b", TWO, "")])
            + a("GA", [("xn2a", TWO, ""), ("xp_a", TALL, "on")],
                at("xn2a", "GA"))
            + a("GB", [("xn2b", TWO, ""), ("xp_b", TALL, "on")],
                at("xn2b", "GB"))
            + a("VIP", [("xn2a", TWO, ""), ("xn2b", TWO, "")])
            + a("VBP", [("xn2a", TWO, ""), ("xp_a", TWO, "M2"),
                        ("xp_b", TALL, "M2"), ("xn2b", TWO, "")],
                at("xn2a", "VBP"))
            + a("PWRUP_1V8", [("xp_a", TALL, ""), ("xp_c", TALL, "M2"),
                              ("xp_b", TALL, "")], at("xp_a", "PWRUP_1V8"))
            + a("VO", [("xn2a", TWO, ""), ("xp_b", TWO, "M2"),
                       ("xn2b", TWO, "")], at("xn2a", "VO"))
            + a("OA", [("xn2a", TWO, ""), ("xn1a", TWO, ""), ("xp_a", TWO, "")])
            + a("OB", [("xn2b", TWO, ""), ("xn1b", TWO, ""), ("xp_b", TWO, "")])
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
                     steps=[("movey", pin("xp_a", "D3", "y"))]),
                vdd("xc_a", "xp_a"), vdd("xc_b", "xp_b")]

    def afterPlace(self, layout):
        """The b half is mirrored, and the tap cells go below the capacitors,
        from the first row of transistors and up."""
        super().afterPlace(layout)
        for name, cap in (("xt_a", "xc_a"), ("xt_b", "xc_b")):
            tap, c = (layout.getInstanceFromInstanceName(n)
                      for n in (name, cap))
            row = int(c.y2 - c.y1) // 8
            tap.moveTo(int(c.x1), int(c.y1) + row // 2)
        for name in ("xp_b", "xt_b", "xn1b", "xn2b"):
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
        layout.addGuardBar("VDD_1V8", "top", [at(k) for k in (3, 4, 5, 6)],
                           bare=[at(k)[0] for k in (3, 6)])
        layout.addGuardBar("VSS", "bottom",
                           [at(k) for k in (0, 1, 2, 7, 8, 9)])
