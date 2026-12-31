"""REYTEMP_BIP: Q1 in the middle of the eight of Q2, 24 x 24 um.

    q2<2>  q2<4>  q2<7>
    q2<1>  q1     q2<6>
    q2<0>  q2<3>  q2<5>

The emitters and the bases are joined up the columns on M2, around Q1 in the
middle one, and across on M3. The base of Q1 is on VSS, and that of Q2 is a net
of its own, which can turn it off.
"""
from cicpy.core.path import PITCH, pin
from cicpy.sidecar import SidecarCell, Stack

TWO, TALL = "2cuts,1vcuts", "1cuts,2vcuts"


class _Col(Stack):
    group = "bip"
    fill = False
    blocked = [("VSS", "the ring around every transistor carries it")]


class REYTEMP_BIP(SidecarCell):

    place = {"grid": 8}

    class left(_Col):
        match = r"^xq2<[0-2]>$"
        order = [r"xq2<0>", r"xq2<1>", r"xq2<2>"]
        paths = [dict(net=net, layer="M2", start=("xq2<0>", net),
                      stop=("xq2<2>", net),
                      steps=[("movey", pin("xq2<2>", net, "y")), ("end",)])
                 for net in ("VD2", "VB2")]

    class mid(_Col):
        match = r"^(xq1|xq2<[34]>)$"
        order = [r"xq2<3>", "xq1", r"xq2<4>"]
        paths = [dict(net=net, layer="M2", start=("xq2<3>", net),
                      stop=("xq2<4>", net),
                      steps=[("movex", x), ("movey", pin("xq2<4>", net, "y")),
                             ("end",)])
                 for net, x in (
                     ("VD2", pin("xq2<3>", "VD2", "x1") - 1.25 * PITCH),
                     ("VB2", pin("xq2<3>", "VB2", "x") + 2.5 * PITCH))]

        def beforeRoute(self, entry):
            "The base of Q1, to the ring around it."
            q1 = self.layout.getInstanceFromInstanceName("xq1")
            base = next(q.get() for q in q1.children
                        if q.isPort() and q.childName == "B").getCopy()
            p = self.layout.path("VSS", "M2", start=[base], stop=[base],
                                 options=TALL)
            p.start()
            p.movex(pin("xq2<3>", "VB2", "x") + 1.25 * PITCH)
            p.down("M1")

    class right(_Col):
        match = r"^xq2<[5-7]>$"
        order = [r"xq2<5>", r"xq2<6>", r"xq2<7>"]
        paths = [dict(net=net, layer="M2", start=("xq2<5>", net),
                      stop=("xq2<7>", net),
                      steps=[("movey", pin("xq2<7>", net, "y")), ("end",)])
                 for net in ("VD2", "VB2")]

    rows = [[left, mid, right]]
    supplies = [{"net": "VSS"}]
    routes = []

    @property
    def paths(self):
        "One line on M3 for each net."
        out = []
        for net, y, via in (
                ("VD2", pin("xmid", "VD1", "y") - 8 * PITCH, TWO),
                ("VB2", pin("xmid", "VD1", "y") + 8 * PITCH, TALL)):
            out.append(dict(net=net, start=("xleft", net), stop=("xright", net),
                            options=via, steps=[
                                ("movey", y), ("up", "M3"),
                                ("movex", pin("xright", net, "x"))]))
            out += [dict(net=net, start=(c, net), stop=("xleft", net),
                         options=via, steps=[("movey", y), ("up", "M3")])
                    for c in ("xmid", "xright")]
        return out + [dict(net="VD1", start=("xmid", "VD1"),
                           stop=("xmid", "VD1"), options=TWO, steps=[
                               ("up", "M3"),
                               ("movex", pin("xleft", "VD2", "x"))])]
