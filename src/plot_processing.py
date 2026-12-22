import matplotlib.pyplot as plt
import sys, os
sys.path.append(os.path.dirname(__file__))
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from generator import generate_temperature_signal
from receiver import Receiver, Sampler
from processing import ema, fir_filter, FIR_COEFFS

t, x_full = generate_temperature_signal(n_samples=1000, fs=50.0)
rec = Receiver(buffer_size=512)
rec.read(x_full)
buffered = rec.get_buffer()
sampler = Sampler(source_fs=50.0, target_fs=25.0)
x_ds = sampler.downsample(buffered)

x_ema = ema(x_ds, n=10)
x_fir = fir_filter(x_ds, FIR_COEFFS)

plt.figure(figsize=(10, 6))
plt.subplot(3, 1, 1)
plt.plot(x_ds, "r-", lw=0.8)
plt.title("Входной сигнал после дискретизации")
plt.subplot(3, 1, 2)
plt.plot(x_ema, "b-", lw=1.0)
plt.title("После EMA (N=10)")
plt.subplot(3, 1, 3)
plt.plot(x_fir, "g-", lw=1.0)
plt.title("После КИХ-фильтра")
plt.tight_layout()
plt.savefig("docs/processing.png", dpi=150)
plt.close()
print("График сохранён: docs/processing.png")
