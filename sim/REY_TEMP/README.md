Schematic. The testbench steps through the eight states of SEL_REF, CHOP and SWAP, at -40, 0, 25, 85 and 125 C.

#### Temperature error (tran)

Corners are ss, ff, sf, fs, hh and ll at 1.7 and 1.9 V. Mismatch is 16 samples at 1.8 V.



|**Name**|**Parameter**|**Description**| |**Min**|**Typ**|**Max**| Unit|
|:---|:---|:---|---:|:---:|:---:|:---:| ---:|
||**err\_both\_raw\_max** |Not calibrated, CHOP and SWAP averaged| **Spec**  | **-5.00** | **0.00** | **5.00** | **C** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 0.16 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|-1.12 | 0.63 | 1.39 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|<span style='color:red'>**-5.05**</span> | 0.27 | <span style='color:red'>**5.60**</span> | |
||**err\_both\_raw\_min** |Not calibrated, CHOP and SWAP averaged| **Spec**  | **-5.00** | **0.00** | **5.00** | **C** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | -0.16 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|-2.06 | -0.20 | 0.68 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|<span style='color:red'>**-6.20**</span> | -0.69 | 4.83 | |
||**err\_both\_1p\_max** |Calibrated at 25 C, CHOP and SWAP averaged| **Spec**  | **-2.00** | **0.00** | **2.00** | **C** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 0.18 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|0.21 | 0.54 | 1.01 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|-1.29 | 1.02 | <span style='color:red'>**3.34**</span> | |
||**err\_both\_1p\_min** |Calibrated at 25 C, CHOP and SWAP averaged| **Spec**  | **-2.00** | **0.00** | **2.00** | **C** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | -0.14 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|-1.76 | -0.26 | 0.00 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|<span style='color:red'>**-2.01**</span> | -0.60 | 0.80 | |
||**err\_chop\_1p\_max** |Calibrated at 25 C, CHOP averaged| **Spec**  | **-10.00** | **0.00** | **10.00** | **C** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 0.18 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|0.23 | 0.56 | 0.87 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|-3.72 | 2.98 | 9.68 | |
||**err\_chop\_1p\_min** |Calibrated at 25 C, CHOP averaged| **Spec**  | **-10.00** | **0.00** | **10.00** | **C** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | -0.13 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|-1.77 | -0.25 | 0.00 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|-6.31 | -2.06 | 2.20 | |
||**err\_none\_1p\_max** |Calibrated at 25 C, one state only| **Spec**  | **-20.00** | **0.00** | **20.00** | **C** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 0.19 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|0.22 | 0.56 | 0.87 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|-18.67 | 6.94 | <span style='color:red'>**32.55**</span> | |
||**err\_none\_1p\_min** |Calibrated at 25 C, one state only| **Spec**  | **-20.00** | **0.00** | **20.00** | **C** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | -0.12 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|-1.77 | -0.25 | 0.00 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|-13.12 | -3.86 | 5.39 | |
||**fa\_min** |Frequency, SEL_REF low| **Spec**  | **1.000** | **2.500** | **6.000** | **MHz** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 1.753 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|1.383 | 1.754 | 2.280 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|1.678 | 1.758 | 1.839 | |
||**fa\_max** |Frequency, SEL_REF low| **Spec**  | **1.000** | **2.500** | **6.000** | **MHz** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 4.015 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|3.172 | 4.013 | 5.199 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|3.847 | 4.025 | 4.202 | |
||**fb\_min** |Frequency, SEL_REF high| **Spec**  | **2.000** | **4.200** | **8.000** | **MHz** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 3.942 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|3.132 | 3.939 | 5.110 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|3.820 | 3.958 | 4.096 | |
||**fb\_max** |Frequency, SEL_REF high| **Spec**  | **2.000** | **4.200** | **8.000** | **MHz** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 4.351 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|3.436 | 4.366 | 5.653 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|4.269 | 4.365 | 4.461 | |
||**idda\_25** |Supply current, SEL_REF low| **Spec**  | **5.0** | **85.0** | **100.0** | **uA** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 86.2 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|67.2 | 86.3 | <span style='color:red'>**108.9**</span> | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|64.6 | 84.6 | <span style='color:orange'>**104.6**</span> | |
||**iddb\_25** |Supply current, SEL_REF high| **Spec**  | **5.0** | **130.0** | **160.0** | **uA** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 126.9 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|96.8 | 126.8 | 158.3 | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|111.1 | 125.9 | 140.7 | |
||**iddq\_25** |Power down current| **Spec**  | **0.00** | **10.00** | **50.00** | **nA** |
| | | |<a href='results/tran_Sch_typical.html'>Sch_typ</a>| | 5.37 |  | |
| | | |<a href='results/tran_Sch_etc.html'>Sch_etc</a>|3.82 | 5.47 | <span style='color:red'>**189.47**</span> | |
| | | |<a href='results/tran_Sch_mc.html'>Sch_3std</a>|4.77 | 5.35 | 5.93 | |

#### Bitstream (sd)

SD high and a 16 MHz clock, 25 C. The frequency from the bitstream against the period of the oscillator.



|**Name**|**Parameter**|**Description**| |**Min**|**Typ**|**Max**| Unit|
|:---|:---|:---|---:|:---:|:---:|:---:| ---:|
||**ferr\_tri** |Frequency error, triangular window over 31 us| **Spec**  | **-0.2000** | **0.0000** | **0.2000** | **%** |
| | | |<a href='results/sd_Sch_typical.html'>Sch_typ</a>| | -0.0033 |  | |
||**ferr\_count** |Frequency error, plain count over 31 us| **Spec**  | **-2.0000** | **0.0000** | **2.0000** | **%** |
| | | |<a href='results/sd_Sch_typical.html'>Sch_typ</a>| | 0.2235 |  | |
||**idd** |Supply current with the sampler running| **Spec**  | **5.0** | **90.0** | **110.0** | **uA** |
| | | |<a href='results/sd_Sch_typical.html'>Sch_typ</a>| | 89.7 |  | |

