import numpy as np

def generate_temperature_signal(n_samples=500, fs=50.0):
    """
    Эмулятор датчика температуры.
    Аддитивная модель из методички, вариант 1:
    A = [1, 0.5, 0.25], F = [0.1, 0.1, 0.4]
    """
    A = [1.0, 0.5, 0.25]
    F = [0.1, 0.1, 0.4]
    t = np.arange(n_samples) / fs
    signal = np.zeros(n_samples)
    for a, f in zip(A, F):
        signal += a * np.sin(2 * np.pi * f * t)
    rng = np.random.default_rng(42)
    signal += rng.normal(0, 0.05, n_samples)
    return t, signal

if __name__ == "__main__":
    t, x = generate_temperature_signal()
    print("Число отсчётов:", len(x))
    print("Первые 5 значений:", np.round(x[:5], 3))
    print("Минимум:", round(float(x.min()), 3))
    print("Максимум:", round(float(x.max()), 3))
