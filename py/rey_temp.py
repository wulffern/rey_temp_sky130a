"""What the MCU does with REY_TEMP, as a reference in Python.

A measurement is one state of the two mode pins, held for as long as the MCU
wants:

    fa   frequency with SEL_REF low, I = Delta V / R1
    fb   frequency with SEL_REF high, I = V_C / (R1 + R2)

CHOP swaps the two halves of the amplifier, and SWAP trades the two mirror
transistors that set the ratio between the current in the bandgap and the
current in the oscillator. Measuring with both levels of a pin and taking the
mean removes the mismatch and the flicker noise of what it swaps.
"""
import numpy as np

T0 = 273.15

#- From tran_Sch_typical. mu = K r/(1 + K r), r = fa/fb, is close to a straight
#- line in temperature: K scales Delta V so that its slope cancels that of V_C.
#- Refit with fit.py when the schematic or the layout changes.
K = 1.255
POLY = [735.907, -14.759]


def rate(bits, fs):
    """Edges per second from a bitstream, with a triangular window. The ends
    weigh little, so the noise the sampler has moved up in frequency goes
    away. A plain mean() only sees the first and the last sample."""
    b = np.asarray(bits, float)
    n = len(b)
    w = np.minimum(np.arange(1, n + 1), np.arange(n, 0, -1))
    return (w*b).sum()/w.sum()*fs


def frequency(bits, fs):
    """Oscillator frequency from a bitstream: two edges to a period."""
    return rate(bits, fs)/2


def from_ctrl(result, fs, long=0, window=512):
    """Oscillator frequency from the three bytes of REYTEMP_CTRL. It adds up the
    windows of the four states of CHOP and SWAP, 16 times with LONG. The sum of
    the weights in a window is 2(1 + 2 + .. + window/2)."""
    states = 64 if long else 4
    return np.asarray(result, float)/(states*window/2*(window/2 + 1))*fs/2


def combine(f):
    """One frequency from f[chop][swap]. The amplifier offset adds to a voltage,
    so its mean is the plain one. The mirror error is a ratio that turns
    upside down, so its mean is the geometric one."""
    f = np.asarray(f, float).mean(axis=0)
    return np.exp(np.log(f).mean(axis=0))


def mu(fa, fb, k=None):
    k = K if k is None else k
    r = np.asarray(fa, float)/np.asarray(fb, float)
    return k*r/(1 + k*r)


def temperature(fa, fb, gain=1.0):
    """Celsius from the two frequencies. gain is the one point calibration."""
    return gain*np.polyval(POLY, mu(fa, fb)) - T0


def calibrate(fa, fb, celsius):
    """The gain that makes temperature(fa, fb) read celsius."""
    return (celsius + T0)/(temperature(fa, fb) + T0)


def fit(fa, fb, celsius):
    """K and POLY that give the straightest line. Returns (K, POLY, worst
    error in kelvin)."""
    t = np.asarray(celsius, float) + T0
    best = None
    for k in np.arange(0.3, 4, 0.005):
        m = mu(fa, fb, k)
        p = np.polyfit(m, t, 1)
        e = np.abs(np.polyval(p, m) - t).max()
        if best is None or e < best[2]:
            best = (float(k), [float(x) for x in p], float(e))
    return best
