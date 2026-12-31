"""REYTEMP_BIAS: the bandgap loop. Its blocks have a
layout, and are not joined yet."""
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

    rows = [[res, swp, mir]]
    supplies = []
    routes = []
