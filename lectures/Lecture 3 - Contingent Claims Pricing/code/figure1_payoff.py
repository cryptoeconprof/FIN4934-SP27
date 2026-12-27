"""Figure 1 of Lecture 3: the payoff of a call option at expiration (handout section "Call Options").

Plots the payoff against the price of the underlying at expiration, for a call option with strike K. The
payoff is zero when the underlying's price is at or below the strike and rises one-for-one with the
underlying's price above the strike. The figure uses no data: K marks the strike on the horizontal axis.

Output   output/payoff.pdf
Run      python code/figure1_payoff.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

LECTURE = Path(__file__).resolve().parent.parent
K = 1.0                                   # the strike; only its position on the axis matters

prices = np.linspace(0, 2 * K, 201)       # price of the underlying at expiration
payoff = np.maximum(prices - K, 0)        # S_T - K above the strike, zero otherwise

fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(prices, payoff, color="black", linewidth=2)
ax.set_xticks([K])
ax.set_xticklabels(["$K$"])
ax.set_yticks([0])
ax.set_xlim(0, 2 * K)
ax.set_ylim(-0.05 * K, 1.05 * K)
ax.set_xlabel("Price of the underlying at expiration, $S_T$")
ax.set_ylabel("Payoff of the call option")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "payoff.pdf", metadata={"CreationDate": None})
