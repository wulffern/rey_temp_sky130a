"""tt_um_rey_temp_analogicus: a Tiny Tapeout tile, 161 x 111.52 um, with REY_TEMP
and its state machine REYTEMP_CTRL.

    REYTEMP_CTRL   | sampler | inverters, of REY_TEMP
    the rest of REY_TEMP

The pins of the state machine stand below those of the tile, and to its right are
those for the sensor and the inputs, see rtl/librelane/pins.py. The wires to them
go over the sampler on M5, and under the two outputs of the sensor on M4.
"""
from cicpy.core.rect import Rect
from cicpy.sidecar import SidecarCell, Stack


class tt_um_rey_temp_analogicus(SidecarCell):

    place = {"grid": 8}

    class top(Stack):
        "The sensor, a finished cell."
        match = r"^x1$"
        fill = False
        ongrid = False

        def beforeRoute(self, entry):
            return True

    rows = [[top]]
    supplies = []
    routes = []

    V, H = "1cuts,2vcuts", "2cuts,1vcuts"
    WIDTH, HEIGHT = 161, 111.52
    #- the origins of the sensor and of the state machine. No layer goes past the
    #- edge of the tile, and the lower edge of the state machine is at 73.3
    SENSOR = (0.125, 0.64)
    CTRL = (0.7, 71.26)
    #- the pins at the top edge by the Tiny Tapeout template, from the right
    PINS = ["ena", "clk", "rst_n"] + [
        f"{bus}<{k}>" for bus in ("ui_in", "uio_in", "uo_out", "uio_out",
                                  "uio_oe") for k in range(8)]
    #- those that come straight down to the state machine
    DOWN = [n for n in PINS if n.startswith(("uo_", "uio_o"))
            and n not in ("uo_out<0>", "uo_out<1>")]
    #- the pins to the right on the state machine, from the top down
    RIGHT = ["ui_in<7>", "ui_in<6>", "ui_in<5>", "ui_in<4>", "ui_in<3>",
             "ui_in<2>", "ui_in<0>", "rst_n", "PWRUP", "CHOP", "SWAP", "clk",
             "uo_out<1>", "SD"]
    #- where the wires change between M4 and M5, and where they meet a pin
    TURN, EDGE = 95.2, 88.7
    DIODE = "sky130_fd_pr__diode_pw2nd_05v5_lc"
    #- the diode of SEL_REF, and the VGND bar below it
    YD, YBAR = 101, 99.7
    #- the supplies of the state machine: two bars at the top edge, and the middle
    #- of its straps
    YVDD, YVSS = 110.375, 111.2
    STRAPS = {"VDPWR": (11.52, 51.52), "VGND": (14.28, 54.28)}

    def x(self, net):
        return 146.74 - 2.76 * self.PINS.index(net)

    def y(self, net):
        "The height of a pin to the right on the state machine."
        return 105.6 - 2.04 * self.RIGHT.index(net)

    def rect(self, layout, net, layer, x1, y1, x2, y2):
        um = layout.um
        r = Rect(layer, round(x1 * um), round(y1 * um), round((x2 - x1) * um),
                 round((y2 - y1) * um))
        r.setNet(net)
        return r

    def wires(self):
        V, H, t, e, x, y = self.V, self.H, self.TURN, self.EDGE, self.x, self.y
        sel, top = "ui_in<1>", self.HEIGHT - 0.5
        return [
            #- from the pins of the tile, down and over the sampler
            (n, "M5", x(n), top, V, [("y", y(n)), ("x", t), "M4", ("x", e)])
            for n in self.RIGHT if n in self.PINS and not n.startswith("uo_")
        ] + [
            #- to the inverters
            ("PWRUP", "M4", e, y("PWRUP"), V, [
                ("x", t), "M5", ("x", 130.605), "M4", ("y", 90.3)]),
            ("CHOP", "M4", e, y("CHOP"), V, [
                ("x", t), "M5", ("x", 133.805), ("y", 90.1), "M4"]),
            ("SWAP", "M4", e, y("SWAP"), V, [
                ("x", t), "M5", ("x", 137.005), ("y", 90.1), "M4"]),
        ] + [
            #- to the pins of the sampler
            ("clk", "M5", 116.605, y("clk"), H, ["M4"]),
            ("uo_out<1>", "M4", e, y("uo_out<1>"), V, [
                ("x", t), "M5", ("x", 118.205), ("y", 82.1), "M4"]),
            ("SD", "M4", e, y("SD"), V, [("x", t), "M5", ("x", 115.005),
                                         "M4", ("y", 81.1)]),
            #- SEL_REF goes past the state machine
            (sel, "M5", x(sel), top, V, [("y", 94.6), "M3", ("x", 127.405),
                                         "M4", ("y", 90.3)]),
            (sel, "M2", x(sel), self.YD, V, ["M5"]),
            ("VGND", "M1", x(sel), self.YBAR, H, ["M2"]),
            ("VGND", "M2", 157.86, self.YBAR, "8cuts,2vcuts", ["M5"]),
            #- the bars to the straps of the tile, and to those of the state machine
            ("VDPWR", "M3", 151.855, self.YVDD, "8cuts,1vcuts", ["M5"]),
            ("VGND", "M3", 157.855, self.YVSS, "8cuts,1vcuts", ["M5"]),
        ] + [
            (n, "M3", xs, yb, "3cuts,1vcuts", ["M5"])
            for n, yb in (("VDPWR", self.YVDD), ("VGND", self.YVSS))
            for xs in self.STRAPS[n]]

    def beforeRoute(self, layout):
        super().beforeRoute(layout)
        um = layout.um
        #- the outline first: a cell is moved until its first shape is at 0, 0
        layout.add(self.rect(layout, "", "PR", 0, 0, self.WIDTH, self.HEIGHT))
        #- the state machine and the diode are placed below, by their origin
        for i in [i for i in layout.iterInstances() if i.instanceName != "xtop"]:
            layout.detachPlacementChild(i)
        top = layout.getInstanceFromInstanceName("xtop")
        top.moveTo(*(round(v * um) for v in self.SENSOR))
        layout.addPhysicalInstance("REYTEMP_CTRL", "xctrl",
                                   *(round(v * um) for v in self.CTRL))
        layout.addPhysicalInstance(self.DIODE, "xd0",
                                   round(self.x("ui_in<1>") * um),
                                   round(self.YD * um))
        self.drawTraces(self.wires())

    def afterRoute(self, layout):
        super().afterRoute(layout)
        add = lambda *a: layout.add(self.rect(layout, *a))
        x, yb = self.x("ui_in<1>"), self.YBAR
        add("VGND", "M2", x - 1.2, yb - 0.48, 160, yb + 0.48)
        add("VGND", "M1", x - 0.5, yb - 0.3, x + 0.5, self.YD - 0.6)
        add("VDPWR", "M3", 10.9, self.YVDD - 0.325, 153.5, self.YVDD + 0.325)
        add("VGND", "M3", 13.6, self.YVSS - 0.3, 159.5, self.YVSS + 0.3)
        for n, yt in (("VDPWR", self.YVDD), ("VGND", self.YVSS)):
            for xs in self.STRAPS[n]:
                add(n, "M5", xs - 0.6, 109.5, xs + 0.6, yt + 0.3)
        for n in self.DOWN:
            add(n, "M5", self.x(n) - 0.15, 109.5, self.x(n) + 0.15, self.HEIGHT)

    def afterPorts(self, layout):
        super().afterPorts(layout)
        for n in self.PINS:
            x = self.x(n)
            r = self.rect(layout, n, "M5", x - 0.15, self.HEIGHT - 1, x + 0.15,
                          self.HEIGHT)
            layout.add(r)
            p = layout.updatePort(n, r)
            #- the names in the template have [], the ones in a netlist <>
            p.label = n.replace("<", "[").replace(">", "]")
            p.direction = "output" if n.startswith(("uo_", "uio_o")) else "input"
