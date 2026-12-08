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
| Rdc (4 turns) | ≈ 21–22 mΩ at 20 °C, ≈ 28.6 mΩ at 100 °C (calculated) |
| Rac / Rdc (HQDAG1 gap) | TBD – from FEA |
| Current, natural cooling | TBD – depends on Rac from FEA |
| Peak flux | B ≈ μ0·N·Ipk / 1.6 mm ≈ 3.1 mT per A peak (N = 4) |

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

## Rdc measurement (4-wire / Kelvin method)

The winding is only ~20–30 mΩ, so a normal 2-wire ohmmeter is not accurate enough (lead and contact resistance are of the same size). Use a separate current loop and voltage sense.

### Equipment (in order of preference)
1. **LCR meter with Kelvin clips** – DCR mode if available, otherwise the lowest test frequency (20–100 Hz; reactance ≈ 4 mΩ at 100 Hz). Do open/short compensation first.
2. **Small bench supply (e.g. 30–35 V / 5 A) + Fluke multimeter** – available in the Power Electronics and Electromechanics lab.
3. **ITECH IT6012C-800-50** – works, but its 10 mV voltage readback is too coarse and its current readback offset is ~50 mA. Use it only as the current source, with an external DMM for the voltage. Set voltage ≈ 2 V and OVP ≈ 5 V *before* connecting – it is an 800 V supply.

### Procedure (supply + DMM)
1. Supply output off. Set voltage to ~1–2 V and current limit to ~3–5 A (ITECH: up to 10 A for better accuracy).
2. Connect the supply to the winding terminals with thick leads (current loop).
3. Optional: second DMM in series on the 10 A range for an accurate current reading.
4. Output on – the supply runs in constant-current (CC) mode; the winding is a near-short, which is normal and safe.
5. Measure the voltage directly on the copper pads at both ends of the winding, *inside* the current connections. Expect ≈ 110 mV at 5 A.
6. Rdc = V / I. Reverse the current and average both readings (removes thermoelectric offsets).
7. Keep it short so the winding does not self-heat. Record the copper temperature and correct: R(T) = R(T₀)·[1 + 0.00393·(T − T₀)].
8. Output off before disconnecting.

### Where each quantity is measured
| Quantity | Method |
|---|---|
| Rdc | 4-wire DC (above) or LCR DCR mode |
| L / effective gap | LCR meter at 50 kHz |
| Rac and total loss (real waveform) | DAB test bench: v_L·i_L with deskewed probes, cross-checked by temperature rise |
| Rac vs frequency (trend only) | Impedance analyser sweep (high Q → poor absolute accuracy) |
