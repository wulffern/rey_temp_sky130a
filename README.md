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

**The layout is drawn, and simulated with its parasitics in the typical corner only**, see
[PLAN.md](PLAN.md). The numbers on this page are from the schematic, before the
switches got a low threshold.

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

## The amplifier

The amplifier in the bandgap is a current mirror OTA. `CHOP` swaps its inputs, and
at the same time which of the two output branches drives the mirror at the top, so
the polarity stays. To the right is the bias of the cascodes, which follows the tail
current.

![](media/reytemp_ota.svg)

The figure leaves out bulks, power down and what is there for the layout.

## The bitstream

The phase of the oscillator is the integral of the frequency. The sampler takes
the phase at each clock, and puts out the difference from the last sample. That
is a first order sigma-delta modulator, and it needs no feedback since the phase
wraps by itself.

The MCU must weigh the bits with a triangle. A plain count only sees the first
and the last sample. The clock must be more than twice the oscillator frequency,
16 MHz is enough. [py/rey_temp.py](py/rey_temp.py) has the filter, the mean
values, the conversion to temperature and the calibration.

## The state machine

The MCU can leave the work to the chip. Set `AUTO`, choose `SEL_REF`, and raise
`START`. The chip powers up the sensor, measures in the four states of `CHOP` and
`SWAP`, weighs the bits with the triangle, and powers down. `DONE` goes high after
0.14 ms with a 16 MHz clock. With `LONG` it runs all of it 16 times, in 2.3 ms.

Keep `START` high, and read the result one byte at a time. `CHOP` and `SWAP` choose
the byte:

| `CHOP` | `SWAP` | `uio[7:0]` |
|:-:|:-:|:--|
| 0 | 0 | bits 7 to 0 |
| 0 | 1 | bits 15 to 8 |
| 1 | 0 | bits 21 to 16 |

Lower `START`, and the next measurement can begin. Keep `SEL_REF` and `LONG` still
while `BUSY` is high. The frequency is

$$ f = \frac{result}{65792 N}\frac{f_{clk}}{2} $$

where N is 4, or 64 with `LONG`. The clock should be at least 12 MHz, and at most
32 MHz, so that the 64 clocks before each window are 2 us or more.

With `AUTO` low, the pins control the sensor directly. The code is
[rtl/REYTEMP_CTRL.sv](rtl/REYTEMP_CTRL.sv).

## Low power or high accuracy

The noise is flicker noise up to about 60 kHz, so a longer measurement in one
state hardly helps. Many short ones do, with all the states in turn. See
[noise.md](sim/REYTEMP_BIAS/noise.md).

| Measurement | Time [ms] | Energy [nJ] | Noise [mK rms] |
|:--|--:|--:|--:|
| One state, $f_b$ kept from before | 0.032 | 5 | 211 |
| CHOP and SWAP, $f_b$ kept from before | 0.128 | 20 | 51 |
| All eight states | 0.256 | 49 | 49 |
| All eight states, 16 times | 4.1 | 785 | 21 |

![](sim/REYTEMP_BIAS/noise.svg)

Times and energies are without the 2 us wait in each state.

One state alone has the offset of the amplifier in it. The MCU can measure all
eight states now and then, and use the difference to correct the short ones.

# What

| What | Where |
|:--|:--|
| Schematics | `design/REY_TEMP_SKY130A/`, drawn by `py/gen_sch.py` |
| Figures the schematics are made from | `tikz/` |
| Verilog model | `design/REY_TEMP_SKY130A/REY_TEMP.v` |
| What the MCU does | `py/rey_temp.py` |
| State machine, and its LibreLane setup | `rtl/` |
| Test bench of the state machine | `sim/tb_ctrl/` |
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
| AUTO | Input | ui[5] | The state machine controls the sensor |
| START | Input | ui[6] | Start a measurement. Low again after the result is read |
| LONG | Input | ui[7] | 16 rounds |
| RST_N | Input | rst_n | Reset of the state machine, active low |
| OSC_TEMP_1V8 | Output | uo[0] | Oscillator |
| BS_1V8 | Output | uo[1] | Bitstream |
| BUSY | Output | uo[2] | A measurement is going on |
| DONE | Output | uo[3] | The result is ready |
| MON | Output | uo[5:4] | CHOP and SWAP, as the sensor gets them |
| DATA | Output | uio[7:0] | One byte of the result |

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
