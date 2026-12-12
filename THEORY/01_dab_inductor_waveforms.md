# 1. What the inductor sees in a DAB converter

[← Back to theory](README.md)

## The idea in one sentence

A DAB has two bridges, one on each side of a transformer. Each bridge makes a
square wave. The inductor (the transformer's leakage inductance, or an extra
series inductor) sits **between** them, so it only feels the **difference**
between the two square waves.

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

![DAB waveforms at 45 degrees](dab_waveforms_45deg.svg)

- **0° to 45°:** the bridges have opposite signs, so vL = +2V. The current rises in a straight line.
- **45° to 180°:** the bridges have the same sign, so vL = 0. The current stays flat.
- **180° to 360°:** the same thing repeats with the signs flipped.

The current shape is a **trapezoid**. Power flows from the bridge that leads
to the bridge that lags. A bigger phase shift gives more power, more current
and more flux.

If the two voltages are not equal (v1 ≠ n·v2), the flat parts become gentle
slopes. The basic idea stays the same.

## Flux follows current

Inside an inductor, the magnetic flux density B follows the current:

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
