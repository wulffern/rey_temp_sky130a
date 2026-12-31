"""REYTEMP_SWP: the nmos of REYTEMP_BIAS, one column, 8 x 32 um.

A block of the layout only: the transistors are in the schematic of
REYTEMP_BIAS. From the bottom: the two that select the current, the start-up,
and the four switches of SWAP, in the order 0, 3, 1, 2, so that neighbours share
VR1, I1 and IT.
"""
from cicpy.core.path import (PITCH, left_of_pins, pin, right_of_pins)
from cicpy.sidecar import SidecarCell, Stack

TALL = "1cuts,2vcuts"


class REYTEMP_SWP(SidecarCell):

    place = {"grid": 8}

    class col(Stack):
        group = "nmos"
        match = r"^xn_(sel\d|su0|swp\d)$"
        order = ["xn_sel2", "xn_sel1", "xn_su0", "xn_swp0", "xn_swp3",
                 "xn_swp1", "xn_swp2"]
        blocked = [("VSS", "the guard ring carries it")]

        @property
        def paths(self):
            def over(net, low, high, out=0):
                "On M2, over the gates of others, `out` pitches beside the pins."
                side = [("movex", pin(low, net, "x") + out * PITCH)] if out \
                    else []
                return dict(net=net, layer="M1", start=(low, net),
                            stop=(high, net), options=TALL, steps=side + [
                                ("up", "M2"), ("movey", pin(high, net, "y")),
                                ("down", "M1"), ("end",)])
            rail = lambda net, where, pins: dict(
                net=net, layer="M1", pins=pins, steps=[("trunk", where)])
            return [over("SWAP_N", "xn_swp0", "xn_swp1"),
                    over("SWAP", "xn_swp3", "xn_swp2", 1.5),
                    dict(over("I0", "xn_swp0", "xn_swp2"),
                         options="2cuts,1vcuts"),
                    rail("I1", right_of_pins(), r"^xn_swp[13]$"),
                    rail("IT", left_of_pins(), r"^xn_swp[12]$"),
                    rail("VR1", left_of_pins(), r"^xn_swp[03]$"),
                    #- the diode up to the switch above, past its own source
                    dict(net="VR1", layer="M1", start=("xn_su0", "VR1"),
                         stop=("xn_swp0", "VR1"), steps=[
                             ("movex", pin("xn_swp0", "I0", "x2")),
                             ("movey", pin("xn_swp0", "VR1", "y")),
                             ("movex", pin("xn_swp0", "VR1", "x"))])]

    rows = [[col]]
    supplies = [{"net": "VSS"}]
    routes = []
