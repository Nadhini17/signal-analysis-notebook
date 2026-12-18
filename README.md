# Signals Analysis Notebook

Signals and Systems Capstone Project

## Aim
To generate and analyse basic signals using Python - sine wave,
unit step, unit impulse, and study sampling and aliasing.

## 1. Sine Wave
x(t) = A sin(2 pi f t)
- Amplitude A = 1
- Frequency f = 5 Hz
- Time Period T = 1/f = 0.2 sec
- Angular frequency w = 2 pi f = 31.4 rad/sec

## 2. Basic Signals
- Unit Impulse: delta(t) = 1 at t=0, else 0
- Unit Step: u(t) = 1 for t>=0, else 0
- Ramp: r(t) = t for t>=0, else 0

| Signal | Equation | Energy/Power |
|---|---|---|
| Sine | A sin(wt) | Power signal |
| Step | u(t) | Power signal |
| Impulse | delta(t) | Energy signal |

## 3. Sampling Theorem
To recover a signal correctly, sampling frequency fs must be
greater than twice the maximum frequency.
fs > 2 * fm  (Nyquist rate = 2 fm)

For f = 5 Hz, Nyquist rate = 10 Hz. We used fs = 100 Hz, so no aliasing.

## 4. Aliasing
If fs < 2 fm, high frequency looks like low frequency.
This error is called aliasing. Example: sampling 5 Hz at 6 Hz
gives a false 1 Hz signal.

## Conclusion
Amplitude, frequency and sampling decide the signal shape.
Correct sampling avoids aliasing and helps in DSP, communication
and audio processing.
