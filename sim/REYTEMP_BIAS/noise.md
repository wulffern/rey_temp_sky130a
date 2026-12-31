# Flicker noise of REY_TEMP, schematic, typical, 25 C

Made by `make noise`.

## Where the flicker noise comes from

| Removed by | SEL_REF low | SEL_REF high |
|:--|--:|--:|
| SWAP | 37.4 % | 94.0 % |
| CHOP | 61.3 % | 6.0 % |
| nothing | 1.4 % | 0.0 % |

The corner between flicker and white noise is at 58 kHz with SEL_REF low and 68 kHz with SEL_REF high.

The comparator is the same in both, so the ratio removes most of its noise. Alone it has 23 uV rms for each factor e in frequency.

## Error against time

mK rms, from 0.0001 Hz (about three hours after calibration) and up.

| Total time [ms] | No chop | CHOP, 32 us states | CHOP and SWAP, once | CHOP and SWAP, 32 us states |
|--:|--:|--:|--:|--:|
| 0.26 | 139 | 51 | 46 | 46 |
| 0.51 | 136 | 42 | 45 | 35 |
| 1.02 | 134 | 37 | 44 | 28 |
| 2.05 | 131 | 34 | 43 | 24 |
| 4.10 | 129 | 32 | 43 | 21 |
| 8.19 | 126 | 30 | 43 | 20 |
| 16.38 | 123 | 29 | 43 | 18 |
| 32.77 | 121 | 28 | 42 | 18 |
| 65.54 | 118 | 27 | 42 | 17 |
| 131.07 | 115 | 26 | 42 | 16 |

The two ends of the range, at 1.8 V:

| Measurement | States | Time [ms] | Energy [nJ] | Noise [mK] |
|:--|--:|--:|--:|--:|
| One state, SEL_REF low, fb kept | 1 | 0.032 | 5 | 194 |
| CHOP and SWAP, SEL_REF low, fb kept | 4 | 0.128 | 20 | 48 |
| All eight states | 8 | 0.256 | 49 | 46 |
| All eight states, 16 times | 128 | 4.1 | 785 | 21 |

What is left in the last column, mK rms:

| Total time [ms] | OTA | Swapped mirror | Bipolars, 8x mirror | Comparator | White |
|--:|--:|--:|--:|--:|--:|
| 0.26 | 24.2 | 27.9 | 21.1 | 9.4 | 15.1 |
| 0.51 | 17.0 | 18.8 | 20.4 | 6.2 | 10.7 |
| 1.02 | 12.0 | 12.8 | 19.8 | 4.1 | 7.6 |
| 2.05 | 8.5 | 8.9 | 19.3 | 2.8 | 5.3 |
| 4.10 | 6.0 | 6.2 | 18.8 | 1.9 | 3.8 |
| 8.19 | 4.2 | 4.3 | 18.3 | 1.3 | 2.7 |
| 16.38 | 3.0 | 3.0 | 17.8 | 0.9 | 1.9 |
| 32.77 | 2.1 | 2.1 | 17.3 | 0.7 | 1.3 |
| 65.54 | 1.5 | 1.5 | 16.8 | 0.5 | 0.9 |
| 131.07 | 1.1 | 1.1 | 16.3 | 0.3 | 0.7 |
