# 2. Our test bed: the voltage decides the current

[← Back to theory](README.md)

## The setup

We use **two half-bridge modules** on the same DC supply (voltage Vdc). The
inductor connects between the two half-bridge outputs.

```
        + Vdc ──┬──────────────┬──
                │              │
          Half-bridge A   Half-bridge B
                │              │
                A ───[ L ]──── B
                │              │
          0 V ──┴──────────────┴──
```

- Each half-bridge output jumps between 0 V and Vdc, 50 % of the time each.
- Half-bridge B switches later than A. The delay, measured as an angle of the
  360° switching period, is the **phase shift φ**.
- The inductor sees vL = vA − vB, which can be **+Vdc, 0 or −Vdc**.

This is exactly the DAB waveform from [part 1](01_dab_inductor_waveforms.md),
with V = Vdc / 2. So the test bed at Vdc behaves like a 1:1 full-bridge DAB
with bus voltage Vbus = Vdc / 2.

## We cannot set the current directly

We only choose **three things**: Vdc, φ and the frequency f. The current is
whatever the inductor makes of that voltage:

```
vL = L · di/dt        (a voltage across an inductor makes its current change)
```

This gives three simple formulas. They are ideal (no losses, no dead time, no
DC current) and hold for any φ from 0° to 180°, with φ in radians (45° = π/4):

| What | Formula | Depends on L? |
|---|---|---|
| Peak flux density | Bpk = Vdc · φ / (4π · f · N · Ae) | **No** |
| Peak current | Ipk = Vdc · φ / (4π · f · L) | Yes |
| RMS current | Irms = Ipk · √(1 − 2φ / (3π)) | Yes |

## What this means

- **Flux** is set only by Vdc, φ, f and the core (N, Ae). Lower Vdc, smaller φ or higher f all give lower flux.
- **Current** is the flux "translated" through L. A small L gives a big current, and a big L gives a small current.
- To keep the core away from saturation, keep Vdc · φ / f small enough. Each
  design folder gives its own limit.

## A note on simulation

In FEA tools (for example Ansys Maxwell) it is normal to drive the coil with
a **current**. That is fine. Current and voltage describe the same physics.
Just make sure the current you put in is the one the test bed would really
produce: the trapezoid shape, the right peak value from the formulas above, and
the right frequency.
