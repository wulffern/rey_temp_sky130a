"""REYTEMP_INV: the inverters of the control pins, two columns of rey_tr.

A block of the layout only: the inverters are in the schematic of REY_TEMP. PWRUP
and SEL_REF have the first column, CHOP and SWAP the second.
"""
from cicpy.sidecar import SidecarCell


class REYTEMP_INV(SidecarCell):

    place = {"mirror": True, "overlap": True}

    def afterRoute(self, layout):
        super().afterRoute(layout)
        layout.addColumnRails("VSS", "VDD_1V8", straps=["M2"])
        for net in ("PWRUP_N", "SEL_N", "CHOP_N", "SWAP_N", "PWRUP_B", "SEL_B",
                    "CHOP_B", "SWAP_B"):
            layout.addNetRoute(f"^{net}$", "bottom")
        for net in ("PWRUP_1V8", "SEL_REF_1V8", "CHOP_1V8", "SWAP_1V8"):
            layout.addNetRoute(f"^{net}$", "top")
