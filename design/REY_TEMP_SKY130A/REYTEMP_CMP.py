"""REYTEMP_CMP: the comparator with its timing capacitor, 40 x 32 um.

    n_bias      n_load      c_side      p_in        p_tail
    bias_m<3>   off3        n_steer     cap         p_steer
    bias_m<2>   gain1
    bias_m<1>   load2       cap         cap         tail_m<2>
    bias_m<0>   load1                               tail_m<1>
    bias1       off2        cap         in2         tail_m<0>
    off1        rst2                    in1         tail1
    fill        rst1        cap         tail2       off1

The capacitors have nothing below them, so they stand where the n-well has to
keep away from the nmos. Neighbours in a column share a net: VT, VN, VO1 and
CMPO from the bottom of n_load.

Layers (cicpy names) between the columns:

    M5, M4   the plates of the capacitors: VT on top, VSS below as a shield
    M3       across
    M2       up and down, on lanes of their own under the capacitors
"""
from cicpy.core.path import (PITCH, left_of_pins, pin, right_of_pins,
                             tab_lane)
from cicpy.sidecar import SidecarCell, Stack


TWO, TALL = "2cuts,1vcuts", "1cuts,2vcuts"

#- the lanes under the capacitors, in pitches from their left edge
LANE = {"RST": 1, "VN": 3, "VO1": 5, "CMPO": 7}


class _Col(Stack):
    #- {net: device} where the level above meets the net, when it is not to
    #- be the pin cicpy takes
    meet = {}

    def afterPorts(self, entry):
        for net, name in self.meet.items():
            inst = self.layout.getInstanceFromInstanceName(name)
            self.layout.updatePort(net, inst.instancePorts[net].get().getCopy(),
                                   routeLayer="M1")

    blocked = [("VSS", "the guard ring carries it"),
               ("VDD_1V8", "the guard ring carries it")]


class _Caps(Stack):
    fill = False

    def beforeRoute(self, entry):
        "The plates are joined at the level above."
        return True


class REYTEMP_CMP(SidecarCell):

    place = {"grid": 8}

    class n_bias(_Col):
        meet = {"IBC": r"xn_bias_m<3>"}
        match = r"^(xn_bias.*|xn_off1|xfill_n_bias_\d+)$"
        group = "nmos"
        order = ["xfill_n_bias_0", "xn_off1", "xn_bias1", r"xn_bias_m<0>",
                 r"xn_bias_m<1>", r"xn_bias_m<2>", r"xn_bias_m<3>"]
        paths = [dict(net="VBP", layer="M1", steps=[("trunk", right_of_pins())])]

    class n_load(_Col):
        match = r"^(xn_rst\d|xn_load\d|xn_off[23]|xn_gain1)$"
        meet = {"VO1": "xn_load2"}
        group = "nmos"
        order = ["xn_rst1", "xn_rst2", "xn_off2", "xn_load1", "xn_load2",
                 "xn_gain1", "xn_off3"]
        paths = [
            dict(net="VT", layer="M1", steps=[("trunk", right_of_pins())]),
            dict(net="CMPO", layer="M1", steps=[("trunk", right_of_pins())]),
            #- up beside the drain of the load, to the gate above it
            dict(net="VO1", layer="M1", start=("xn_load2", "VO1"),
                 stop=("xn_gain1", "VO1"),
                 steps=[("movex", pin("xn_load2", "VO1", "x2") - 0.25 * PITCH),
                        ("movey", pin("xn_gain1", "VO1", "y1") - 1.25 * PITCH),
                        ("movex", pin("xn_gain1", "VO1", "x")), ("end",)]),
            #- over the gates of the other nets
            dict(net="PWRUP_N_1V8", layer="M2", options="1cuts,2vcuts",
                 steps=[("trunk", tab_lane()), ("taps",)]),
        ]

    class n_steer(_Col):
        match = r"^xn_steer1$"
        group = "nmos"

    class c_side(_Caps):
        match = r"^xc_osc<[0-2]>$"
        group = "cap"

    class c_top(_Caps):
        match = r"^xc_osc<[34]>$"
        group = "cap"

    class p_in(_Col):
        match = r"^(xp_in\d|xp_tail2)$"
        meet = {"VS": "xp_in2"}
        group = "pmos"
        order = ["xp_tail2", "xp_in1", "xp_in2"]
        paths = [dict(net="VS", layer="M1", steps=[("trunk", left_of_pins())])]

    class p_tail(_Col):
        match = r"^(xp_tail1|xp_off1|xp_tail_m<\d>)$"
        group = "pmos"
        order = ["xp_off1", "xp_tail1", r"xp_tail_m<0>", r"xp_tail_m<1>",
                 r"xp_tail_m<2>"]
        paths = [dict(net="VS", layer="M1", steps=[("trunk", right_of_pins())])]

    class p_steer(_Col):
        match = r"^xp_steer1$"
        group = "pmos"

    rows = [[n_bias, n_load, c_side, p_in, p_tail, n_steer, c_top, p_steer]]
    supplies = [{"net": "VDD_1V8"}, {"net": "VSS"}]
    routes = []

    @staticmethod
    def wire(net, start, stop, steps, options=TWO):
        return dict(net=net, start=(start, net), stop=(stop, net),
                    options=options, steps=steps)

    @property
    def paths(self):
        return (self.signals() + self.capacitor() + self.steering()
                + self.guard() + [
                    #- in from the top
                    dict(net="IBC", start=("xn_bias", "IBC"),
                         stop=("xn_bias", "IBC"), options=TALL,
                         steps=[("up", "M2"),
                                ("movey", pin("xp_steer", "VT", "y")
                                 + 5 * PITCH)])])

    def signals(self):
        out = []
        #- from n_load to p_in: across, along the net's own lane, and across
        for net in ("VN", "VO1", "CMPO"):
            out.append(self.wire(net, "xn_load", "xp_in", [
                ("up", "M3"),
                ("movex", pin("xc_side", "VSS", "x1") + LANE[net] * PITCH),
                ("down", "M2"), ("movey", pin("xp_in", net, "y")),
                ("up", "M3"), ("movex", pin("xp_in", net, "x")),
                ("down", "M1"), ("end",)]))
        #- VBP between the two lowest rows, and p_in's branch up to it
        low = pin("xn_load", "RST", "y") + 2.5 * PITCH
        out.append(self.wire("VBP", "xn_bias", "xp_tail", [
            ("up", "M2"), ("movey", low), ("up", "M3"),
            ("movex", pin("xp_tail", "VBP", "x")), ("down", "M2"),
            ("movey", pin("xp_tail", "VBP", "y")), ("down", "M1"), ("end",)]))
        out.append(self.wire("VBP", "xp_in", "xp_tail", [
            ("up", "M2"), ("movey", low), ("up", "M3")], options=TALL))
        out.append(self.wire("VS", "xp_in", "xp_tail", [
            ("up", "M3"), ("movex", pin("xp_tail", "VS", "x")),
            ("down", "M2"), ("movey", pin("xp_tail", "VS", "y")),
            ("down", "M1"), ("end",)]))
        #- to the rail that is on M2 in n_load
        out.append(self.wire("PWRUP_N_1V8", "xn_bias", "xn_load", [
            ("up", "M3"), ("movex", pin("xn_load", "PWRUP_N_1V8", "x")),
            ("down", "M2")], options=TALL))
        return out

    def capacitor(self):
        """The plates, and what is on them. The bars lie on the plates."""
        return [
            self.wire("VT", "xc_side", "xn_load", [
                ("movey", pin("xn_load", "VT", "y")),
                ("movex", pin("xn_load", "VT", "x")), ("down", "M1"),
                ("end",)]),
            self.wire("VT", "xc_side", "xc_top", [
                ("movex", pin("xc_top", "VT", "x")),
                ("movey", pin("xc_top", "VT", "y")), ("end",)]),
            self.wire("VT", "xp_in", "xc_top", [
                ("up", "M5"),
                ("movey", pin("xc_side", "VT", "y") + PITCH)], options=TALL),
            self.wire("VT", "xn_steer", "xc_top", [
                ("up", "M5"), ("movex", pin("xc_top", "VT", "x"))]),
            self.wire("VT", "xp_steer", "xc_top", [
                ("movex", pin("xp_steer", "VT", "x2") - PITCH), ("up", "M5"),
                ("movex", pin("xc_top", "VT", "x"))]),
            self.wire("VSS", "xc_side", "xc_top", [
                ("movey", pin("xc_top", "VSS", "y")),
                ("movex", pin("xc_top", "VSS", "x")),
                ("movey", pin("xn_steer", "VT", "y"))]),
            #- to the guard ring between n_load and the capacitors
            self.wire("VSS", "xc_side", "xn_steer", [
                ("movey", pin("xc_side", "VSS", "y2") + PITCH),
                ("movex", pin("xn_steer", "VSS", "x")), ("down", "M1")]),
        ]

    def steering(self):
        "RST from the reset to the pmos of the switch, and IT to both."
        top = pin("xn_steer", "RST_N", "y") + 2.5 * PITCH
        return [
            self.wire("RST", "xn_load", "xp_steer", [
                ("up", "M3"),
                ("movex", pin("xc_side", "VSS", "x1") + LANE["RST"] * PITCH),
                ("down", "M2"), ("movey", top), ("up", "M3"),
                ("movex", pin("xp_steer", "RST", "x")), ("down", "M2"),
                ("movey", pin("xp_steer", "RST", "y")), ("down", "M1"),
                ("end",)], options=TALL),
            self.wire("IT", "xn_steer", "xp_steer", [
                ("up", "M3"),
                ("movex", pin("xp_steer", "IT", "x1") + 0.6 * PITCH),
                ("movey", pin("xp_steer", "IT", "y")), ("down", "M1")]),
        ]

    def guard(self):
        "The ring of p_steer does not reach the one of p_tail below it."
        d = self.wire("VDD_1V8", "xp_steer", "xp_tail", [
            ("movey", pin("xp_tail", "VDD_1V8", "y"))])
        d["wide"] = 3
        return [d]

    def afterPlace(self, layout):
        """The short columns get something on top."""
        super().afterPlace(layout)
        for name, under in (("xn_steer", "xc_side"), ("xc_top", "xp_in"),
                            ("xp_steer", "xp_tail")):
            top = layout.getInstanceFromInstanceName(name)
            below = layout.getInstanceFromInstanceName(under)
            top.moveTo(int(below.x1), int(below.y2))
        layout.updateBoundingRect()

    def afterRoute(self, layout):
        """The nets that have a wire on M2 have their pin on it, where the
        level above can meet it at any height."""
        super().afterRoute(layout)
        for net in ("RST", "CMPO", "PWRUP_N_1V8", "IBC"):
            wires = [m for m in layout.flatMetal() if m.layer == "M2"
                     and m.isVertical() and m.net == net]
            bar = max(wires, key=lambda q: q.height()).getCopy()
            layout.updatePort(net, bar, routeLayer="M2")
        #- IT on the short piece of M3 beside the other comparator
        for m in layout.flatMetal():
            if m.layer == "M3" and m.isVertical() and m.net == "IT":
                layout.updatePort("IT", m.getCopy(), routeLayer="M3")
