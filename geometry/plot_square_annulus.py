"""Plot the independently recounted 452-point window used in the preprint."""
from fractions import Fraction
from pathlib import Path
from math import sqrt

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from annulus_dp import optimize_annulus
from unrestricted_square_search import count_squares, select_window


def draw():
    center = (Fraction(5, 16), Fraction(3, 8))
    core, ring, _ = select_window(center, 145, 3, 452)
    count, selected = optimize_annulus(center, core, ring, required_size=4)[4]
    assert (len(core), len(ring), len(selected), count) == (448, 18, 4, 18454)
    assert count_squares(core | selected) == count
    fig, ax = plt.subplots(figsize=(6, 5.55), layout="constrained")
    for r2 in [142, 148]:
        ax.add_patch(Circle(tuple(map(float, center)), sqrt(r2), facecolor="none",
                            edgecolor="#b1b5bb", linewidth=.75, zorder=0))
    colors = ["#687884", "#164c81", "#bd572a"]
    groups = [core, selected, ring-selected]
    labels = ["448 fixed sites", "4 selected boundary sites", "14 omitted boundary sites"]
    for i, (group, label) in enumerate(zip(groups, labels)):
        x, y = zip(*sorted(group))
        ax.scatter(x, y, s=[8, 43, 30][i], marker=["o", "D", "o"][i],
                   facecolors=colors[i] if i != 2 else "none", edgecolors=colors[i],
                   linewidths=.85, label=label, zorder=i+1)
    ax.set_aspect("equal")
    ax.set_xlabel("Horizontal lattice coordinate")
    ax.set_ylabel("Vertical lattice coordinate")
    ax.spines[["right", "top"]].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(.5, -.12), frameon=False, ncol=2,
              fontsize=9, columnspacing=1.3)
    fig.savefig(Path(__file__).with_name("square-annulus-dp.png"), dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    draw()
