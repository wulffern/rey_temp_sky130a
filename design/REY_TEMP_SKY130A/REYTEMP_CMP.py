"""REYTEMP_CMP: half of the oscillator, 40 x 32 um: the comparator, its
timing capacitor, and its half of the latch below the capacitor.

    n_bias      n_load      c_side      p_in        p_tail
    bias_m<3>   off3        n_steer     cap         .
    bias_m<2>   gain1
    bias_m<1>   load2       cap, latch  cap         tail_m<2>
    bias_m<0>   load1                               tail_m<1>
    bias1       off2        cap, taps   in2         tail_m<0>
    off1        rst2                    in1         tail1
    off4        rst1        cap, taps   tail2       off1

The capacitors stand where the n-well has to keep away from the nmos, with tap
cells below them that have a ring for each. Neighbours in a column share a net: VT, VN, VO1 and
CMPO from the bottom of n_load.

Layers (cicpy names) between the columns:

    M5, M4   the plates of the capacitors: VT on top, VSS below as a shield
    M3       across
    M2       up and down, on lanes of their own under the capacitors
"""
from cicpy.core.path import (PITCH, left_of_pins, pin, right_of_pins,
                             tab_lane)
from cicpy.sidecar import Block, SidecarCell, Stack


TWO, TALL = "2cuts,1vcuts", "1cuts,2vcuts"

#- the lanes on each side of the latch, in pitches from the left edge of the
#- capacitors. The last two are over the edge of p_in
LANE = {"RST": 1, "VN": 10, "VO1": 12, "CMPO": 14}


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


class _Taps(Stack):
    """The tap cells of rey_tr, with nmos and a ring on VSS to the left, and
    pmos and one on VDD_1V8 to the right."""
    group = "taps"
    fill = False
    ongrid = False
    blocked = [("VSS", "the guard ring carries it"),
               ("VDD_1V8", "the guard ring carries it")]


class REYTEMP_CMP(SidecarCell):

    place = {"grid": 8}

    class n_bias(_Col):
        meet = {"IBC": r"xn_bias_m<3>"}
        match = r"^(xn_bias.*|xn_off[14])$"
        group = "nmos"
        #- the outer column of the oscillator, see py/gen_edge.py
        def afterPlace(self, entry):
            for inst in self.instances + self.tap_instances:
                name = inst.cell.replace("REYATR_NCH_", "REYTEMP_EDGE_")
                cell = self.layout.parent.getLayoutCell(name)
                inst.cell, inst.layoutcell, inst._cell_obj = name, cell, cell
                inst.libpath = cell.libpath

        def afterPorts(self, entry):
            "The pin on the ring ends where the ring does."
            super().afterPorts(entry)
            inst = self.instances[0]
            pin_ = self.layout.ports["VSS"].get().getCopy()
            pin_.setLeft(int(inst.x1)
                         + int(inst.layoutcell.ports["B"].get().x1))
            self.layout.updatePort("VSS", pin_)

        order = ["xn_off4", "xn_off1", "xn_bias1", r"xn_bias_m<0>",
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

    class t_side(_Taps):
        match = r"^xtap_side<\d+>$"

    class t_logic(Block):
        "Its half of the latch, on top of the tap cells."
        cell = "REYTEMP_LATCH"
        groups = ["xlogic"]
        ongrid = False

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

    rows = [[n_bias, n_load, c_side, p_in, p_tail, n_steer, c_top, t_side,
             t_logic]]
    supplies = [{"net": "VDD_1V8"}, {"net": "VSS"}]
    routes = []

    @staticmethod
    def wire(net, start, stop, steps, options=TWO):
        return dict(net=net, start=(start, net), stop=(stop, net),
                    options=options, steps=steps)

    @property
    def paths(self):
        return (self.signals() + self.capacitor() + self.latch() + [
                    #- in from the top
                    dict(net="IBC", start=("xn_bias", "IBC"),
                         stop=("xn_bias", "IBC"), options=TALL,
                         steps=[("up", "M2"),
                                ("movey", pin("xn_steer", "IT", "y")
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
        #- held in power down: along the bottom, and up the same lane
        out.append(self.wire("VO1", "xn_bias", "xn_load", [
            ("up", "M2"), ("movey", pin("xn_load", "RST", "y") - 3 * PITCH),
            ("up", "M3"),
            ("movex", pin("xc_side", "VSS", "x1") + LANE["VO1"] * PITCH),
            ("down", "M2"), ("movey", pin("xn_load", "VO1", "y"))]))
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
            self.wire("VSS", "xc_side", "xc_top", [
                ("movey", pin("xc_top", "VSS", "y")),
                ("movex", pin("xc_top", "VSS", "x")),
                ("movey", pin("xn_steer", "VT", "y"))]),
            #- to the guard ring between n_load and the capacitors, in the
            #- middle of the taps
            self.wire("VSS", "xc_side", "xn_steer", [
                ("movey", pin("xc_side", "VSS", "y2") + 0.5 * PITCH),
                ("movex", pin("xn_steer", "VSS", "x")), ("down", "M1")]),
        ]

    def latch(self):
        """RST on a lane as high as the cell, where the level above meets it,
        and to the latch. RST_N from the latch to the switch."""
        lane = lambda net: ("movex", pin("xc_side", "VSS", "x1")
                            + LANE[net] * PITCH)
        return [
            self.wire("RST", "xn_load", "xn_load", [
                ("up", "M3"), lane("RST"), ("down", "M2"),
                ("movey", pin("xn_steer", "RST_N", "y") + 2.2 * PITCH)],
                options=TALL),
            self.wire("RST", "xt_logic", "xn_load", [
                ("up", "M3"), lane("RST"), ("down", "M2")], options=TALL),
            self.wire("CMPO", "xt_logic", "xn_load", [
                lane("CMPO"), ("down", "M2")]),
            self.wire("RST_N", "xt_logic", "xn_steer", [
                ("movex", pin("xn_steer", "RST_N", "x")), ("up", "M2"),
                ("movey", pin("xn_steer", "RST_N", "y")), ("down", "M1"),
                ("end",)], options=TALL),
        ]

    def afterPlace(self, layout):
        """The short columns get something on top."""
        super().afterPlace(layout)
        for name, under in (("xn_steer", "xc_side"), ("xc_top", "xp_in")):
            top = layout.getInstanceFromInstanceName(name)
            below = layout.getInstanceFromInstanceName(under)
            top.moveTo(int(below.x1), int(below.y2))
        #- the tap cells below the capacitors, from the first row of
        #- transistors and up
        tap, caps = (layout.getInstanceFromInstanceName(n)
                     for n in ("xt_side", "xc_side"))
        row = int(caps.y2 - caps.y1) // 6
        tap.moveTo(int(caps.x1), int(caps.y1) + row // 2)
        logic = layout.getInstanceFromInstanceName("xt_logic")
        logic.moveTo(int(caps.x1), int(tap.y2))
        layout.updateBoundingRect()

    def afterRoute(self, layout):
        """The nets that have a wire on M2 have their pin on it, where the
        level above can meet it at any height."""
        super().afterRoute(layout)
        for net in ("RST", "RST_N", "PWRUP_N_1V8", "IBC"):
            wires = [m for m in layout.flatMetal() if m.layer == "M2"
                     and m.isVertical() and m.net == net]
            bar = max(wires, key=lambda q: q.height()).getCopy()
            layout.updatePort(net, bar, routeLayer="M2")
