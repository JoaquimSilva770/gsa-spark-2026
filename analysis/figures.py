"""Regenerate the two plots in the forecast and knight write-ups."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from analysis.day08_forecast import revised_run
from analysis.day14_knight import expected_times


FIGURES = Path(__file__).resolve().parents[1] / "figures"


def forecast_chart():
    estimates = revised_run()
    low, middle, high = np.array([
        np.quantile(values, [.1, .5, .9]) for values in estimates.values()
    ]).T
    y = np.arange(len(middle))
    fig, ax = plt.subplots(figsize=(9, 4.4), layout="constrained")
    ax.set_xlim(6, 16.4)
    ax.set_ylim(len(y) - .4, -1.05)
    ax.set_yticks(y, [f"{fraction:.0%}" for fraction in estimates])
    ax.set_xticks(np.arange(6, 17))
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#e2e8e8")
    ax.axvline(6.88, color="#bd4319", linewidth=1.6)
    ax.text(6.98, -.68, "Actual 6.88", color="#a43914", weight="bold")
    ax.axvline(13, color="#254057", linestyle="--", linewidth=1.4)
    ax.text(12.88, -.68, "My entry 13", color="#254057", ha="right", weight="bold")
    for row, (left, median, right) in enumerate(zip(low, middle, high)):
        color = "#006c60" if row == 1 else "#335c79"
        ax.plot([left, right], [row, row], color=color, lw=4, solid_capstyle="round")
        ax.scatter(median, row, s=90, c=color, edgecolor="white", zorder=3)
        ax.text(median, row - .21, f"{median:.2f}", ha="center", color=color, weight="bold",
                bbox={"facecolor": "white", "pad": .6, "edgecolor": "none"})
    ax.set_title("Two-thirds of the average guess", loc="left", fontsize=15, pad=12, weight="bold")
    ax.set_xlabel("Simulated target   /   dot: median, line: 10th to 90th percentile", labelpad=10)
    ax.set_ylabel("Low guesses within the assisted group", labelpad=12)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    fig.savefig(FIGURES / "day08.png", dpi=165)
    plt.close(fig)


def knight_chart():
    times = expected_times()
    rows = np.array([[times[x, y] for x in range(1, 9)] for y in range(1, 9)])
    fig, ax = plt.subplots(figsize=(6, 6), layout="constrained")
    # Keep the absorbing square separate so that differences elsewhere are visible.
    palette = plt.get_cmap("YlGnBu").copy()
    palette.set_bad("#d7efe5")
    image = ax.imshow(np.ma.masked_equal(rows, 0), origin="lower", cmap=palette)
    for (row, column), value in np.ndenumerate(rows):
        color = "#182634" if image.norm(value) < .57 else "white"
        label = f"{value:.1f}" if value else "0"
        ax.text(column, row, label, color=color, ha="center", va="center", fontsize=10)
    ax.set_xticks(range(8), list("abcdefgh"))
    ax.set_yticks(range(8), range(1, 9))
    ax.tick_params(length=0, pad=6)
    ax.spines[:].set_visible(False)
    ax.set_title("Expected moves to reach h8", fontsize=15, loc="left", weight="bold", pad=12)
    fig.savefig(FIGURES / "day14.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    FIGURES.mkdir(exist_ok=True)
    forecast_chart()
    knight_chart()
