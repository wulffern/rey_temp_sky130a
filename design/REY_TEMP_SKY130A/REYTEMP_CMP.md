Half of the oscillator: the timing capacitor with its switch and reset, the
comparator, and half of the latch. VT and the output of the comparator do not
leave the cell.

The switch has a low threshold, since it shall conduct at 0.87 V with a 1.7 V
supply at -40 C. The charge it puts into the capacitor is the same in $f_a$ and
$f_b$, and so is the offset of the comparator, so the ratio removes them. The
lower plate of the capacitor is at VSS, and shields VT from what is below it.
