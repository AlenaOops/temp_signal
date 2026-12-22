import matplotlib.pyplot as plt
import sys
import os

sys.path.append(os.path.dirname(__file__))
from generator import generate_temperature_signal

t, x = generate_temperature_signal()
plt.figure(figsize=(10, 4))
plt.plot(t, x, "r-", lw=0.8)
plt.title("Сигнал эмулятора датчика температуры (вариант 1)")
plt.xlabel("Время, с")
plt.ylabel("Значение")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("temp_signal/docs/signal.png", dpi=150)
plt.close()
print("График сохранён: temp_signal/docs/signal.png")
₹