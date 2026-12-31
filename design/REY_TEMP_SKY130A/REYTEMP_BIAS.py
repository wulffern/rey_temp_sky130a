"""REYTEMP_BIAS: the bandgap loop, 144 um wide, with the amplifier in a row above.

    amplifier, turned                    |  room for the oscillator
    resistors, turned | bipolars | nmos, turned | taps | pmos, turned

The order is the one of 7680 that has the least wire. The three capacitors that
have no room above the resistors are above the bipolars.
"""
import math

from cicpy.core.path import PITCH, pin
from cicpy.core.rect import Rect
from cicpy.sidecar import Block, SidecarCell, Stack


class _Cell(Stack):
    "A finished cell."
    fill = False
    ongrid = False

    def beforeRoute(self, entry):
        return True


class REYTEMP_BIAS(SidecarCell):

    place = {"grid": 8}

    class mir(Block):
        "The current mirror and the start-up."
        cell = "REYTEMP_MIR"
        groups = ["xp_src_a", "xp_src_m", "xp_src_c", "xp_cas_a", "xp_cas_m",
                  "xp_cas_c", "xp_tie", "xp_su", "xp_sel", "xp_tail",
                  "xfill_cas1_", "xfill_cas2_", "xfill_start"]
        #- the outer half of its last guard ring is outside the grid
        ongrid = False

    class res(Block):
        "The resistors, with capacitors above."
        cell = "REYTEMP_RES"
        groups = ["xr_one", "xr_two", "xr_tail", "xr_dum", "xc_vdt", "xc_lpa"]
        ongrid = False

    class swp(Block):
        "SWAP, SEL_REF and start-up."
        cell = "REYTEMP_SWP"
        groups = ["xn_swp", "xn_sel", "xn_su"]
        ongrid = False

    class bip(_Cell):
        match = r"^xq0$"

    class ota(_Cell):
        match = r"^xota0$"

    class tap(_Cell):
        #- one of them has its nmos in use, to hold VSU in power down
        match = r"^(xtap_c<\d+>|xtap_vsu)$"
        order = [r"xtap_c<\d>", "xtap_vsu", r"xtap_c<1\d>"]

    class lpb0(_Cell):
        match = r"^xc_lpb<0>$"

    class lpb1(_Cell):
        match = r"^xc_lpb<1>$"

    class lpb2(_Cell):
        match = r"^xc_lpb<2>$"

    rows = [[res, bip, swp, tap, mir, lpb0, lpb1, lpb2, ota]]
    supplies = []
    routes = []

    #- between the two rows
    channel_ = 8 * PITCH

    def afterPlace(self, layout):
        """Every block to its column, by the middle of its first guard ring."""
        from cicpy.core.sidecarcell import length
        super().afterPlace(layout)
        inst = layout.getInstanceFromInstanceName
        m1 = lambda i: [r for r in i.layoutcell.flatMetal() if r.layer == "M1"]
        col = self.spec["place"]["grid"] * layout.um
        mir = m1(inst("xmir"))
        half = (int(max(r.x2 for r in mir) - min(r.x1 for r in mir))
                % col) // 2
        up = 4 * col + int(length(self.channel_, layout))
        #- (block, column, turned, height, its metal has half a ring outside)
        for name, k, turned, y, over in (
                ("xres", 0, True, 0, half), ("xbip", 8, False, 0, 0),
                ("xswp", 11, True, 0, half), ("xtap", 12, False, col // 4, None),
                ("xmir", 13, True, 0, half), ("xlpb0", 8, False, 3 * col, None),
                ("xlpb1", 9, False, 3 * col, None),
                ("xlpb2", 10, False, 3 * col, None),
                ("xota", 0, True, up, half)):
            i = inst(name)
            if turned:
                i.setAngle("MY")
            i.moveTo(0, 0)
            i.updateBoundingRect()
            if over is None:
                i.moveTo(k * col, y)
            else:
                xs = [r for r in m1(i)]
                lo, hi = min(r.x1 for r in xs), max(r.x2 for r in xs)
                box = i.layoutcell
                left = int(box.x2 - hi) if turned else int(lo - box.x1)
                i.moveTo(k * col - over - left, y)
            i.updateBoundingRect()
        layout.updateBoundingRect()

    #- the wires between the blocks: net, the layer and the place it starts on,
    #- and then x, y and the layer to change to in turn. In um from the corner
    #- of the first block, see at() and to().
    H, V = "2cuts,1vcuts", "1cuts,2vcuts"
    wires = [
        #- in the row of the resistors, from the bottom up
        ("RB0", "M1", 60.5, 11.2, V, ["M2", ("y", 4), "M3", ("x", 90.9), "M1"]),
        ("LPI", "M3", 126, 4.4, V, [("x", 100.7), "M2", ("y", 24.25), "M3",
                                    ("x", 89), "M5", ("x", 60)]),
        ("VB2", "M2", 86.23, 8, V, ["M3", ("x", 90.4)]),
        ("VB2", "M1", 90.4, 8, H, ["M3"]),
        ("VDS", "M1", 61.9, 8, H, ["M2", ("y", 9.2), "M3", ("x", 98.3), "M2",
                                   ("y", 25.6), "M3", ("x", 108.5), "M2"]),
        ("VD2", "M2", 84.9, 10.4, H, ["M3", ("x", 92.2), "M1"]),
        ("VC", "M3", 76, 12, V, [("x", 99.5), "M2", ("y", 16), "M3",
                                 ("x", 108)]),
        ("VR1", "M1", 91.5, 12, H, ["M2", ("y", 13.2), "M3", ("x", 12.2)]),
        ("I0", "M2", 91.85, 16.4, V, [("y", 14.6), "M3", ("x", 138.9), "M2",
                                      ("y", 24)]),
        ("I0", "M1", 139.2, 24, H, ["M2"]),
        ("VB2", "M1", 107.4, 16, H, ["M2", ("y", 16.8), "M3", ("x", 86)]),
        ("SEL_N", "M1", 88.96, 8, V, ["M2", ("y", 18.4), "M3", ("x", 106.5),
                                      "M2", ("y", 16.4), "M1"]),
        ("I1", "M1", 91.23, 22, V, ["M3", ("x", 101.9), "M2", ("y", 24), "M3",
                                    ("x", 116.8)]),
        ("I1", "M1", 116.8, 24, H, ["M3"]),
        ("VD2", "M3", 22, 28, V, ["M2", ("y", 26), "M3", ("x", 68), "M2",
                                    ("y", 20)]),
        ("VDD_1V8", "M4", 60, 28, V, [("x", 104), "M1"]),
        ("VSU", "M1", 97.25, 19.2, H, ["M2", ("y", 22.75)]),
        ("VSU", "M2", 97.25, 22.75, V, ["M3", ("x", 107.2), "M1"]),
        ("PWRUP_N_1V8", "M1", 99.5, 18.75, H, ["M2", ("y", 29.45)]),
        ("PWRUP_N_1V8", "M2", 99.5, 29.45, V, ["M3", ("x", 104.93), "M2"]),
        #- to the amplifier, straight up or on a track between the rows
        ("VR1", "M1", 12.6, 8, H, ["M2"]),
        ("VR1", "M2", 12.6, 8, V, [("x", 12.2), ("y", 40.8)]),
        ("VR1", "M2", 12.2, 13.2, V, ["M3"]),
        ("VTAIL", "M1", 61.9, 3.2, H, ["M2", ("x", 63.2), ("y", 32.95)]),
        ("VTAIL", "M2", 63.2, 32.95, V, ["M3", ("x", 44.6), "M2", ("y", 47.2)]),
        ("VC", "M3", 72, 12, V, ["M2", ("y", 32.95), "M3", ("x", 67.85), "M2",
                                 ("y", 40.8)]),
        ("VCP", "M3", 119, 20.4, V, ["M2", ("y", 33.7), "M3", ("x", 60), "M2",
                                        ("y", 42.9), "M3"]),
        ("PWRUP_N_1V8", "M1", 104.93, 28.4, V, ["M2", ("y", 34.45), "M3",
                                               ("x", 62), "M2", ("y", 45.2),
                                               "M3"]),
        ("VDD_1V8", "M1", 110, 31.2, V, ["M2", ("y", 35.2), "M3", ("x", 48),
                                         "M2", ("y", 39)]),
        ("VSS", "M1", 16, 31, V, ["M2", ("y", 39)]),
        ("VSS", "M1", 64, 31, V, ["M2", ("y", 39)]),
    ]

    def beforeRoute(self, layout):
        super().beforeRoute(layout)
        bip = layout.getInstanceFromInstanceName("xbip")
        um = layout.um
        #- the bipolars begin at column 8, and Q1 is in the middle of them
        x0, y0 = int(bip.x1) - 64 * um, int(bip.y1)
        port = bip.instancePorts["VC"].get()
        px, py = (port.centerX() - x0) / um, (port.centerY() - y0) / um
        pitch = self._pitch(layout) / um
        #- a hair past the grid point, since it is cut to a whole number
        n = lambda d: d / pitch + math.copysign(1e-7, d)
        to = {"x": lambda v: pin("xbip", "VC", "x") + n(v - px) * PITCH,
              "y": lambda v: pin("xbip", "VC", "y") + n(v - py) * PITCH}
        order = ["M1", "M2", "M3", "M4", "M5"]
        for net, layer, x, y, cuts, steps in self.wires:
            half = um // 10
            r = Rect(layer, round(x0 + x * um) - half, round(y0 + y * um) - half,
                     2 * half, 2 * half)
            r.setNet(net)
            p = layout.path(net, layer, start=[r], stop=[r], options=cuts)
            p.start()
            for s in steps:
                if isinstance(s, str):
                    up = order.index(s) > order.index(layer)
                    (p.up if up else p.down)(s)
                    layer = s
                else:
                    (p.movex if s[0] == "x" else p.movey)(to[s[0]](s[1]))

    def afterRoute(self, layout):
        "The supply bar of the lower row. That of VDD_1V8 is in REYTEMP_MIR."
        super().afterRoute(layout)
        mir = layout.getInstanceFromInstanceName("xmir")
        res = layout.getInstanceFromInstanceName("xres")
        col = self.spec["place"]["grid"] * layout.um
        x0 = int(layout.getInstanceFromInstanceName("xbip").x1) - 8 * col
        ring = int(mir.x2 - mir.x1) - 5 * col
        at = lambda k: (x0 + k * col, int(res.y1), int(res.y1) + 4 * col)
        #- not up the first ring, where the plates of the capacitors come down
        layout.addGuardBar("VSS", "bottom",
                           [at(k) for k in (2, 4, 6, 8, 11, 12)], width=ring)

    @staticmethod
    def _pitch(layout):
        from cicpy.core.sidecarcell import length
        return length(1 * PITCH, layout)
