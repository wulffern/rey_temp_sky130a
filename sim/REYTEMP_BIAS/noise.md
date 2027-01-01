# Flicker noise of REY_TEMP, schematic, typical, 25 C

Made by `make noise`.

## Where the flicker noise comes from

| Removed by | SEL_REF low | SEL_REF high |
|:--|--:|--:|
| SWAP | 32.4 % | 92.9 % |
| CHOP | 66.4 % | 7.1 % |
| nothing | 1.2 % | 0.0 % |

The corner between flicker and white noise is at 56 kHz with SEL_REF low and 70 kHz with SEL_REF high.

The comparator is the same in both, so the ratio removes most of its noise. Alone it has 23 uV rms for each factor e in frequency.

## Error against time

mK rms, from 0.0001 Hz (about three hours after calibration) and up.

| Total time [ms] | No chop | CHOP, 32 us states | CHOP and SWAP, once | CHOP and SWAP, 32 us states |
|--:|--:|--:|--:|--:|
| 0.26 | 154 | 53 | 49 | 49 |
| 0.51 | 151 | 43 | 47 | 36 |
| 1.02 | 148 | 37 | 46 | 29 |
| 2.05 | 146 | 34 | 46 | 24 |
| 4.10 | 143 | 32 | 45 | 21 |
| 8.19 | 140 | 30 | 45 | 20 |
| 16.38 | 137 | 29 | 45 | 19 |
| 32.77 | 134 | 28 | 45 | 18 |
| 65.54 | 131 | 27 | 44 | 17 |
| 131.07 | 128 | 26 | 44 | 16 |

The two ends of the range, at 1.8 V:

| Measurement | States | Time [ms] | Energy [nJ] | Noise [mK] |
|:--|--:|--:|--:|--:|
| One state, SEL_REF low, fb kept | 1 | 0.032 | 5 | 211 |
| CHOP and SWAP, SEL_REF low, fb kept | 4 | 0.128 | 20 | 51 |
| All eight states | 8 | 0.256 | 49 | 49 |
| All eight states, 16 times | 128 | 4.1 | 785 | 21 |

What is left in the last column, mK rms:

| Total time [ms] | OTA | Swapped mirror | Bipolars, 8x mirror | Comparator | White |
|--:|--:|--:|--:|--:|--:|
| 0.26 | 27.4 | 28.4 | 21.1 | 9.4 | 16.2 |
| 0.51 | 19.2 | 19.1 | 20.4 | 6.2 | 11.5 |
| 1.02 | 13.6 | 13.1 | 19.9 | 4.1 | 8.1 |
| 2.05 | 9.6 | 9.0 | 19.4 | 2.8 | 5.7 |
| 4.10 | 6.8 | 6.3 | 18.9 | 1.9 | 4.1 |
| 8.19 | 4.8 | 4.4 | 18.4 | 1.3 | 2.9 |
| 16.38 | 3.4 | 3.1 | 17.9 | 0.9 | 2.0 |
| 32.77 | 2.4 | 2.2 | 17.4 | 0.7 | 1.4 |
| 65.54 | 1.7 | 1.5 | 16.9 | 0.5 | 1.0 |
| 131.07 | 1.2 | 1.1 | 16.3 | 0.3 | 0.7 |
