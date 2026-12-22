import numpy as np
from src.generator import generate_temperature_signal
from src.receiver import Receiver, Sampler
from src.processing import ema, fir_filter, FIR_COEFFS
from src.database import Database
from src.visualization import plot_result

# 1. Генерация
t, x_full = generate_temperature_signal(n_samples=1000, fs=50.0)

# 2. Приём + буфер
rec = Receiver(buffer_size=512)
rec.read(x_full[:500])
rec.read(x_full[500:])
buffered = rec.get_buffer()

# 3. Дискретизация
sampler = Sampler(source_fs=50.0, target_fs=25.0)
x_ds = sampler.downsample(buffered)
t_ds = np.arange(len(x_ds)) / 25.0

# 4. Обработка
x_ema = ema(x_ds, n=10)
x_fir = fir_filter(x_ds, FIR_COEFFS)

print("Принято отсчётов:", len(buffered))
print("После дискретизации:", len(x_ds))
print("Среднее до обработки:", round(float(x_ds.mean()), 3))
print("Среднее после EMA:", round(float(x_ema.mean()), 3))
print("Среднее после КИХ:", round(float(x_fir.mean()), 3))

# 5. Сохранение в БД
db = Database()
sid = db.save("temperature_emulator", 25, x_ds.tobytes(), x_ema.mean())
print("Сохранено в БД: id =", sid)
print("Хеш SHA-256:", db.hash_data(x_ds.tobytes())[:16], "...")
print("Записей в БД:", len(db.all()))

# 6. Визуализация
path = plot_result(t_ds, x_ds, x_ema)
print("График сохранён:", path)
