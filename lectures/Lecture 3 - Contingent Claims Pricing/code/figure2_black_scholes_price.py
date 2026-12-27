"""Figure 2 of Lecture 3: the Black-Scholes price of a call option, added to the payoff diagram of Figure 1.

Plots the Black-Scholes formula (handout section "The Black-Scholes Model") against the price of the
underlying, on top of the option's payoff at expiration. The option's price resembles the payoff without
being equal to it. The figure uses no data: it draws the illustrative option of code/illustration.py, and K
marks the strike on the horizontal axis.

Output   output/black_scholes_price.pdf
Run      python code/figure2_black_scholes_price.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from black_scholes import call_price
from illustration import K, T, SIGMA, R, Q

LECTURE = Path(__file__).resolve().parent.parent

prices = np.linspace(0.01 * K, 2 * K, 400)   # price of the underlying
payoff = np.maximum(prices - K, 0)           # the payoff of Figure 1

fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(prices, payoff, color="gray", linewidth=2, linestyle="--", label="Payoff at expiration")
ax.plot(prices, call_price(prices, K, T, R, Q, SIGMA), color="black", linewidth=2,
        label="Black-Scholes price before expiration")
ax.set_xticks([K])
ax.set_xticklabels(["$K$"])
ax.set_yticks([0])
ax.set_xlim(0, 2 * K)
ax.set_ylim(-0.05 * K, 1.1 * K)
ax.set_xlabel("Price of the underlying")
ax.legend(frameon=False, loc="upper left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "black_scholes_price.pdf", metadata={"CreationDate": None})
