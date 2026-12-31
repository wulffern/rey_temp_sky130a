"""REYTEMP_OSC: two comparators, mirrored about the ring they share, and the
latch on the ring of the second one. 88 x 32 um and the supply rails.

    x      0        16    24     40     56    64       80     88
           nmos a | caps | pmos a|pmos b | caps | nmos b | latch

A net between the blocks has one line across on M3, at a height where the
comparators have nothing on that layer, and goes up or down on M2.
"""
from cicpy.core.path import PITCH, pin
from cicpy.core.rect import Rect
from cicpy.sidecar import SidecarCell, Block, Stack

A, B, LATCH = "xblk_a", "xblk_b", "xblk_latch"
TWO, TALL = "2cuts,1vcuts", "1cuts,2vcuts"


def line(n):
    "a height, in pitches from the gate that VC comes in on"
    return pin(A, "VC", "y") + n * PITCH


class _Cell(Stack):
    "A finished cell."
    fill = False


class REYTEMP_OSC(SidecarCell):

    class blk_a(_Cell):
        match = r"^xcmp_a0$"

    class blk_b(_Cell):
        match = r"^xcmp_b0$"

    class blk_latch(Block):
        cell = "REYTEMP_LATCH"
        groups = ["xlatch"]

    rows = [[blk_a, blk_b, blk_latch]]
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
        latch = lambda net: ("movey", pin(LATCH, net, "y"))
        #- a pin on M1 in both comparators, and the line between them
        both = lambda net, y: [
            w(net, A, B, [("up", "M2"), ("movey", y), ("up", "M3"),
                          to(B, net), ("down", "M2"),
                          ("movey", pin(B, net, "y")), ("down", "M1"),
                          ("end",)])]
        return both("VC", line(-10.5)) + both("PWRUP_1V8", line(-12)) + [
            w("IT", A, B, [("movey", pin(A, "IT", "y1") + 0.25 * PITCH),
                           to(B, "IT")]),
            w("PWRUP_N_1V8", A, B, [("movey", line(9.5)), ("up", "M3"),
                                    to(B, "PWRUP_N_1V8"), ("down", "M2")]),
            #- to the latch
            w("PWRUP_N_1V8", B, LATCH, [
                latch("PWRUP_N_1V8"), ("up", "M3"),
                to(LATCH, "PWRUP_N_1V8")]),
            w("CMPO_A", A, LATCH, [latch("CMPO_A"), ("up", "M3"),
                                   to(LATCH, "CMPO_A")]),
            w("CMPO_B", B, LATCH, [latch("CMPO_B"), ("up", "M3"),
                                   to(LATCH, "CMPO_B")]),
            #- RST_B: the reset of a, the switch of b
            w("RST_B", A, LATCH, [("movey", line(16)), ("up", "M3"),
                                  to(LATCH, "RST_B"), ("down", "M2")]),
            w("RST_B", B, LATCH, [("up", "M2"), ("movey", line(16)),
                                  ("up", "M3")]),
            #- RST_A: the switch of a, the reset of b
            w("RST_A", A, B, [("up", "M2"), ("movey", line(29.5)),
                              ("up", "M3"), to(B, "RST_A"), ("down", "M2")]),
            w("RST_A", B, LATCH, [("movey", line(21)), ("up", "M3"),
                                  to(LATCH, "RST_A"), ("down", "M2")]),
        ]

    def afterPlace(self, layout):
        from cicpy.core.sidecarcell import edgeRing
        super().afterPlace(layout)
        a, b, latch = (layout.getInstanceFromInstanceName(n)
                       for n in (A, B, LATCH))
        a.moveTo(0, 0)
        b.setAngle("MY")
        b.moveTo(int(a.x2 - edgeRing(a.layoutcell, "right")), 0)
        b.updateBoundingRect()
        #- three and a half rows of transistors up. There the contacts of the
        #- two cells on the ring they share lie on each other, and the inputs
        #- of the latch meet free lines
        row = int(b.x2 - a.x1) // 20
        latch.moveTo(int(b.x2), 7 * row // 2)
        layout.updateBoundingRect()

    def beforeRoute(self, layout):
        "A rail over the row and one under it, with M2 on them."
        layout.updateBoundingRect()
        for net, side in (("VDD_1V8", "t"), ("VSS", "b")):
            layout.addRouteRing("M1", net, side, widthmult=3, spacemult=2,
                                straps=["M2"])
        super().beforeRoute(layout)

    def afterRoute(self, layout):
        """M2 over the guard rings, up or down to the rail of their net. Not
        on the outer sides of p_in and n_steer, which do not reach a rail:
        their ring is joined to the next one."""
        from cicpy.core.routering import strap_over
        super().afterRoute(layout)
        a, b, latch = (layout.getInstanceFromInstanceName(n)
                       for n in (A, B, LATCH))
        ring = int(a.x2 - b.x1)
        #- the columns are a tenth of the two comparators
        col = int(b.x2 - a.x1) // 10
        step = PITCH.resolve("M4")
        plate = int(a.instancePorts["VSS"].get().y2) + step
        vss = [(a, k) for k in (0, 1, 2, 8, 9, 10)]
        vdd = [(a, k) for k in (4, 5, 6)] + [(latch, 11)]
        for net, side, where in (("VDD_1V8", "t", vdd), ("VSS", "b", vss)):
            rail = layout.named_rects[f"rail_{side}_{net}"]
            for inst, k in where:
                y1 = min(int(inst.y1), int(rail.y1))
                y2 = max(int(inst.y2), int(rail.y2))
                bar = Rect("M1", int(a.x1) + k * col - ring // 2, y1, ring,
                           y2 - y1)
                metal = Rect("M2", bar.x1, bar.y1, bar.width(), bar.height())
                #- the capacitor plates come down on two of the rings: no
                #- stitch there, only metal
                gaps = [(plate - 2 * step, plate + 2 * step)] \
                    if net == "VSS" and k in (2, 8) else []
                for r in [bar, metal]:
                    r.net = net
                    layout.add(r)
                for r in strap_over(layout, bar, ["M2"], gaps):
                    r.net = net
