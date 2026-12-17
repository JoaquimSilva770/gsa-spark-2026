"""Plot one channel of a 16-bit PCM WAV file supplied on the command line."""

import argparse
from pathlib import Path
import wave

import matplotlib.pyplot as plt
import numpy as np


def spectrum(path):
    with wave.open(str(path), "rb") as audio:
        if audio.getsampwidth() != 2:
            raise ValueError("Expected 16-bit PCM samples")
        rate = audio.getframerate()
        samples = np.frombuffer(audio.readframes(audio.getnframes()), dtype="<i2")
        channel = samples.reshape(-1, audio.getnchannels())[:, 0]

    window, hop = 2048, 128
    frames = np.lib.stride_tricks.sliding_window_view(channel, window)[::hop]
    frequencies = np.fft.rfftfreq(window, 1 / rate)
    magnitudes = np.abs(np.fft.rfft(frames * np.hanning(window)))
    seconds = (np.arange(len(frames)) * hop + window / 2) / rate
    decibels = 20 * np.log10(np.maximum(magnitudes / max(1, magnitudes.max()), 1e-6))
    return seconds, frequencies, decibels


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wav", type=Path)
    args = parser.parse_args()
    times, hz, db = spectrum(args.wav)
    band = hz <= 7000
    fig, ax = plt.subplots(figsize=(10, 3.4), layout="constrained")
    ax.pcolormesh(times, hz[band] / 1000, db[:, band].T, cmap="magma",
                  vmin=-55, vmax=0, shading="nearest")
    ax.set(xlabel="Time (seconds)", ylabel="Frequency (kHz)")
    out = Path(__file__).resolve().parents[1] / "figures"
    out.mkdir(exist_ok=True)
    fig.savefig(out / "day05.png", dpi=150)
