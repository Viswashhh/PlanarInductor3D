# Available equipment – potentially useful for the HQDAG1 inductor test

Source: Electromechanics lab inventory (inventory numbers in brackets). Power Electronics lab equipment to be added later.
Sorted by preference within each function. Ratings marked "check" are not yet verified against the actual units.

## 1. Power stage (DAB-mimicking bench)
| Pref. | Equipment | Inv. | Use |
|---|---|---|---|
| 1 | Imperix PEB8038 half-bridge modules (×6) | #94 | Two legs needed (leg A, leg B); spares available |
| 1 | Imperix B-Box RCP controller | #95 | 50 kHz, 50 % duty, phase shift φ, dead time |
| 1 | Imperix rack | #96 | Mounting, aux supply for modules |
| 1 | Imperix DC power supply | #80 | Check: likely module aux supply (5/12 V) |
| 2 | Imperix power transfer inductors (×8) | – | Commissioning the bench before the prototype; reference inductor |
| 3 | Imperix VHDG board adapter with cable (×2) | – | Interfacing if needed |

## 2. DC bus supply (provides losses only, ~20–50 W)
| Pref. | Equipment | Inv. | Use |
|---|---|---|---|
| 1 | Keithley 2260B-800-4 | #10 | Check rating (expected 800 V / 4 A); ample for 200 V and loss-level current; remote control |
| 2 | ITECH IT6012C-800-50 (Power Electronics lab) | – | Alternative, 800 V / 50 A bidirectional |

## 3. Inductor loss / Rac (main measurement)
| Pref. | Equipment | Inv. | Use |
|---|---|---|---|
| 1 | Hioki PW8001-12 power analyser + 3 × U7005 | #90 | P = mean(v_L·i_L), Irms, harmonic power; voltage input directly at winding pads |
| 1 | Hioki PW9100A-3 direct current input box | #89 | Inductor current in series – best phase accuracy (check rating/bandwidth) |
| 2 | Hioki CT6841A current clamps (20 A, DC–2 MHz) | #91–93 | Fallback inductor current sensor (auto phase correction on PW8001); DC-bus current |

## 4. Waveforms, ZVS, deskew (oscilloscope)
| Pref. | Equipment | Inv. | Use |
|---|---|---|---|
| 1 | Tektronix MSO54, 500 MHz | #2 | Main scope: v_L, i_L, leg voltages, ZVS check |
| 1 | Pico differential probe 1:10/1:100, 100 MHz | #43 | High-voltage v_L and leg voltages (check voltage rating ≥ 250 V) |
| 1 | Tektronix TCPA300 + current probe (×3) | #20, #21, #30 | i_L and leg currents (check probe head model / rating) |
| 2 | PEM CWT Rogowski | #74 | AC current, e.g. switch currents; not for loss |
| 3 | Tektronix MSO24 200 MHz / TBS2000 100 MHz | #18 / #31 | Backup scopes |
| – | Tektronix TDP500 differential probes | #2.1, #2.2 | Low-voltage only (about ±42 V, check) – gate/sense signals, not v_L at 200 V |

## 5. Rdc and L (offline)
| Pref. | Equipment | Inv. | Use |
|---|---|---|---|
| 1 | Keysight 34461A DMM (×2) | #15.1, #15.2 | 4-wire Rdc: one as mV voltmeter at the pads, one as ammeter (10 A range) |
| 1 | RS PRO bench supply 0–30 V / 0–5 A | – | Current source for Rdc (CC mode) |
| 1 | GWInstek LCR-8230 + LCR-06B Kelvin leads | #6, #6.1 | L at 50 kHz; low-frequency R; Rac-vs-frequency trend only |
| 2 | Mastech HY1803D / Kenwood PR36-3 | #41 / #57 | Alternative current sources |
| 2 | Fluke 45 / Fluke 8842A | #65–67 | Alternative voltmeters |

## 6. Temperature / calorimetric cross-check
| Pref. | Equipment | Inv. | Use |
|---|---|---|---|
| 1 | FLIR E5 Pro thermal camera | #119 | Winding / core hot spots, steady-state rise |
| 2 | NI DAQ (USB-6363 / cDAQ) + thermocouples (to be sourced) | #42 / #13 | Logged temperature vs time |

## 7. Optional – sinusoidal large-signal cross-check
| Pref. | Equipment | Inv. | Use |
|---|---|---|---|
| 1 | AE Techron 7228 amplifier (DC–1 MHz, 1 kW) | #4 | Drive L + film capacitor at series resonance (50 kHz): R at fundamental |
| 2 | Tektronix AFG3151C / AFG31000 | #1 / #63 | Signal source for the amplifier |
| 3 | Venable 6305 frequency response analyser | #68 | Impedance sweep vs frequency (trend) |

## Not needed for this test
Mass flow controller, scales, shakers / accelerometers / charge amplifiers, MagnetPhysik Remagraph system (quasi-static material characterisation), Microtest fixtures, AR RF amplifier, Elgar 3-phase source, Danfoss Vacon inverters and filters, Imperix DIN voltage/current sensors (control bandwidth only), sauna-stove resistors (only as optional DC-bus bleed resistor), label printer, docks, misc. tools.
