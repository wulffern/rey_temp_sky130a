# REY_TEMP plan

Status 2026-12-31: schematics drawn and simulated. The oscillator and
`REYTEMP_BIAS`, with the amplifier in it, have a layout, clean in DRC, LVS and
antenna. The rows are 32 um:

| Block | um | What |
|:--|--:|:--|
| `REYTEMP_OSC` | 80 x 32 | Two halves, `REYTEMP_CMP`, mirrored, each with its part of the latch |
| `REYTEMP_BIAS` | 145 x 69 | All of the below, in two rows. The oscillator has its place beside the amplifier |
| `REYTEMP_OTA` | 80 x 32 | The chopped amplifier, with 8 of the capacitors. The input pair is a `DiffPair` in the middle |
| `REYTEMP_BIP` | 24 x 24 | Q1 in the middle of the eight of Q2, `REYTEMP_PNP` on the 8 um grid |
| `REYTEMP_MIR` | 40 x 32 | The pmos of `REYTEMP_BIAS`: mirror, cascodes, start-up. A block of the layout only |
| `REYTEMP_RES` | 64 x 32 | The resistors of `REYTEMP_BIAS`, with 32 capacitors above. A block of the layout only |
| `REYTEMP_SWP` | 8 x 32 | The nmos of `REYTEMP_BIAS`: SWAP, SEL_REF, start-up. A block of the layout only |

The rest has no layout yet, `REY_TEMP.mag` and the Tiny Tapeout `.mag` are the
empty template.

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

Layout first, few simulations until it is done.

1. **The supply bars of the lower row** of `REYTEMP_BIAS`: VSS along the bottom and
   VDD_1V8 over `REYTEMP_MIR`, as in the amplifier. The supplies are joined, but over
   the guard rings on locali and two straps to the amplifier.
2. **Layout of `REYTEMP_SD`**, flip-flops as far from the timing capacitors as the
   tile allows, then the top: `REYTEMP_BIAS` below, the oscillator beside the
   amplifier, and the logic in the third row. IT, IBC and VC go to the oscillator.
3. DRC, LVS and extraction, then corners and mismatch on the extracted layout.
4. Refit `K` and `POLY` in `py/rey_temp.py` from the extracted typical run, and
   put the new numbers in the README.

## Power down

VIN, VIP and VO1 have an nmos on PWRUP_N_1V8, and the start-up branch is after
`xp_tail0`. In an operating point at 125 C, VC, VR1, VD2, VTAIL, VS and VO1 are below
0.1 V. SA, SB and SC, between the mirror and its cascodes, are 0.05 V below the
supply, and OA and OB are held high through the switches.

The flip-flops of `REYTEMP_SD` have no reset, so an operating point can put them at
half the supply, with a large current. Use a transient for the current in power
down.

## Simulations on 2026-12-31

With the switches of today and the new amplifier, before the power down above and the two transistors on LPI.
The README still has the numbers from before that.

- Typical: +-0.05 C, and 0.11 C at most when calibrated at 25 C.
- 15 mismatch samples: -1.3 to +2.8 C calibrated at 25 C, with CHOP and SWAP.
- Phase margin: 41 degrees in typical and 37 in the worst corner.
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

- **Phase margin with SEL_REF high** is low, see above. The transients settle, but
  more capacitance on VD2 would help, if there is room.
- **Clock coupling** into the oscillator is not simulated. It needs the layout.
  On silicon, measure with two clock frequencies: `fa/fb` must not change.
- **Flicker noise** is simulated in the typical corner at 25 C only.
- **Power-down current** is 5 nA in typical at 25 C, but 0.3 uA at 125 C, and
  6 uA at 125 C with fast nmos. Nearly all of it is the logic gates of rey_tr,
  0.24 uA each in that corner. The start-up branch is 0.04 uA in typical at 125 C.
- **The mirror of the amplifier** has one output transistor of 3 um2 on each side,
  which is most of the offset before CHOP. Two would take it from 7.9 to about
  6.6 mV, and there is room in the column of `xp_pwr2`.
- **GitHub Pages** must be turned on for the repository before DOCS can pass, and
  LVS in GitHub Actions fails until the top has a layout.
- **Supply noise** is not simulated.
