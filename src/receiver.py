from collections import deque
import numpy as np


class Receiver:
    """Блок приёма данных от датчика + буфер."""

    def __init__(self, buffer_size=256):
        self.buffer = deque(maxlen=buffer_size)

    def read(self, data):
        self.buffer.extend(data)
        return np.array(data)

    def get_buffer(self):
        return np.array(self.buffer)


class Sampler:
    """Блок дискретизации: прореживание потока."""

    def __init__(self, source_fs=50.0, target_fs=25.0):
        self.step = max(1, int(round(source_fs / target_fs)))

    def downsample(self, x):
        return x[:: self.step]
