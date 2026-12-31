The phase of the oscillator is the integral of its frequency, and it wraps by
itself. Sampling the phase and taking the difference from the last sample gives a
first order sigma-delta modulator without feedback. `BS_1V8` is high for each
sample where the oscillator has changed, so the clock must be more than twice the
frequency of the oscillator.

The difference is taken after the second flip-flop. A wrong decision in the first
one then moves an edge by one sample, and its error is shaped as the rest of the
quantization noise.

With `SD_1V8` low the sampler has no clock, and the oscillator is on
`OSC_TEMP_1V8`.
