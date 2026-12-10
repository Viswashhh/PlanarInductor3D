import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon as MPoly
from geom import *


def draw_poly(ax, g, **kw):
    geoms = getattr(g, "geoms", [g])
    for p in geoms:
        ax.add_patch(MPoly(list(p.exterior.coords), closed=True, **kw))
        for h in p.interiors:
            ax.add_patch(MPoly(list(h.coords), closed=True, facecolor="white", edgecolor=kw.get("edgecolor", "none"), lw=kw.get("lw", 0.5)))


fig, ax = plt.subplots(figsize=(8, 11))
draw_poly(ax, board(), facecolor="#E9EDD8", edgecolor="#3B6D11", lw=1.0)
draw_poly(ax, copper(), facecolor="#D85A30", edgecolor="#993C1D", lw=0.4, alpha=0.9)
for x, y, d in drills():
    ax.add_patch(Circle((x, y), d / 2, facecolor="white", edgecolor="black", lw=0.6))
# jumper on back side
ax.plot([XE, XE], [b[0], Y_JUMP_TAB], ls=(0, (4, 2)), color="#185FA5", lw=2.2)
ax.text(XE - 1.2, 40, "jumper wire\n(back side)", color="#185FA5", fontsize=8, ha="right", va="center")
# core (top view, semi-transparent) + legs + gaps
ax.add_patch(Rectangle((-CORE_X, -CORE_Y), 64, 50.8, facecolor="#5DCAA5", alpha=0.22, edgecolor="#0F6E56", lw=1.2))
for x0, w in [(-CORE_X, 5.2), (-CL, 2 * CL), (OL_IN, 5.2)]:
    ax.add_patch(Rectangle((x0, -CORE_Y), w, 50.8, fill=False, edgecolor="#0F6E56", lw=0.8, ls="--"))
for g0, g1 in GAPS:
    ax.add_patch(Rectangle((g0, -CORE_Y), g1 - g0, 50.8, facecolor="#EF9F27", edgecolor="#BA7517", lw=0.3))
# labels
ax.annotate("", xy=(0, 72.5), xytext=(0, 66.5), arrowprops=dict(arrowstyle="->", lw=1.2))
ax.text(1, 70.5, "FRONT (terminals)", fontsize=9, va="center")
ax.text(XS, Y_PAD + 6.5, "OUT", ha="center", fontsize=9)
ax.text(XIN, Y_PAD + 6.5, "IN", ha="center", fontsize=9)
ax.text(0, -30.5, "centre leg + 1 mm collar (slot)", ha="center", fontsize=7.5)
ax.text(-29.5, 0, "outer leg", rotation=90, ha="center", va="center", fontsize=7.5, color="#0F6E56")
ax.text(29.5, 0, "outer leg", rotation=90, ha="center", va="center", fontsize=7.5, color="#0F6E56")
ax.text(-16, -24, "yoke gaps (amber)", ha="center", fontsize=7.5, color="#854F0B")
ax.text(0, -52.5, "Core 64 × 50.8 · board 53.4 × 94.8 + tab · 4 turns, track 4.6 mm, gap 0.5 mm, 1 oz Cu\n"
        "Top view, copper side up (faces the yoke). Amber = 10 × 0.32 mm gaps",
        ha="center", va="top", fontsize=8)
ax.set_xlim(-36, 36); ax.set_ylim(-58, 74); ax.set_aspect("equal")
ax.set_xlabel("x (mm)"); ax.set_ylabel("y (mm) — along core depth / gap direction")
ax.grid(True, lw=0.3, alpha=0.4)
plt.tight_layout()
plt.savefig(sys.argv[1], dpi=170)
