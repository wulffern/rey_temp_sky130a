# REY_TEMP plan

Status 2026-12-31: schematics drawn and simulated. Three blocks have a layout,
clean in DRC, LVS and antenna. The rows are 32 um:

| Block | um | What |
|:--|--:|:--|
| `REYTEMP_OSC` | 80 x 32 | Two halves, `REYTEMP_CMP`, mirrored, each with its part of the latch |
| `REYTEMP_OTA` | 80 x 32 | The chopped amplifier, with 8 of the capacitors. The input pair is a `DiffPair` in the middle |
| `REYTEMP_BIP` | 24 x 24 | Q1 in the middle of the eight of Q2, `REYTEMP_PNP` on the 8 um grid |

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

1. Layout with cicpy, one sidecar for each block: the rest of `REYTEMP_BIAS`,
   `REYTEMP_SD`, then the top. Flip-flops as far from the timing capacitors as
   the tile allows.
2. DRC, LVS and extraction, then corners and mismatch on the extracted layout.
3. Refit `K` and `POLY` in `py/rey_temp.py` from the extracted typical run.

## Open

- **Phase margin with SEL_REF high** is 39 to 43 degrees in typical and 34
  degrees in the worst corner. The transients settle, but more capacitance on
  VD2 would help, if there is room.
- **Clock coupling** into the oscillator is not simulated. It needs the layout.
  On silicon, measure with two clock frequencies: `fa/fb` must not change.
- **Flicker noise** is simulated in the typical corner at 25 C only.
- **Power-down current** is 5 nA in typical at 25 C, but 0.3 uA at 125 C, and
  6 uA at 125 C with fast NMOS and slow PMOS. Find which transistors leak.
- **Mismatch** is 16 samples. The 3 sigma error of +3.3 C is over the goal of
  2 C. What is left after CHOP and SWAP has not been split into parts.
- **Supply noise** is not simulated.
