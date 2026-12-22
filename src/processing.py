import numpy as np


def ema(x, n=10):
    alpha = 2.0 / (1.0 + n)
    out = np.zeros_like(x, dtype=float)
    out[0] = x[0]
    for i in range(1, len(x)):
        out[i] = x[i] * alpha + out[i - 1] * (1 - alpha)
    return out


def fir_filter(x, b):
    b = np.asarray(b, dtype=float)
    m = len(b)
    y = np.zeros(len(x))
    for n in range(len(x)):
        acc = 0.0
        for j in range(m):
            if n - j >= 0:
                acc += x[n - j] * b[j]
        y[n] = acc
    return y


FIR_COEFFS = [0.04, 0.24, 0.44, 0.24, 0.04]
