from shapely.geometry import Point
"""Write Gerber X2 + Excellon for the HQDAG1 4-turn spiral (single layer, top copper)."""
import os, sys, zipfile
from geom import copper, board, drills, BX, BY

OUT = sys.argv[1]
NAME = "HQDAG1_spiral_4T"
DX, DY = BX, BY                       # shift: board lower-left -> (0, 0)
os.makedirs(OUT, exist_ok=True)


def c(v):
    return f"{round(v * 1e6):d}"


def head(func, polarity="Positive"):
    return [
        "G04 HQDAG1 planar inductor, 4-turn spiral, 1 oz Cu*",
        "%TF.GenerationSoftware,custom-python,make_gerber,1.0*%",
        f"%TF.FileFunction,{func}*%",
        f"%TF.FilePolarity,{polarity}*%",
        "%FSLAX46Y46*%",
        "%MOMM*%",
    ]


def ring(coords, mode):
    pts = [(x + DX, y + DY) for x, y in coords]
    out = []
    if mode == "region":
        out.append("G36*")
    out.append(f"X{c(pts[0][0])}Y{c(pts[0][1])}D02*")
    out.append("G01*")
    for x, y in pts[1:]:
        out.append(f"X{c(x)}Y{c(y)}D01*")
    if mode == "region":
        out.append("G37*")
    return out


def polys(g):
    return list(getattr(g, "geoms", [g]))


def write(fname, lines):
    with open(os.path.join(OUT, fname), "w") as f:
        f.write("\n".join(lines + ["M02*"]) + "\n")


# Top copper: filled regions, holes cleared with LPC
L = head("Copper,L1,Top")
for p in polys(copper()):
    L += ["%LPD*%"] + ring(p.exterior.coords, "region")
    for h in p.interiors:
        L += ["%LPC*%"] + ring(h.coords, "region")
L.append("%LPD*%")
write(f"{NAME}-F_Cu.gtl", L)

# Board outline incl. centre-leg slot
L = head("Profile,NP") + ["%ADD10C,0.100000*%", "D10*"]
for p in polys(board()):
    L += ring(p.exterior.coords, "line")
    for h in p.interiors:
        L += ring(h.coords, "line")
# holes as circular cut-outs in the outline (ProtoMat: only trace + outline files are used)
for x, y, d in drills():
    L += ring(Point(x, y).buffer(d / 2, quad_segs=32).exterior.coords, "line")
write(f"{NAME}-Edge_Cuts.gm1", L)

# Solder mask openings (only needed for a fab order): terminal pads and inner jumper pad
from shapely.geometry import box, Point
from geom import XS, XIN, XE, b, pad_box
openings = [pad_box(XS).buffer(0.05, join_style="mitre"), pad_box(XIN).buffer(0.05, join_style="mitre"),
            Point(XE, b[0]).buffer(2.4)]
L = head("Soldermask,Top", "Negative")
for o in openings:
    L += ring(o.exterior.coords, "region")
write(f"{NAME}-F_Mask.gts", L)

# Drill (non-plated, single-sided board)
tools = {}
for x, y, d in drills():
    tools.setdefault(d, []).append((x + DX, y + DY))
D = ["M48", "; HQDAG1 spiral drill file", "; #@! TF.FileFunction,NonPlated,1,1,NPTH", "FMAT,2", "METRIC"]
for i, d in enumerate(sorted(tools), 1):
    D.append(f"T{i}C{d:.3f}")
D += ["%", "G90", "G05"]
for i, d in enumerate(sorted(tools), 1):
    D.append(f"T{i}")
    D += [f"X{x:.3f}Y{y:.3f}" for x, y in tools[d]]
D.append("M30")
with open(os.path.join(OUT, f"{NAME}-NPTH.drl"), "w") as f:
    f.write("\n".join(D) + "\n")

with zipfile.ZipFile(os.path.join(OUT, f"{NAME}_gerbers.zip"), "w", zipfile.ZIP_DEFLATED) as z:
    for fn in sorted(os.listdir(OUT)):
        if not fn.endswith(".zip"):
            z.write(os.path.join(OUT, fn), fn)
print(sorted(os.listdir(OUT)))
