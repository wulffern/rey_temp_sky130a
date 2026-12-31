"""REY_TEMP: the top, 161 x 110 um, for a Tiny Tapeout tile.

    .                       | sampler | inverters |            | VDD | VSS
    amplifier, in the bias  | oscillator                       |     |
    the rest of the bias                                       |     |

The sampler is where the flip-flops are 15 um from the timing capacitors, which
takes 15 % more wire than the shortest there is.
"""
from cicpy.core.rect import Rect
from cicpy.sidecar import Block, SidecarCell, Stack


class _Cell(Stack):
    "A finished cell."
    fill = False
    ongrid = False

    def beforeRoute(self, entry):
        return True


class REY_TEMP(SidecarCell):

    place = {"grid": 8}

    class bias(_Cell):
        match = r"^xbias0$"

    class osc(_Cell):
        match = r"^xosc0$"

    class sd(_Cell):
        match = r"^xsd0$"

    class inv(Block):
        "The inverters of the control pins."
        cell = "REYTEMP_INV"
        groups = ["xinva", "xinvb"]
        ongrid = False

    rows = [[bias, osc, sd, inv]]
    supplies = []
    routes = []

    #- (block, x, y) in um, of the first metal of the block from the corner of
    #- the tile. The oscillator is on the last guard ring of the amplifier
    PLACE = [("xbias", 0, 0.2), ("xosc", 80.22, 37.2), ("xsd", 64.5, 80.2),
             ("xinv", 93.5, 80.2)]

    def afterPlace(self, layout):
        super().afterPlace(layout)
        for name, x, y in self.PLACE:
            i = layout.getInstanceFromInstanceName(name)
            m1 = [r for r in i.layoutcell.flatMetal() if r.layer == "M1"]
            i.moveTo(0, 0)
            i.updateBoundingRect()
            dx = min(r.x1 for r in m1) - i.layoutcell.x1
            dy = min(r.y1 for r in m1) - i.layoutcell.y1
            i.moveTo(round(x * layout.um - dx), round(y * layout.um - dy))
            i.updateBoundingRect()
        layout.updateBoundingRect()

    #- Wires, see drawTraces in cicpy, in um from the middle of the first guard
    #- ring. Up through the blocks on M2, across between the rows on M3, into the
    #- logic on M4, and to the pins of the tile on M5.
    V, H = "1cuts,2vcuts", "2cuts,1vcuts"
    #- the tracks between the oscillator and the logic, from the bottom
    T = [69.9 + 0.8 * k for k in range(13)]
    LOGIC = ["M4", ("y", 80.2)]
    TOP = ("y", 110.4)
    #- the pins of the tile, from the right in the Tiny Tapeout template, see
    #- tt_um_rey_temp_analogicus.py for where the sensor is in the tile
    PINS = {net: 146.135 - 2.76 * k for net, k in (
        ("CK_1V8", 1), ("PWRUP_1V8", 3), ("SEL_REF_1V8", 4), ("CHOP_1V8", 5),
        ("SWAP_1V8", 6), ("SD_1V8", 7), ("OSC_TEMP_1V8", 19), ("BS_1V8", 20))}

    def wires(self):
        V, H, T, LOGIC, TOP, x = (self.V, self.H, self.T, self.LOGIC, self.TOP,
                                  self.PINS)
        into = lambda v, k: [("y", T[k]), "M3", ("x", v)] + LOGIC
        return [
            #- the bias to the oscillator
            ("VC", "M3", 72, 32.95, V, [("x", 110.9), "M2", ("y", 39.2),
                                        "M3"]),
            ("IT", "M1", 93.12, 27.4, V, ["M2", ("y", 30.3), ("x", 94),
                                          ("y", 64.8), "M3", ("x", 100)]),
            ("IBC<1>", "M1", 116.16, 28, H, ["M2"]),
            ("IBC<1>", "M2", 116.16, 28, V, [
                ("y", 36.4), "M3", ("x", 86.6), "M2", ("y", 67.6),
                ("x", 85.45)]),
            ("IBC<0>", "M1", 139.84, 28, H, ["M2"]),
            ("IBC<0>", "M2", 139.84, 28, V, [
                ("y", 33.7), "M3", ("x", 153.4), "M2", ("y", 67.6),
                ("x", 154.55)]),
            #- the output of the amplifier, on the upper plates
            ("LPI", "M3", 76, 63.2, V, [("x", 77.5), "M5", ("y", 28)]),
            #- the oscillator to the sampler
            ("OSC", "M3", 106.2, 57.6, V, ["M2"] + into(69.3, 0)),
            #- the control pins, from the inverters
            ("PWRUP_B", "M3", 45, 61.2, V, [
                "M2", ("y", T[1]), "M3", ("x", 114), "M2", ("y", 41.2), "M3",
                ("x", 118)]),
            ("PWRUP_B", "M3", 95.1, T[1], V, LOGIC),
            ("CHOP_B", "M2", 73.66, 64.8, V, into(107.9, 2)),
            ("CHOP_N", "M2", 74.56, 61, V, [("x", 74.25)] + into(106.3, 3)),
            ("SEL_N", "M2", 88.96, 18.4, V, into(98.3, 4)),
            ("SWAP_B", "M2", 89.66, 28.4, V, into(109.5, 5)),
            ("SWAP_N", "M2", 90.56, 24.4, V, into(104.7, 6)),
            ("SEL_B", "M1", 88.96, 4, V, ["M2", ("y", 5.4), "M3", ("x", 94.9),
                                          "M2"] + into(93.5, 7)),
            ("PWRUP_N", "M3", 91.2, 34.45, V, ["M2"] + into(96.7, 8)),
            ("PWRUP_N", "M2", 91.2, 45.2, V, ["M3"]),
            #- the pins of the tile
            ("CK_1V8", "M5", x["CK_1V8"], 110.4, V, [
                ("y", T[9]), "M3", ("x", 84.5)] + LOGIC),
            ("SD_1V8", "M5", x["SD_1V8"], 110.4, V, [
                ("y", T[10]), "M3", ("x", 82.9)] + LOGIC),
            ("OSC_TEMP_1V8", "M4", 81.3, 80.2, V, [
                ("y", T[11]), "M3", ("x", 92.3), "M5", ("y", 109.4),
                ("x", x["OSC_TEMP_1V8"]), TOP]),
            ("BS_1V8", "M4", 86.1, 80.2, V, [
                ("y", T[12]), "M3", ("x", x["BS_1V8"]), "M5", TOP]),
        ] + [
            (net, "M5", x[net], 110.4, V, [("y", y), "M3", ("x", to), "M4",
                                           ("y", 89.7)])
            for net, y, to in (("PWRUP_1V8", 91, 99.9),
                               ("SEL_REF_1V8", 91.8, 96.7),
                               ("CHOP_1V8", 92.6, 103.1),
                               ("SWAP_1V8", 93.4, 106.3))]

    #- the supplies: (net, layer, x1, y1, x2, y2), and where a bar meets the
    #- wide wire of its net, on M5 to the right
    BARS = [("VDD_1V8", "M5", 149, 2, 153.5, 109.1),
            ("VSS", "M5", 155, 2, 159.5, 109.1),
            ("VSS", "M3", 95, 0.2, 159.5, 1.4),
            ("VDD_1V8", "M3", 143, 30.6, 153.5, 31.8),
            ("VSS", "M2", 88, 80, 159.5, 80.96),
            ("VDD_1V8", "M2", 109, 88.96, 153.5, 89.92),
            ("VDD_1V8", "M2", 88, 108.16, 153.5, 109.12)]
    VIAS = [("VSS", "M3", 157.25, 37.6), ("VSS", "M2", 157.25, 80.48),
            ("VDD_1V8", "M3", 151.25, 68), ("VDD_1V8", "M3", 151.25, 31.2),
            ("VDD_1V8", "M2", 151.25, 89.44), ("VDD_1V8", "M2", 151.25, 108.64)]

    def beforeRoute(self, layout):
        super().beforeRoute(layout)
        um = layout.um
        #- the bias stands 0.2 um up, and the finished cell begins at its corner
        self.origin = (round(0.48 * um), round(0.2 * um))
        self.drawTraces(self.wires() + [
            (net, layer, x, y, "8cuts,2vcuts", ["M5"])
            for net, layer, x, y in self.VIAS], self.origin)

    def rect(self, layout, net, layer, x1, y1, x2, y2):
        um, (x0, y0) = layout.um, self.origin
        r = Rect(layer, round(x0 + x1 * um), round(y0 + y1 * um),
                 round((x2 - x1) * um), round((y2 - y1) * um))
        r.setNet(net)
        return r

    def afterRoute(self, layout):
        super().afterRoute(layout)
        for bar in self.BARS:
            layout.add(self.rect(layout, *bar))

    def afterPorts(self, layout):
        "The pins at the top edge, and the supplies on their wide wires."
        super().afterPorts(layout)
        for net, x in self.PINS.items():
            layout.updatePort(net, self.rect(layout, net, "M5", x - 0.15, 109.9,
                                             x + 0.15, 110.4))
        for bar in self.BARS[:2]:
            layout.updatePort(bar[0], self.rect(layout, *bar))
