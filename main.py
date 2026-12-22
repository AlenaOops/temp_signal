import numpy as np
from src.generator import generate_temperature_signal
from src.receiver import Receiver, Sampler
from src.processing import ema, fir_filter, FIR_COEFFS

t, x_full = generate_temperature_signal(n_samples=1000, fs=50.0)

rec = Receiver(buffer_size=512)
rec.read(x_full[:500])
rec.read(x_full[500:])
buffered = rec.get_buffer()

sampler = Sampler(source_fs=50.0, target_fs=25.0)
x_ds = sampler.downsample(buffered)

x_ema = ema(x_ds, n=10)
x_fir = fir_filter(x_ds, FIR_COEFFS)

print("Принято отсчётов:", len(buffered))
print("После дискретизации:", len(x_ds))
print("Среднее до обработки:", round(float(x_ds.mean()), 3))
print("Среднее после EMA:", round(float(x_ema.mean()), 3))
print("Среднее после КИХ:", round(float(x_fir.mean()), 3))
