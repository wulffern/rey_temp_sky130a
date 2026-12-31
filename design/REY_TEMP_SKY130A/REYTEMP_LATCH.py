"""REYTEMP_LATCH: half of the latch of the oscillator, 8 x 8 um of rey_tr.

A block of the layout only: the cells are in the schematic of REYTEMP_CMP.
From the bottom: the OR gate that takes the comparator, the NOR gate that is
its half of the latch, and the buffer to the output. The wires on M2 are in
the middle, and leave the sides to the comparator.
"""
from cicpy.sidecar import SidecarCell


class REYTEMP_LATCH(SidecarCell):

    def afterRoute(self, layout):
        super().afterRoute(layout)
        for net in ("SET", "RST"):
            layout.addNetRoute(f"^{net}$")
        layout.addNetRoute("^START$", "left")
        layout.addNetRoute("^CMPO$", "right")
        #- the level above meets it anywhere on its M2 wire
        bar = max((m for m in layout.flatMetal() if m.layer == "M2"
                   and m.isVertical() and m.net == "RST"),
                  key=lambda m: m.height())
        layout.updatePort("RST", bar.getCopy(), routeLayer="M2")
