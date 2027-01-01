# REY_TEMP plan

Status 2026-12-31: schematics drawn and simulated, and the layout is drawn, with the
Tiny Tapeout tile. The tile is clean in DRC (magic and KLayout), LVS and antenna, and
passes the Tiny Tapeout precheck, run on this layout with a stub in Verilog and an
`info.yaml` from `lelo_temp`. Corners and mismatch are not simulated with the
parasitics yet. The rows are 32 um:

| Block | um | What |
|:--|--:|:--|
| `REYTEMP_OSC` | 80 x 32 | Two halves, `REYTEMP_CMP`, mirrored, each with its part of the latch |
| `tt_um_rey_temp_analogicus` | 161 x 111.52 | The tile: `REY_TEMP` and `REYTEMP_CTRL` |
| `REYTEMP_CTRL` | 88 x 36 | The state machine, from SystemVerilog with LibreLane |
| `REY_TEMP` | 160.99 x 111.3 | The sensor, with its pins where the tile has them |
| `REYTEMP_INV` | 17 x 10 | The inverters of the control pins. A block of the layout only |
| `REYTEMP_BIAS` | 145 x 69 | All of the below, in two rows. The oscillator has its place beside the amplifier |
| `REYTEMP_SD` | 25 x 29 | The sampler, three columns of rey_tr |
| `REYTEMP_OTA` | 80 x 32 | The chopped amplifier, with 8 of the capacitors. The input pair is a `DiffPair` in the middle |
| `REYTEMP_BIP` | 24 x 24 | Q1 in the middle of the eight of Q2, `REYTEMP_PNP` on the 8 um grid |
| `REYTEMP_MIR` | 40 x 32 | The pmos of `REYTEMP_BIAS`: mirror, cascodes, start-up. A block of the layout only |
| `REYTEMP_RES` | 64 x 32 | The resistors of `REYTEMP_BIAS`, with 32 capacitors above. A block of the layout only |
| `REYTEMP_SWP` | 8 x 32 | The nmos of `REYTEMP_BIAS`: SWAP, SEL_REF, start-up. A block of the layout only |

## The top

    REYTEMP_CTRL              | sampler | inverters |          | VDD | VSS
    amplifier, in the bias  | oscillator                       |     |
    the rest of the bias                                       |     |

- **The state machine has the space above the amplifier**, 88 x 36 um, and is 90 %
  full. The sampler had to move to the right for it, and is 12 um above the timing
  capacitors. Before that it was 15 um away.
- **The wires from the input pins go over the sampler on met4** to the right side of
  the state machine. Each pin further to the left turns at a higher level, so they do
  not cross.
- **The amplifier and the oscillator fill the width of the tile.** The guard ring at
  the right edge is 0.22 um narrower for that, in `REYTEMP_EDGE_*`, made by
  `py/gen_edge.py` from the cells of `rey_atr`. Run it again if those change.
- **The p-well of the outer transistors goes past the edge in magic.** It is not in
  the GDS. It must be out of the LEF for the pin check of the precheck, and the
  `deliver` target takes it out.

## Decisions

- **Open-loop sigma-delta.** The phase of the oscillator is the integrator, so
  the modulator is four flip-flops and an XOR.
- **The second current comes from the bandgap loop itself**, with R2 in series
  with R1 and two switches at VSS. A separate voltage to current converter would
  need one more amplifier and mirror, with their own mismatch and noise.
- **R2 = 18 units.** 18, 24 and 36 units gave the same accuracy over process.
  18 is the smallest.
- **CHOP and SWAP are static pins.** The MCU changes them between measurements,
  so nothing has to settle inside one, and there is no ripple.
- **SWAP is needed.** With CHOP alone, the mismatch and the flicker noise of the
  two mirror transistors are what is left.
- **Every switch in the signal path is one low threshold nmos.** They shall
  conduct at 0.87 V with a 1.7 V supply at -40 C. An ordinary nmos hardly does,
  and a pmos beside it never does.

`py/gen_sch.py` draws all schematics. Change a size there, not in xschem.

## Rules for the layout

- **Every block is one row, 32 um high:** seven transistors and two taps. Three
  rows are 96 um, and the tile is 111.52 um.
- **Neighbours stand on the same guard ring.** A block starts on VSS, and the
  next one continues from the ring the last one ended on, so two blocks need
  nothing between them.
- **Between nmos and pmos stand capacitors, with tap cells of rey_tr below.**
  `REYTR_TAPCELLB_CV` has a ring on VSS to the left and one on VDD_1V8 to the
  right, and a transistor of each kind that is always off. The first one stands
  at the first row of transistors, where its contacts meet those of rey_atr. 17
  of them fill a row. They use only poly and locali, so signals cross on met1
  and met2.
- **Logic can take the place of tap cells.** Below the timing capacitors only
  the latch, which switches with the oscillator itself, and nothing that runs on
  the sampling clock. The inverters of the control pins can go in the amplifier.
- **No supply rails outside the cells.** A bar on met2 lies on the upper taps
  for VDD_1V8 and one on the lower for VSS, with the outline of the guard ring,
  `addGuardBar` in cicpy.

## The state machine

`rtl/REYTEMP_CTRL.sv`. `make` in `rtl/` checks it, runs LibreLane and puts the
layout in `design/`, and `sim/tb_ctrl` has the test bench, for the RTL and the gates.

- With AUTO low the sensor is controlled by the pins, as before.
- SEL_REF is a pin in both cases, so one measurement gives fa or fb. Two results at
  the same time take 3480 um2, and there is room for 2600.
- It keeps the plain mean over SWAP, not the geometric one in `py/rey_temp.py`. With
  4 % mismatch in the model that is 0.1 C, and it goes with the square.
- The bit from the sampler is taken on the falling edge, since the two have the same
  clock but not the same clock tree.
- The outputs stand still during a measurement.
- It has the small standard cells, which LibreLane leaves out by default. Without
  them it is 25 % larger and does not fit.
- Magic copies the block from `REYTEMP_CTRL.gds`. When it writes the cells itself it
  adds small shapes between them, and two of those break a rule.

## Area

It must fit in a Tiny Tapeout 1x1 tile, 161 x 111.52 um = 17955 um2. The sum of
the cells in the netlist, without taps, dummies and routing:

| What | Cells | um2 |
|:--|--:|--:|
| Transistors | 139 | 4448 |
| MiM capacitors | 53 | 3392 |
| Resistors | 26 | 1664 |
| Logic | 22 | 774 |
| Bipolars | 9 | 500 |
| Sum | | 10778 |
| With capacitors above the resistors | | 9114 |

For comparison, the core of `rey_pll` is 130.2 x 95.7 um = 12460 um2 in the same
tile.

## Next

**The layout does not match the schematic since 2027-01-01**, so LVS of
`REYTEMP_OTA`, `REYTEMP_BIAS`, `REY_TEMP` and the tile fails. The last commit where
all of it is clean is `8bb44ae`.

1. **Layout of the new amplifier and its compensation:**
   - `REYTEMP_OTA`: `xp_in_a` and `xp_in_b` have two units each and not four. Two
     places in each of the columns `pair_a` and `pair_b` are free: fill, or both
     halves in one column. The block must stay 80 um wide, as the oscillator stands on
     its last ring.
   - `REYTEMP_RES`: `xr_z` takes the places of the two dummies `xr_dum`, from LPI to
     LPZ. The upper plates of `xc_lpa` go to LPZ.
   - `REYTEMP_BIAS`: `xc_lpb` to LPZ, and `xc_vdb`, nine capacitors on VD2, above the
     bipolars. Look first at what is on met3 and met4 there.
2. `make pm VIEW=Lay` in `sim/REYTEMP_BIAS`: at least 45 degrees in all corners. Keep
   the wires of VR1, GA and GB short, 50 fF on one of them takes 5 degrees.
3. The tile again: DRC, LVS, antenna, precheck, and `sim/TILE_CLOCK/clock.py`.
4. Corners and mismatch on the extracted layout, with sf at 1.7 V and -40 C.
5. Refit `K` and `POLY` in `py/rey_temp.py` from the extracted typical run, and
   put the new numbers in the README.
6. The other schematics from figures, see below: BIAS, CMP, OSC, SD, REY_TEMP.
7. The `tapeout` repository, with `info.yaml`, `project.v` and the documentation.
   The pins are in the README.

## The phase margin of the bandgap loop

It was 31 degrees at worst in the extracted layout: fast R and C, 125 C, SEL_REF
high. `sim/REYTEMP_BIAS/pm.py` has all 126 corners. What takes the phase is the gate
capacitance of the input pair on VR1, after the 92 kohm of R1, and with SEL_REF high
also R2 with the capacitor on VD2. The schematic with the capacitance of the layout:

| | SEL_REF low | SEL_REF high |
|:--|--:|--:|
| Before | 36.8 | 31.1 |
| Input pair of 2 units and not 4 on each side | 48.2 | 37.3 |
| and `xr_z`, a zero from 31 kohm in series with the 11 capacitors on LPI | 56.7 | 44.9 |
| and 9 more capacitors on VD2 | 57.4 | 50.2 |

In all corners 49.8 degrees, and 16 dB of gain margin. More capacitance on LPI alone
gives 0.7 degrees for 50 fF. The noise of one state goes from 194 to 211 mK.

## Schematics from figures

`tikz/<cell>.tex` is a cictikz figure, and `py/tikzsch.py` puts every transistor and
wire in the same place in the xschem schematic. cictikz finds the nets. A table in
`py/gen_sch.py` says which transistors a symbol in the figure stands for. Bulks, power
down, dummies and taps are not in the figure, but in the lower part of the sheet.

`REYTEMP_OTA` is made this way. To convert a cell: draw the figure, keep the names of
the instances, and compare the netlist before and after, which must be the same. For
the README: `cictikz render tikz/<cell>.tex --wrap --svg`.

## Power down

Every gate has a defined voltage when PWRUP_1V8 is low. VIN, VIP and VO1 have an
nmos on PWRUP_N_1V8, and VSU has one in `REYTEMP_TAPPD`, a tap cell with its nmos in
use. The start-up branch is after `xp_tail0`. VC, VR1, VD2, VTAIL and VO1 are at
ground.

These are not held, since they are no gates: OA and OB, SA, SB and SC between the
mirror and its cascodes, and VS of the comparators. They have about 1 Gohm.

**The current is 6 uA in the worst corner, and that is accepted.** It is fs at 125 C,
which has the fast pmos. The gates are at the supplies, checked for all 276
transistors in the logic, but the threshold voltage of a pmos with 0.16 um gate is
only 0.09 V there, so 22 of them leak 0.24 uA each. It is 0.3 uA in typical at 125 C
and 5 nA at 25 C. High threshold pmos in the logic would give about 0.03 uA.

The flip-flops of `REYTEMP_SD` have no reset, so an operating point can put them at
half the supply, with a large current. Use a transient, with some clocks first.

## The extracted layout, typical, 2027-01-01

The sensor alone, before the state machine, with capacitance and no resistance.

| | Schematic | Layout |
|:--|--:|--:|
| Error, -40 to 125 C, with its own fit | +-0.05 C | +-0.02 C |
| The same, calibrated at 25 C | -0.09 to +0.02 C | 0 to +0.05 C |
| Frequency at 25 C, SEL_REF low / high | 2.54 / 4.30 MHz | 2.22 / 3.77 MHz |

The fit for the layout is K = 1.270 and POLY = [738.17, -18.16]. It is not in
`py/rey_temp.py` yet, since the sampler has moved after this. A run takes 6 minutes.

## Does the state machine disturb the oscillator?

No, at the one point that is simulated. `sim/TILE_CLOCK/clock.py`, on the extracted
tile, with 5 ohm in VDPWR and in VGND. The frequency is that of the oscillator:

| | Frequency | Period, rms | Supply | Current |
|:--|--:|--:|--:|--:|
| Clock stopped | 2.2218 MHz | 19 ps | 5 mV | 87 uA |
| Sampler | -0.005 % | 113 ps | 47 mV | 125 uA |
| State machine and sampler | 0.000 % | 118 ps | 47 mV | 133 uA |

0.005 % is 0.01 C. With an ideal supply the period moves by 29 ps, so what there is
comes through the supply.

The extracted netlist has the area of the antenna diodes without a unit, and ngspice
then makes them 1e12 times too large. The script corrects them.

## Simulations on 2026-12-31

With the switches of today and the new amplifier, before the power down above and the two transistors on LPI.
The README still has the numbers from before that.

- Typical: +-0.05 C, and 0.11 C at most when calibrated at 25 C.
- 15 mismatch samples: -1.3 to +2.8 C calibrated at 25 C, with CHOP and SWAP.
- **Not to be trusted yet:** the corner sf at 1.7 V and -40 C, where no control
  signal ever moved in the simulator. The circuit is not the cause. Run it
  again, with a largest time step if needed.
- One sample showed -60 C, since cicsim deleted its raw file for 85 C: it cleans
  up `_8*` before sample 8. The raw files are now named `_T85`. That has not been
  run yet.

## The order of the blocks in REYTEMP_BIAS

    amplifier, turned                        |  oscillator
    resistors, turned | bipolars | nmos, turned | taps | pmos, turned

It has the least wire of 7680 placements, all orders of the blocks, turned or not,
with the amplifier to either side and either way up: 738 um. The first idea,
bipolars, resistors, nmos and pmos, has 810 um, and the middle one 1103 um. The
wires between the rows take four tracks.

## Decided about the layout of the transistors

- **The source pin stays on the lower source.** In the middle of the bar up the side
  it is at the height of the drain. That is simpler for a cascode beside its mirror,
  but a pair and the switches need two heights for their wires.

## Open

- **Clock coupling** is simulated on the extracted tile at one point only: typical,
  25 C, SEL_REF low, 16 MHz, 4.5 us. On silicon, measure with two clock frequencies:
  `fa/fb` must not change.
- **Flicker noise** is simulated in the typical corner at 25 C only.
- **The mirror of the amplifier** has one output transistor of 3 um2 on each side,
  which is most of the offset before CHOP. Two would take it from 7.9 to about
  6.6 mV, and there is room in the column of `xp_pwr2`.
- **GitHub Pages** must be turned on for the repository before DOCS can pass.
- **Supply noise** is not simulated.
