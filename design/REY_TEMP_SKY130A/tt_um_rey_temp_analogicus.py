"""tt_um_rey_temp_analogicus: REY_TEMP in a Tiny Tapeout tile, 161 x 111.52 um.

The sensor has all of its pins at the top edge already. The tile adds a diode to
each input, for the antenna rules, and a resistor in metal from each output that
nothing drives to VGND.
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
    #- the sensor in the tile: no layer goes past the edge
    X0, Y0 = 0.125, 0.64
    #- the pins at the top edge by the Tiny Tapeout template, from the right
    PINS = ["ena", "clk", "rst_n"] + [
        f"{bus}<{k}>" for bus in ("ui_in", "uio_in", "uo_out", "uio_out",
                                  "uio_oe") for k in range(8)]
    INPUTS = [f"ui_in<{k}>" for k in range(5)] + ["clk"]
    DRIVEN = ["uo_out<0>", "uo_out<1>"]
    DIODE = "sky130_fd_pr__diode_pw2nd_05v5_lc"
    #- the diodes, and the VGND bar below them
    YD, YBAR = 101, 99.7
    #- the resistors, from this height, and the bar on VGND below them
    YR = 109.7

    def x(self, net):
        return 146.74 - 2.76 * self.PINS.index(net)

    def tied(self):
        return [n for n in self.PINS
                if n.startswith(("uo_", "uio_o")) and n not in self.DRIVEN]

    def rect(self, layout, net, layer, x1, y1, x2, y2):
        um = layout.um
        r = Rect(layer, round(x1 * um), round(y1 * um), round((x2 - x1) * um),
                 round((y2 - y1) * um))
        r.setNet(net)
        return r

    def beforeRoute(self, layout):
        super().beforeRoute(layout)
        um = layout.um
        #- the outline first: a cell is moved until its first shape is at 0, 0
        layout.add(self.rect(layout, "", "PR", 0, 0, self.WIDTH, self.HEIGHT))
        #- the diodes and the resistors of the netlist have no cell of their own
        for i in [i for i in layout.iterInstances() if not i.width()]:
            layout.detachPlacementChild(i)
        top = layout.getInstanceFromInstanceName("xtop")
        top.moveTo(round(self.X0 * um), round(self.Y0 * um))
        for net in self.INPUTS:
            layout.addPhysicalInstance(self.DIODE, f"xd{self.PINS.index(net)}",
                                       round(self.x(net) * um),
                                       round(self.YD * um))
        V, H, yb = self.V, self.H, self.YBAR
        self.drawTraces(
            #- each diode to the wire of its pin, and its ring to the bar
            [(n, "M2", self.x(n), self.YD, V, ["M5"]) for n in self.INPUTS]
            + [("VGND", "M1", self.x(n), yb, H, ["M2"]) for n in self.INPUTS]
            #- the bars on VGND to the supply, and to the ring of the sampler
            + [("VGND", "M2", 157.86, yb, "8cuts,2vcuts", ["M5"]),
               ("VGND", "M2", 62, 81.32, "2cuts,2vcuts", ["M5"])])

    def afterRoute(self, layout):
        super().afterRoute(layout)
        yb, yr = self.YBAR, self.YR
        add = lambda *a: layout.add(self.rect(layout, *a))
        add("VGND", "M2", 125, yb - 0.48, 160, yb + 0.48)
        for n in self.INPUTS:
            add("VGND", "M1", self.x(n) - 0.5, yb - 0.3, self.x(n) + 0.5,
                self.YD - 0.6)
        add("VGND", "M5", 30, yr - 0.6, 89.5, yr)
        add("VGND", "M5", 61.4, 80.84, 62.6, yr)
        add("VGND", "M2", 61.4, 80.84, 65, 81.8)
        for n in self.tied():
            x = self.x(n)
            add(n, "M5_res", x - 0.15, yr, x + 0.15, yr + 0.3)
            add(n, "M5", x - 0.15, yr + 0.3, x + 0.15, self.HEIGHT)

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
