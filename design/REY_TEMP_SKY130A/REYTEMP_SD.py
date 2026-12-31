"""REYTEMP_SD: the sampler, three columns of rey_tr on shared guard rings.

Two flip-flops in each of xda and xdb, and the gates in xdc, in the order of the
instance names from the bottom up. The samples go up the first column and down
the second.
"""
from cicpy.sidecar import SidecarCell


class REYTEMP_SD(SidecarCell):

    place = {"mirror": True, "overlap": True}

    def afterRoute(self, layout):
        "The rails, the nets inside, and then the ones that leave."
        super().afterRoute(layout)
        layout.addColumnRails("VSS", "VDD_1V8", straps=["M2"])
        for net in ("CK", "Q1", "Q2", "Q3", "Q4", "DQ", "SD_N"):
            layout.addNetRoute(f"^{net}$")
        for net in ("OSC", "CK_1V8", "SD_1V8", "OSC_TEMP_1V8", "BS_1V8"):
            layout.addNetRoute(f"^{net}$", "bottom")
