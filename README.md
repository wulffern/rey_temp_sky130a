[![GDS](../../actions/workflows/gds.yaml/badge.svg)](../../actions/workflows/gds.yaml)
[![DRC](../../actions/workflows/drc.yaml/badge.svg)](../../actions/workflows/drc.yaml)
[![LVS](../../actions/workflows/lvs.yaml/badge.svg)](../../actions/workflows/lvs.yaml)
[![DOCS](../../actions/workflows/docs.yaml/badge.svg)](../../actions/workflows/docs.yaml)

# Who

Carsten Wulff

# Why

A temperature sensor where the microcontroller chooses between low power and
high accuracy. It is based on
[lelo_temp](https://github.com/wulffern/lelo_temp_sky130a).

**The layout is not finished.** The oscillator, the amplifier and the bipolars are done, see
[PLAN.md](PLAN.md). The numbers on this page are from before the switches got a
low threshold, and are being simulated again.

# How

A bandgap makes a current and a voltage, and an oscillator turns them into a
frequency. Four pins let the MCU choose what is measured, and how.

| Pin | Low | High | What it is for |
|:--|:--|:--|:--|
| `SEL_REF_1V8` | $f_a$, rises with temperature | $f_b$, from R and C only | $f_a/f_b$ has no C and no absolute R |
| `CHOP_1V8` | | swaps the halves of the amplifier | the mean has no amplifier offset |
| `SWAP_1V8` | | swaps two mirror transistors | the mean has no mismatch between them |
| `SD_1V8` | oscillator on `OSC_TEMP_1V8` | bitstream on `BS_1V8` | resolution |

All pins are static during a measurement. Change one, wait 2 us, and measure
again.

## The bitstream

The phase of the oscillator is the integral of the frequency. The sampler takes
the phase at each clock, and puts out the difference from the last sample. That
is a first order sigma-delta modulator, and it needs no feedback since the phase
wraps by itself.

The MCU must weigh the bits with a triangle. A plain count only sees the first
and the last sample. The clock must be more than twice the oscillator frequency,
16 MHz is enough. [py/rey_temp.py](py/rey_temp.py) has the filter, the mean
values, the conversion to temperature and the calibration.

## Low power or high accuracy

The noise is flicker noise up to about 60 kHz, so a longer measurement in one
state hardly helps. Many short ones do, with all the states in turn. See
[noise.md](sim/REYTEMP_BIAS/noise.md).

| Measurement | Time [ms] | Energy [nJ] | Noise [mK rms] |
|:--|--:|--:|--:|
| One state, $f_b$ kept from before | 0.032 | 5 | 194 |
| CHOP and SWAP, $f_b$ kept from before | 0.128 | 20 | 48 |
| All eight states | 0.256 | 50 | 46 |
| All eight states, 16 times | 4.1 | 796 | 21 |

![](sim/REYTEMP_BIAS/noise.svg)

Times and energies are without the 2 us wait in each state.

One state alone has the offset of the amplifier in it. The MCU can measure all
eight states now and then, and use the difference to correct the short ones.

# What

| What | Where |
|:--|:--|
| Schematics | `design/REY_TEMP_SKY130A/`, drawn by `py/gen_sch.py` |
| Verilog model | `design/REY_TEMP_SKY130A/REY_TEMP.v` |
| What the MCU does | `py/rey_temp.py` |
| Accuracy and bitstream | `sim/REY_TEMP/` |
| Loop stability and noise | `sim/REYTEMP_BIAS/` |
| Verilog testbench, error against time | `sim/tb_rey_temp/` |

# Signal interface

| Signal | Direction | Tiny Tapeout | Description |
|:--|:-:|:-:|:--|
| VDD_1V8 | Input | VDPWR | Supply |
| VSS | Input | VGND | Ground |
| PWRUP_1V8 | Input | ui[0] | Power up |
| SEL_REF_1V8 | Input | ui[1] | Low: $f_a$. High: $f_b$ |
| CHOP_1V8 | Input | ui[2] | Swap the halves of the amplifier |
| SWAP_1V8 | Input | ui[3] | Swap the mirror transistors |
| SD_1V8 | Input | ui[4] | Low: oscillator out. High: bitstream out |
| CK_1V8 | Input | clk | Sampling clock |
| OSC_TEMP_1V8 | Output | uo[0] | Oscillator |
| BS_1V8 | Output | uo[1] | Bitstream |

# Key parameters

Simulated on the schematic. Min and max are over process corners and 1.7 to
1.9 V, and the errors over -40 to 125 C, with CHOP and SWAP averaged.

| Parameter | Min | Typ | Max | Unit |
|:--|:-:|:-:|:-:|:-:|
| Technology | | Skywater 130 nm | | |
| VDD | 1.7 | 1.8 | 1.9 | V |
| Temperature | -40 | 25 | 125 | C |
| Error, not calibrated | -2.1 | +-0.2 | +1.4 | C |
| Error, calibrated at 25 C | -1.8 | +-0.2 | +1.0 | C |
| Error, calibrated at 25 C, mismatch, 3 sigma of 16 samples | -2.0 | | +3.3 | C |
| Oscillator, SEL_REF low, over temperature | 1.4 | 1.8 to 4.0 | 5.2 | MHz |
| Supply current, SEL_REF low, 25 C | 67 | 86 | 109 | uA |
| Supply current, SEL_REF high, 25 C | 97 | 127 | 158 | uA |
| Power-down current, 25 C | 4 | 5 | 189 | nA |
