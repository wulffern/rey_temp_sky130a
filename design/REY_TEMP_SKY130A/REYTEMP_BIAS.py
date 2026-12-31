"""REYTEMP_BIAS: the bandgap loop. Only the pmos have a layout so far."""
from cicpy.sidecar import Block, SidecarCell


class REYTEMP_BIAS(SidecarCell):

    place = {"grid": 8}

    class mir(Block):
        "The current mirror and the start-up."
        cell = "REYTEMP_MIR"
        #- the outer half of its last guard ring is outside the grid
        ongrid = False
        groups = ["xp_src_a", "xp_src_m", "xp_src_c", "xp_cas_a", "xp_cas_m",
                  "xp_cas_c", "xp_tie", "xp_su", "xp_sel", "xp_tail",
                  "xfill_cas1_", "xfill_cas2_", "xfill_start"]

    rows = [[mir]]
    supplies = []
    routes = []
