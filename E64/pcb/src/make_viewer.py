"""Build index.html (three.js viewer) from the same geometry used for the Gerbers."""
import json, sys
from shapely.geometry import box, Point
from shapely.ops import unary_union
from geom import copper, board, drills, rounded, XE, b, Y_JUMP_TAB

TOL = 0.02   # mm, polygon simplification for the viewer only


def polys(g):
    out = []
    for p in getattr(g, "geoms", [g]):
        p = p.simplify(TOL)
        out.append([[[round(x, 3), round(y, 3)] for x, y in p.exterior.coords]] +
                   [[[round(x, 3), round(y, 3)] for x, y in h.coords] for h in p.interiors])
    return out


holes = unary_union([Point(x, y).buffer(d / 2, quad_segs=16) for x, y, d in drills()])
frame_outline = box(-26.7, -47.4, 26.7, 47.4)
frame_hole = box(-5.2, -25.5, 5.2, 25.5)
notch = box(XE - 3.5, 25.0, XE + 3.5, b[0] + 4.4)                 # top frame: room for the inner jumper solder joint
groove = box(XE - 1.0, 27.5, XE + 1.0, 48.0)                      # bottom frame: groove for the jumper wire
collar = rounded(box(-6.2, -26.5, 6.2, 26.5), 1.1).difference(frame_hole)

data = {
    "board": polys(board().difference(holes)),
    "copper": polys(copper().difference(holes)),
    "top": polys(frame_outline.difference(frame_hole).difference(notch)),
    "bot_lo": polys(frame_outline.difference(frame_hole)),
    "bot_hi": polys(frame_outline.difference(frame_hole).difference(groove)),
    "collar": polys(collar),
    "jumper": [XE, b[0], Y_JUMP_TAB],
}

tpl = open(sys.argv[1]).read()
open(sys.argv[2], "w").write(tpl.replace("/*DATA*/", json.dumps(data, separators=(",", ":"))))
print("ok", sum(len(r) for k in ("board", "copper", "top", "bot_lo", "bot_hi", "collar") for p in data[k] for r in p), "points")
