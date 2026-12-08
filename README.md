# Planar inductor assembly – 3D view

**Live 3D viewer: https://viswashhh.github.io/PlanarInductor3D/**

(Clicking `index.html` on GitHub only shows its source code – use the link above to see the 3D view.)

Interactive 3D exploded view of a planar inductor test setup for 50 kHz DAB-type (square-wave) excitation.
In the viewer: drag to rotate, scroll to zoom, slider to explode.

## Core
- E64/10/50 + PLT64/50/5, PC95 ferrite
- Ae ≈ 518 mm² (10.2 × 50.8 mm centre leg)
- Window per side: 21.7 × 5.1 mm
- Distributed gap in the E yoke: 10 × 0.32 mm (5 per flux path → 1.6 mm equivalent)

## Winding (finalized)
| Parameter | Value |
|---|---|
| Turns | 4, single-layer spiral |
| Copper | 4 oz (140 µm), below 50 kHz skin depth (~0.3 mm) |
| Track width | 4.8 mm |
| Turn-to-turn spacing | 0.5 mm |
| Inductance (est.) | ≈ 7 µH (AL ≈ 0.45 µH/N², verify in FEA) |
| Current, natural cooling | ≈ 10 A rms (≈ 11 A peak) |
| Peak flux at that current | ≈ 35 mT (core loss < 0.2 W) |

Width check: 21.7 − 1.0 (collar / clearance) − 3 × 0.5 = 19.2 mm → 4 × 4.8 mm.

## Printed parts (ASA, 0.1 mm layers)
| Part | Outline | Thickness | Notes |
|---|---|---|---|
| Top frame | 53.4 × 94.8 mm, hole 10.4 × 51.0 mm | 0.5 mm | Sets keep-away from yoke gaps |
| Bottom frame | Same outline and hole | 2.96 mm base (print ~2.85) | 1.0 mm wide × 1.64 mm collar around hole |

PCB: 1.5 mm FR4, slot ≈ 12.6 × 53.2 mm to slide over the collar.

## Assembly (upside down)
1. E core legs-up
2. Top frame (against yoke)
3. PCB, copper facing yoke
4. Bottom frame, collar into PCB slot
5. PLT64 plate, clamp, flip

Kapton tape on the outer legs; copper side faces the yoke so the top frame alone sets the gap distance.
