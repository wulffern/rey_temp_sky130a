"""Draw an xschem schematic where a cictikz figure is.

The figure gives the topology: every symbol and wire goes in the same place in the
schematic, with the symbols of our own libraries. cictikz reads the nets from the
wires. What the figure leaves out, such as bulks and the transistors for power
down, comes from the table the caller gives.

    fig = Figure("tikz/reytemp_ota.tex", nets={"V_O": "VO"},
                 names={"DA": ("M1", "drain")})
    fig.draw(sheet, {"M1": Device("LIB/PCH.sym", "xp_in_a[1:0]", B="VDD")})
"""
from dataclasses import dataclass, field

from cictikz.readers.tikz import read_tikz
from cictikz.symbols import SymbolRegistry
from cicpy.eda.schgen import DOWN, LEFT, RIGHT, UP

#- xschem units for a unit of the figure. A transistor is 1.6 high in the figure
#- and 120 here, and the symbol itself is 60
SCALE = 75
PINS = {"drain": "D", "gate": "G", "source": "S", "plus": "A", "minus": "B"}
SUPPLY = {"GND": ("VSS", DOWN), "VDD": ("VDD_1V8", UP)}


@dataclass
class Device:
    """What a symbol in the figure stands for.

    name  the instance, a bus for several in parallel
    pins  nets of the pins the figure does not show, like B="VSS", and of those
          that have another net than the wire, like S="VDD,CB[1:5]"
    """
    ref: str
    name: str
    pins: dict = field(default_factory=dict)


class Figure:
    def __init__(self, path, nets=None, names=None, origin=(0, 0)):
        """nets: {label in the figure: net}, for the ports.
        names: {net: (symbol, pin)}, for nets without a port."""
        self.reg = SymbolRegistry.load()
        self.sch = read_tikz(open(path).read(), self.reg)
        self.sch.infer_nets(self.reg)
        self.origin = origin
        self.nets = {g: n for g, (n, _) in SUPPLY.items()}
        self.nets.update(nets or {})
        self.names = names or {}
        conns = {i.name: i.conns for i in self.sch.instances}
        for net, (inst, pin) in self.names.items():
            self.nets[conns[inst][pin]] = net

    def xy(self, p):
        snap = lambda v: int(round(v * SCALE / 10)) * 10
        return self.origin[0] + snap(p[0]), self.origin[1] - snap(p[1])

    def net(self, name):
        if name not in self.nets:
            raise KeyError(f"net {name} of the figure has no name here")
        return self.nets[name]

    def draw(self, sheet, devices):
        drawn, points = set(), self.sch.pin_points(self.reg)
        for i in self.sch.instances:
            if i.symbol in ("vground", "vsupply"):
                net, side = SUPPLY[i.conns["term"]]
                x, y = self.xy(i.pos)
                sheet.lab(x, y, side, net)
                continue
            if i.name not in devices:
                raise KeyError(f"{i.name} is in the figure and not in the table")
            drawn.add(i.name)
            self.device(sheet, i, devices[i.name], points)
        if set(devices) - drawn:
            raise KeyError(f"not in the figure: {sorted(set(devices) - drawn)}")
        for w in self.sch.wires:
            self.net(w.net)
            sheet.path(*(self.xy(p) for p in w.points))
        for p in self.sch.ports:
            x, y = self.xy(p.pos)
            inst = [q for (n, pin), q in points.items()
                    if pin == "gate" and q == p.pos]
            right = p.direction == "out" or self.leads_left(p.pos)
            sheet.lab(x, y, RIGHT if right else LEFT, self.net(p.net))
        for net, (inst, pin) in self.names.items():
            x, y = self.xy(points[inst, pin])
            sheet.lab(x, y, RIGHT, net)

    def leads_left(self, pos):
        """Does the port at pos have its wire or its transistor to the left?"""
        for w in self.sch.wires:
            for a, b in ((w.points[0], w.points[1]),
                         (w.points[-1], w.points[-2])):
                if a == pos:
                    return b[0] < a[0]
        for i in self.sch.instances:
            if "gate" in i.conns and abs(i.pos[1] + 0.8 - pos[1]) < 0.05 \
                    and 0 < abs(i.pos[0] - pos[0]) < 1:
                return i.pos[0] < pos[0]
        return False

    def device(self, sheet, i, dev, points):
        sym = sheet.symbol(dev.ref)
        pins = {n: self.xy(points[i.name, n]) for n in i.conns}
        flip = i.symbol in ("lvmnmos", "lvmpmos", "vmnmos", "vmpmos")
        s = -1 if flip else 1
        top, low = (min(p[1] for n, p in pins.items() if n != "gate"),
                    max(p[1] for n, p in pins.items() if n != "gate"))
        #- the channel of the symbol stands on the line of the figure
        on = sym.pins["D"][0] if "gate" in pins else sym.pins["A"][0]
        ys = [sym.pins[PINS[n]][1] for n in pins if n != "gate"]
        line = next(p[0] for n, p in pins.items() if n != "gate")
        x, y = line - s*on, (top + low)//2 - (min(ys) + max(ys))//2
        sheet.L.append(f"C {{{dev.ref}}} {x} {y} 0 {int(flip)} "
                       f"{{name={dev.name}}}")
        if not hasattr(sheet, "_placed"):
            sheet._placed = {}
        sheet._placed[dev.name] = (sym, x, y)
        at = lambda p: (x + s*sym.pins[p][0], y + sym.pins[p][1])
        for n, end in pins.items():
            p = PINS[n]
            if p in dev.pins:
                sheet.lab(*at(p), LEFT if flip else RIGHT, dev.pins[p])
            elif at(p) != end:
                self.net(i.conns[n])
                sheet.path(at(p), end)
        for p, net in dev.pins.items():
            if p not in [PINS[n] for n in pins]:
                sheet.lab(*at(p), LEFT if flip else RIGHT, net)

    def box(self, sheet, a, b, text):
        """A block of the figure, drawn with lines: its parts are elsewhere."""
        (x1, y1), (x2, y2) = self.xy(a), self.xy(b)
        sheet.L.append(f"P 4 5 {x1} {y1} {x2} {y1} {x2} {y2} {x1} {y2} {x1} {y1} "
                       "{}")
        sheet.L.append(f"L 4 {x1} {y1} {x2} {y2} {{dash=4}}")
        sheet.L.append(f"L 4 {x1} {y2} {x2} {y1} {{dash=4}}")
        sheet.text(text, x1, min(y1, y2) - 30, 0.35)
