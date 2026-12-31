The amplifier makes VR1 equal to VC. Two switches choose what stands below VR1:

- `SEL` low: the base of Q2 is at VSS, so Q2 conducts, and $R_1$ has
  $\Delta V = kT/q \ln 64$ across it.
- `SEL` high: the base of Q2 is at VDD, which turns Q2 off, and $R_2$ takes the
  current to VSS. $V_C$ stands across $R_1 + R_2$.

Neither switch is in series with $\Delta V$. The base switch only carries the
base current of Q2.

`SWAP` trades xp_src_m0, which sets the current in the resistor, with
xp_src_m1, which sets the current in the oscillator. A mismatch between them
turns upside down, so the geometric mean of the two frequencies does not have it.

The capacitor on VD2 keeps the loop stable when `SEL` is high. Without it the
resistance from VR1 to VSS is four times that of $R_1$ at all frequencies.
