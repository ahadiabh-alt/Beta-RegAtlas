"""Render the README comparison from the archived expression differences."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def main():
    means = pd.read_csv(ROOT / "data/Means.csv", index_col=0)
    values = means.loc[["S1", "S2", "D32", "D39"]]
    ink, blue, teal, rust = "#122e45", "#265795", "#00776d", "#b04424"
    fig = plt.figure(figsize=(10, 4.35), facecolor="#f6f9fb")
    ax = fig.add_axes([0.20, 0.188, 0.765, 0.58], facecolor="none")
    fig.text(.035, .881, "How much does INS contribute to the panel mean?",
             color=ink, size=19, weight="bold")
    ax.set(xlim=(-.05, .153), ylim=(-.5, 3.5))
    ax.set_xticks([-.05, 0, .05, .10, .15])
    ax.set_yticks([3, 2, 1, 0], ["Islet S1", "Islet S2", "Day 32", "Day 39"])
    ax.tick_params(length=0, pad=8, labelsize=12, colors=ink)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.grid(axis="x", color="#dbe4ea", linewidth=.8)
    ax.axvline(0, color="#8297a5", linewidth=1)
    ax.axhline(1.5, color="#c4d4df", lw=1)
    for y, (_, row) in zip(range(3, -1, -1), values.iterrows()):
        ax.plot([row["Without INS"], row["All genes"]], [y, y],
                color="#a6bccb", linewidth=2, zorder=2)
    for col, colour, mark, label in [
        ("All genes", blue, "o", "Mean · 35 genes"),
        ("Without INS", teal, "s", "Mean · without INS"),
        ("Median", rust, "D", "Median · without INS"),
    ]:
        ax.scatter(values[col], [3, 2, 1, 0], color=colour, marker=mark,
                   label=label, s=89, zorder=3, edgecolor="white", linewidth=.9)
    ax.legend(loc="lower left", bbox_to_anchor=(-.224, .99), ncol=3,
              frameon=False, handletextpad=.15, labelcolor=ink, fontsize=12)
    fig.text(.58, .041, "β-like minus EC-like expression (log units)",
             color=ink, ha="center", size=12)
    fig.savefig(ROOT / "docs/overview.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
