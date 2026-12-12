# ELP102 – current design

[← Back to project overview](../README.md)

Core ELP 102/20/38, **3C95** ferrite, **no air gap**, single-layer PCB spiral winding.

## 1. Core geometry

Source: [TDK ELP 102/20/38 datasheet](https://www.tdk-electronics.tdk.com/inf/80/db/fer/elp_102_20_38.pdf)

| Parameter | Value |
|---|---|
| Core set | Two ELP 102/20/38 halves (E + E) |
| Overall length | 102.0 mm |
| Depth | 37.5 mm |
| Centre leg width | 14.0 mm |
| Distance between outer legs (inside) | 86.0 mm |
| Window width, each side | 36.0 mm |
| Effective area, Ae | 538 mm² |
| Effective path length, le | 147.6 mm |
| Effective volume, Ve | 79,410 mm³ |

## 2. Winding geometry

| Parameter | Value |
|---|---|
| PCB | Single layer, 1.6 mm FR4 |
| Copper | 1 oz (35 µm) |
| Turns, N | **6** |
| Trace width | **5.42 mm** (fills the whole window) |
| Gap between turns | 0.5 mm |
| Clearance to core legs | 0.5 mm on each side |
| Window width used | 35.0 mm of 36.0 mm |
| Winding length (approx.) | 1.30 m |
| DC resistance (approx.) | 0.118 Ω at 20 °C, 0.141 Ω at 70 °C |

Trace width was chosen for 15 A rms with ≤ 50 °C rise (IPC-2221, outer layer).
Temperature rise is still to be checked in Icepak (natural cooling).

Width check: 6 × 5.42 mm + 5 × 0.5 mm = 35.0 mm.

## 3. Material: 3C95

| Parameter | Value |
|---|---|
| Saturation flux density, Bsat | ≈ 530 mT at 25 °C, ≈ 410 mT at 100 °C |
| Design limit used here | Bpk ≤ 300 mT |
| Inductance factor, AL (no gap) | ≈ 8.5 µH/turn² (±25 %), assumed |
| Inductance, L = AL · N² | **≈ 306 µH** |

The AL value is assumed. It is taken from TDK's ungapped N97 value for this
core, because 3C95 has similar permeability. Measure L once the inductor is built.

## 4. Operating spec (lab test bed)

Test bed: two half-bridges on one DC bus, inductor between their outputs.
See [how the voltage decides the current](../THEORY/02_test_bed_voltage_sets_current.md).

| Parameter | Value |
|---|---|
| Switching frequency, f | 20 kHz |
| Duty cycle | 50 % |
| Phase shift, φ | 45° |
| Flux per volt of Vdc | ≈ 0.97 mT/V |
| Current per volt of Vdc | ≈ 10 mA/V (peak) |
| Flux per amp of peak current | ≈ 95 mT/A |

| Vdc | Bpk | Ipk | Irms |
|---|---|---|---|
| 40 V | 39 mT | 0.41 A | 0.37 A |
| 100 V | 97 mT | 1.02 A | 0.93 A |
| 200 V | 194 mT | 2.04 A | 1.86 A |
| 300 V | 290 mT | 3.06 A | 2.80 A |

**Limit:** at 45° and 20 kHz, keep Vdc ≤ about 300 V to stay below 300 mT.
Without an air gap, the current can never reach 15 A without saturating the core.

**Note:** there is no capacitor in the inductor loop. Any small difference
between the two half-bridges (duty or timing) adds a DC current, and an
ungapped core saturates easily from DC.
