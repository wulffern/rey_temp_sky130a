"""REYTEMP_OSC: two halves, REYTEMP_CMP, mirrored about the ring they share.
80 x 32 um, with a ring on VSS at both ends.

    x      0        16           24     40     56           64       80
           nmos a | caps, latch | pmos a|pmos b | caps, latch | nmos b

A net between the halves has one line across on M3, at a height where they have
nothing on that layer, and goes up or down on M2.

The supplies have no rail outside the cells. A bar on M3 lies on the tap cells,
VDD_1V8 on the upper ones and VSS on the lower, and meets M2 on the guard rings
of its own net.
"""
from cicpy.core.path import PITCH, pin
from cicpy.core.rect import Rect
from cicpy.sidecar import SidecarCell, Stack

A, B = "xblk_a", "xblk_b"
TWO, TALL = "2cuts,1vcuts", "1cuts,2vcuts"


def line(n):
    "a height, in pitches from the gate that VC comes in on"
    return pin(A, "VC", "y") + n * PITCH


class _Cell(Stack):
    "A finished cell."
    fill = False

    def beforeRoute(self, entry):
        "START is on a net the cell has already. It is joined in the parent."
        return True


class REYTEMP_OSC(SidecarCell):

    class blk_a(_Cell):
        match = r"^xcmp_a0$"

    class blk_b(_Cell):
        match = r"^xcmp_b0$"

    rows = [[blk_a, blk_b]]
    supplies = []
    routes = []

    @staticmethod
    def wire(net, start, stop, steps, options=TALL):
        return dict(net=net, start=(start, net), stop=(stop, net),
                    options=options, steps=steps)

    @property
    def paths(self):
        w = self.wire
        to = lambda blk, net: ("movex", pin(blk, net, "x"))
        return [
            w("VC", A, B, [("up", "M2"), ("movey", line(-10)), ("up", "M3"),
                           to(B, "VC"), ("down", "M2"),
                           ("movey", pin(B, "VC", "y")), ("down", "M1"),
                           ("end",)]),
            w("PWRUP_1V8", A, B, [("up", "M3"), to(B, "PWRUP_1V8"),
                                  ("down", "M1"), ("end",)]),
            w("IT", A, B, [("up", "M3"), to(B, "IT"), ("down", "M1"),
                           ("end",)], TWO),
            w("PWRUP_N_1V8", A, B, [("movey", line(2)), ("up", "M3"),
                                    to(B, "PWRUP_N_1V8"), ("down", "M2")]),
            #- the output of each half is the reset of the other
            w("RST_B", A, B, [("movey", line(23)), ("up", "M3"),
                              to(B, "RST_B"), ("down", "M2")]),
            w("RST_A", A, B, [("movey", line(35.5)), ("up", "M3"),
                              to(B, "RST_A"), ("down", "M2")]),
            #- out to the right
            w("OSC", A, A, [("up", "M3"),
                            ("movex", pin(B, "IBC<0>", "x") + 9 * PITCH)]),
        ]

    def beforeRoute(self, layout):
        """START of the two halves, which is on a net they have already: VSS
        in a, on the strap over the guard ring, and the power down in b, which
        makes the oscillator start from the same state every time."""
        super().beforeRoute(layout)
        a, b = (layout.getInstanceFromInstanceName(n) for n in (A, B))
        half = layout.parent.getLayoutCell("REYTEMP_CMP")
        r = half.getPort("START").get()
        for net, mirrored in (("VSS", False), ("PWRUP_N_1V8", True)):
            x = int(a.x1 + b.x2 - r.x2) if mirrored else int(r.x1)
            rect = Rect("M3", x, int(r.y1), int(r.width()), int(r.height()))
            rect.setNet(net)
            p = layout.path(net, "M3", start=[rect], stop=[rect], options=TALL)
            p.start()
            if mirrored:
                p.movex(p.pin(B, net, "x"))
            p.down("M2")

    def afterPlace(self, layout):
        from cicpy.core.sidecarcell import edgeRing
        super().afterPlace(layout)
        a, b = (layout.getInstanceFromInstanceName(n) for n in (A, B))
        a.moveTo(0, 0)
        b.setAngle("MY")
        b.moveTo(int(a.x2 - edgeRing(a.layoutcell, "right")), 0)
        b.updateBoundingRect()
        layout.updateBoundingRect()

    def afterRoute(self, layout):
        """The two supply bars. Not on the outer sides of p_in and n_steer,
        which do not go from bar to bar: their ring is joined to the next."""
        super().afterRoute(layout)
        a, b = (layout.getInstanceFromInstanceName(n) for n in (A, B))
        col = int(b.x2 - a.x1) // 10
        at = lambda k: (int(a.x1) + k * col, a.y1, a.y2)
        ring = int(a.x2 - b.x1)
        #- the capacitor plates come down on two of the rings
        layout.addGuardBar("VSS", "bottom",
                           [at(k) for k in (0, 1, 2, 8, 9, 10)],
                           bare=[at(k)[0] for k in (2, 8)], width=ring)
        layout.addGuardBar("VDD_1V8", "top", [at(k) for k in (4, 5, 6)],
                           width=ring)
