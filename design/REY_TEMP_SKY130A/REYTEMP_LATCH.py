"""REYTEMP_LATCH: the set/reset latch of the oscillator, one column of logic.

A block of the layout only: the cells are in the schematic of REYTEMP_OSC.
From the bottom: the buffer of comparator a, the two NOR gates, the OR gate of
comparator b, and the buffer to OSC.
"""
from cicpy.sidecar import SidecarCell


class REYTEMP_LATCH(SidecarCell):
    place = {"overlap": True}

    def afterRoute(self, layout):
        super().afterRoute(layout)
        for net in ("SA", "SB", "RST_A", "RST_B"):
            layout.addNetRoute(f"^{net}$")
        for net in ("CMPO_A", "CMPO_B", "PWRUP_N_1V8"):
            layout.addNetRoute(f"^{net}$", "left")
        layout.addNetRoute("^OSC$", "right")
        #- the level above meets these two anywhere on their M2 wire
        for net in ("RST_A", "RST_B"):
            bar = max((m for m in layout.flatMetal() if m.layer == "M2"
                       and m.isVertical() and m.net == net),
                      key=lambda m: m.height())
            layout.updatePort(net, bar.getCopy(), routeLayer="M2")
