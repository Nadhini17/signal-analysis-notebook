import numpy as np
import matplotlib.pyplot as plt

# Sine wave
A = 1
f = 5
fs = 100
t = np.arange(0, 1, 1/fs)
x = A * np.sin(2 * np.pi * f * t)

print("Amplitude:", A)
print("Frequency:", f, "Hz")
print("Time Period:", 1/f, "sec")
print("Nyquist Rate:", 2*f, "Hz")
print("Sampling Frequency:", fs, "Hz - No Aliasing")

plt.plot(t, x)
plt.title("Sine Wave 5 Hz")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()

# Unit Step and Impulse
n = np.arange(-5, 6)
step = np.where(n >= 0, 1, 0)
impulse = np.where(n == 0, 1, 0)
print("Step:", step)
print("Impulse:", impulse)
