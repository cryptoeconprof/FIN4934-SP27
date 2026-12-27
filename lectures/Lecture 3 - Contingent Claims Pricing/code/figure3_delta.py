"""Figure 3 of Lecture 3: delta, the slope of the Black-Scholes price with respect to the price of the underlying.

Left panel   the Black-Scholes price of Figure 2, with its slope drawn at three prices of the underlying: well
             below the strike (0.6 K), at the strike (K), and well above the strike (1.5 K). Each short line is
             the tangent to the price curve at that point, and its slope is the option's delta there.
Right panel  delta at every price of the underlying, with the same three points marked.
The figure uses no data: it draws the illustrative option of code/illustration.py (handout section "Risk Management").

Output   output/delta.pdf
Run      python code/figure3_delta.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from black_scholes import call_price, delta
from illustration import K, T, SIGMA, R, Q

LECTURE = Path(__file__).resolve().parent.parent
POINTS = np.array([0.6, 1.0, 1.5]) * K       # prices of the underlying at which the slope is drawn
HALF_WIDTH = 0.2 * K                         # half the length of each tangent line

prices = np.linspace(0.01 * K, 2 * K, 400)
fig, (left, right) = plt.subplots(1, 2, figsize=(9, 3.4))

left.plot(prices, call_price(prices, K, T, R, Q, SIGMA), color="black", linewidth=2)
for point in POINTS:
    price, slope = call_price(point, K, T, R, Q, SIGMA), delta(point, K, T, R, Q, SIGMA)
    around = np.array([point - HALF_WIDTH, point + HALF_WIDTH])
    left.plot(around, price + slope * (around - point), color="gray", linewidth=3, alpha=0.8)
    left.plot(point, price, "o", color="black", markersize=6)
left.set_yticks([0])
left.set_ylim(-0.05 * K, 1.1 * K)
left.set_ylabel("Black-Scholes price")
left.set_title("The slope of the price is delta", fontsize=10)

right.plot(prices, delta(prices, K, T, R, Q, SIGMA), color="black", linewidth=2)
right.plot(POINTS, delta(POINTS, K, T, R, Q, SIGMA), "o", color="black", markersize=6)
right.set_yticks([0, 0.5, 1])
right.set_ylim(-0.05, 1.05)
right.set_ylabel("Delta")
right.set_title("Delta at each price of the underlying", fontsize=10)

for ax in (left, right):
    ax.set_xticks([K])
    ax.set_xticklabels(["$K$"])
    ax.set_xlim(0, 2 * K)
    ax.set_xlabel("Price of the underlying")
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "delta.pdf", metadata={"CreationDate": None})
