import os

import soundfile as sf
import numpy as np
import matplotlib.pyplot as plt


def read_audio(filename: str):
    try:
        data, samplerate = sf.read(filename)
    except FileNotFoundError:
        raise FileNotFoundError("File not found: ", filename)
    return data, samplerate


def increase_amplitude(input: str, output: str, gain: float) -> None:
    """
    Увеличивает амплитуду заданного файла на gain, результат сохраняет в новый файл.
    В случае, когда амплитуда превышает 1, выводит предупреждение на экран.
    """
    data, samplerate = read_audio(input)
    new_data = data + gain
    file_size = os.path.getsize(input)
    print("File size: " + str(file_size) + " bytes")

    if np.max(np.abs(new_data)) > 1.0:
        print("Possible clipping")
    sf.write(output, new_data, samplerate)


def visualize(filename: str, max_duration: int = 10) -> None:
    """
    Выводит график зависимости амплитуды от времени.
    """
    data, samplerate = read_audio(filename)

    max_samples = min(len(data), int(max_duration * samplerate))
    time_axis = np.arange(max_samples) / max_samples

    plt.figure(figsize=(12, 6))
    plt.plot(time_axis, data[:max_samples], "b-", linewidth=0.5, alpha=0.8)
    plt.axhline(y=0, color="r", linestyle="-", alpha=0.3, linewidth=1)
    plt.xlabel("Time (seconds)")
    plt.ylabel("Amplitude")
    plt.title("Amplitude in " + filename)
    plt.grid(True, alpha=0.3)

    max_amp = np.max(np.abs(data[:max_samples]))
    plt.ylim(-max_amp * 1.1, max_amp * 1.1)

    plt.tight_layout()
    plt.show()
