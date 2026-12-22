import matplotlib.pyplot as plt


def plot_result(t, raw, smoothed, path="docs/result.png"):
    """Построить график: входной сигнал и после сглаживания."""
    plt.figure(figsize=(10, 4))
    plt.plot(t, raw, "r-", lw=0.8, label="Входной сигнал")
    plt.plot(t, smoothed, "b-", lw=1.2, label="После EMA")
    plt.title("Датчик температуры: до и после сглаживания")
    plt.xlabel("Время, с")
    plt.ylabel("Значение")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()
    return path
