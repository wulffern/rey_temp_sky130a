# REY_TEMP plan

Status 2026-12-31: schematics drawn and simulated. The layout of the oscillator,
`REYTEMP_OSC`, is done, 89 x 35 um with its supply rails: two comparators,
`REYTEMP_CMP`, mirrored about the ring they share, and the latch. DRC, LVS and
antenna are clean. The rest has no layout yet, `REY_TEMP.mag` and the Tiny
Tapeout `.mag` are the empty template.

With the extracted oscillator and the rest as schematic, typical, both
frequencies are 12 to 13 % lower. The error without calibration is -0.5 to
+0.3 C, with the constants from the schematic.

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

`py/gen_sch.py` draws all schematics. Change a size there, not in xschem.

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

1. Layout with cicpy, one sidecar for each block: `REYTEMP_SD`, `REYTEMP_OTA`,
   `REYTEMP_BIAS`, then the top. The
   blocks are 32 um high, on the 8 um grid, so that three rows fill the tile. Flip-flops as far from the
   timing capacitors as the tile allows.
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
