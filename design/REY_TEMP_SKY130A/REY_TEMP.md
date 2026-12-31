The bias makes a current and a voltage from two diode voltages. The oscillator
turns them into a frequency, and the sampler turns the phase of the oscillator
into a bitstream.

With `SEL_REF_1V8` low, the current is $\Delta V/R_1$, and the frequency is

$$ f_a = \frac{1}{2 R_1 C}\frac{\Delta V}{V_C} $$

With `SEL_REF_1V8` high, the current is $V_C/(R_1 + R_2)$, and $V_C$ drops out

$$ f_b = \frac{1}{2 (R_1 + R_2) C} $$

The ratio has no $C$, and only a ratio of equal resistors

$$ \frac{f_a}{f_b} = \frac{R_1 + R_2}{R_1}\frac{\Delta V}{V_C} $$
