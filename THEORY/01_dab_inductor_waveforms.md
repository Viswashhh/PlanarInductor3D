# 1. What the inductor sees in a DAB converter

[← Back to theory](README.md)

## The idea in one sentence

A DAB has two bridges, one on each side of a transformer. Each bridge makes a
square wave, so the transformer windings see square waves. The inductor (the
transformer's leakage inductance, or an extra series inductor) sits **between**
the bridges, so it only feels the **difference** between the two square waves.
That difference is a **stepped** wave, not a square wave.

```
Bridge 1 (v1) ──[ L ]── transformer ── Bridge 2 (v2)

Voltage across the inductor:   vL = v1 − n·v2
```

`n` is the transformer turns ratio. With a 1:1 transformer, n = 1.

## Why the transformer does not change the inductor's view

An ideal transformer just copies bridge 2's voltage over to the primary side.
To the inductor, that copy looks exactly like a voltage source. So in the lab
we can skip the transformer and connect bridge 2 directly. The inductor
cannot tell the difference.

The only thing the real transformer adds is a small magnetizing current. It
is small when the magnetizing inductance is much larger than L, which is the
usual case.

## The waveforms (45° phase shift, equal voltages on both sides)

V is the height of each bridge's square wave. A full-bridge DAB with DC bus
voltage Vbus makes a square wave of ±Vbus, so V = Vbus.

![DAB waveforms at 45 degrees](dab_waveforms_45deg.svg)

- **0° to 45°:** the bridges have opposite signs, so vL = +2V. The current rises in a straight line.
- **45° to 180°:** the bridges have the same sign, so vL = 0. The current stays flat.
- **180° to 360°:** the same thing repeats with the signs flipped.

The current shape is a **trapezoid**. Power flows from the bridge that leads
to the bridge that lags. Up to 90°, a bigger phase shift gives more power.
Past 90° the power falls again, while the current and flux keep rising.

If the two voltages are not equal (V1 ≠ n·V2), the steps become ±(V1 + n·V2)
and ±(V1 − n·V2), so the flat parts of the current become gentle slopes. The
basic idea stays the same.

## Flux follows current

Inside an inductor (as long as the core is not saturated), the magnetic flux
density B follows the current:

```
B = L · i / (N · Ae)
```

| Symbol | Meaning |
|---|---|
| L | inductance (H) |
| i | current (A) |
| N | number of turns |
| Ae | core cross-section area (m²) |

So B also has the trapezoid shape, swinging from −Bpk to +Bpk every period.
That is what "full AC flux swing" means.
