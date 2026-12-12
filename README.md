# Planar Inductor for a DAB Test Bed

We design planar (PCB-wound) inductors and test them in the lab the way a
**dual active bridge (DAB)** converter would use them: two square-wave bridges,
a stepped voltage across the inductor, full AC flux swing and no DC bias.

## How this repo is organised

| Folder | What is inside |
|---|---|
| [`THEORY/`](THEORY/) | The basics, valid for every core size. Start here. |
| [`ELP102/`](ELP102/) | Current design: ELP 102/20/38 core, 3C95 ferrite, no air gap |
| [`E64/`](E64/) | First prototype: E64 core with distributed air gap (HQDAG1) |
| [`EQUIPMENT.md`](EQUIPMENT.md) | Lab equipment available for testing |

## Suggested reading order

1. [THEORY/01_dab_inductor_waveforms.md](THEORY/01_dab_inductor_waveforms.md): what voltage and current the inductor sees
2. [THEORY/02_test_bed_voltage_sets_current.md](THEORY/02_test_bed_voltage_sets_current.md): how our lab test bed decides the current
3. [ELP102/README.md](ELP102/README.md): the current design and its numbers
