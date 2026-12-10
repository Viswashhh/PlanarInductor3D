"""Geometry of the 4-turn single-layer spiral for E64/PLT64 with HQDAG1 yoke gaps.
x: across the core (gaps are at fixed x), y: along core depth (gap direction), front = +y. Units: mm.

Path (clockwise, seen from the copper side): OUT pad -> straight down the outer right leg -> around ->
each front run drops to the next inner turn in ONE smooth arc at the front-right corner -> inner end at the front.
All corner arcs of one kind share a centre, so the 0.5 mm gap between turns stays uniform round the bends.
"""
import math
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union

W, G = 4.6, 0.5            # track width, turn-to-turn gap
P = W + G                  # pitch
N = 4

# Core (top view)
CORE_X, CORE_Y = 32.0, 25.4          # half sizes, 64 x 50.8
CL = 5.1                              # centre leg half width
OL_IN = 26.8                          # outer-leg inner face
GAPS = [(a - 32.0, b - 32.0) for a, b in [(6.2, 6.52), (11.05, 11.37), (15.9, 16.22), (20.75, 21.07), (25.6, 25.92),
                                          (38.08, 38.4), (42.93, 43.25), (47.78, 48.1), (52.63, 52.95), (57.48, 57.8)]]

# Board (matches printed frames: 53.4 x 94.8, slot over 1 mm collar)
BX, BY = 26.7, 47.4
SLOT_X, SLOT_Y = 6.3, 26.6
PULLBACK = 0.2
TAB = (-16.0, BY, 16.0, 65.5)        # symmetric terminal tab at the front

a = [SLOT_X + PULLBACK + W / 2 + k * P for k in range(N)]   # centre-line x of the legs: 8.8, 13.9, 19.0, 24.1
b = [SLOT_Y + PULLBACK + W / 2 + k * P for k in range(N)]   # centre-line y of the front/back runs: 29.1 ... 44.4

# Corner arc centres (all concentric per corner)
R0 = 2.8                                  # inner-turn radius at the back and front-left corners
C_BR, C_BL, C_FL = (a[0] - R0, -(b[0] - R0)), (-(a[0] - R0), -(b[0] - R0)), (-(a[0] - R0), b[0] - R0)
C_T = (1.2, SLOT_Y)                       # common centre of the front-right transition arcs (turn k -> k-1)

XS, XIN = 5.5, -5.5                       # OUT / IN pad centres (symmetric about the core centre)
XE = -4.0                                 # inner end / jumper hole x (straight jumper into the IN pad)
R_LEAD = 5.0                              # bend from the outer arc up into the OUT pad
R_SLOT = 1.0                              # slot corner radius (cutter <= 2 mm); collar corners rounded >= 1.1 mm
R_PAD, R_BOARD = 1.0, 1.0
PAD_Y0, PAD_Y1 = 54.0, 64.0               # pad extent
Y_PAD = 60.0                              # M4 terminal holes
Y_JUMP_TAB = 55.5                         # jumper landing hole on the IN pad
DRILL_JUMP, DRILL_M4 = 1.5, 4.3
ARC_N = 120                               # segments per 90-degree arc (chord error < 0.001 mm)


def arc(c, r, t0, t1):
    n = max(2, int(ARC_N * abs(t1 - t0) / (math.pi / 2)))
    return [(c[0] + r * math.cos(t0 + (t1 - t0) * i / n), c[1] + r * math.sin(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]


def lead_geometry():
    """Outer lead: arc concentric with the transition arcs (radius one pitch outside), then a bend up into the OUT pad."""
    R_out = a[3] - C_T[0]
    cx = XS + R_LEAD
    cy = C_T[1] + math.sqrt((R_out + R_LEAD) ** 2 - (cx - C_T[0]) ** 2)    # bend circle externally tangent to the outer arc
    phi = math.atan2(cy - C_T[1], cx - C_T[0])                              # tangent angle on the outer arc
    return R_out, (cx, cy), phi


def centreline():
    R_out, cf, phi = lead_geometry()
    pts = [(XS, Y_PAD), (XS, cf[1])]                               # straight down out of the OUT pad
    pts += arc(cf, R_LEAD, math.pi, math.pi + phi)                 # bend onto the outer arc
    pts += arc(C_T, R_out, phi, 0)                                 # outer arc round the front-right corner
    for k in range(N - 1, -1, -1):
        rb = R0 + k * P
        pts += arc(C_BR, rb, 0, -math.pi / 2)                       # back-right corner (down the right leg first)
        pts += arc(C_BL, rb, -math.pi / 2, -math.pi)               # back run + back-left corner
        pts += arc(C_FL, rb, math.pi, math.pi / 2)                 # left leg + front-left corner
        if k > 0:
            rt = b[k] - C_T[1]                                     # = a[k-1] - C_T[0]: one smooth arc to the next turn
            pts += arc(C_T, rt, math.pi / 2, 0)                    # front run + transition arc into right leg a[k-1]
        else:
            pts.append((XE, b[0]))                                 # inner end
    return pts


def pad_box(xc):
    return box(xc - 4.5, PAD_Y0, xc + 4.5, PAD_Y1)


def rounded(g, r):
    return g.buffer(-r, quad_segs=16).buffer(r, quad_segs=16)


def copper():
    trace = LineString(centreline()).buffer(W / 2, cap_style="flat", join_style="round", quad_segs=64)
    inner_pad = Point(XE, b[0]).buffer(W / 2, quad_segs=32)            # rounded inner end around jumper hole
    out_pad = rounded(pad_box(XS), R_PAD)
    in_pad = rounded(pad_box(XIN), R_PAD)
    cu = unary_union([trace, inner_pad, out_pad, in_pad])
    # exact quarter-circle fillets where the lead meets the bottom of the OUT pad
    xl, xr, r = XS - W / 2, XS + W / 2, R_PAD
    f1 = box(xl - r, PAD_Y0 - r, xl, PAD_Y0).difference(Point(xl - r, PAD_Y0 - r).buffer(r, quad_segs=32))
    f2 = box(xr, PAD_Y0 - r, xr + r, PAD_Y0).difference(Point(xr + r, PAD_Y0 - r).buffer(r, quad_segs=32))
    import shapely
    return shapely.set_precision(unary_union([cu, f1, f2]), 1e-4).simplify(0.0005)   # snap float slivers at joins


def board():
    outline = unary_union([box(-BX, -BY, BX, BY), box(*TAB)])
    outline = rounded(outline, R_BOARD).buffer(R_BOARD, quad_segs=16).buffer(-R_BOARD, quad_segs=16)
    slot = rounded(box(-SLOT_X, -SLOT_Y, SLOT_X, SLOT_Y), R_SLOT)
    return outline.difference(slot)


def drills():
    return [(XE, b[0], DRILL_JUMP), (XE, Y_JUMP_TAB, DRILL_JUMP), (XS, Y_PAD, DRILL_M4), (XIN, Y_PAD, DRILL_M4)]
