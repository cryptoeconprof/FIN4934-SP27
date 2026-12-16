"""Figure 1 of Lecture 1: how the share of heads is distributed for 10, 100, and 1,000 flips.

What it shows
    For a coin with probability of heads p = 0.6, the share of heads in N flips (the estimator
    p_hat_N of Equation (3)) can take the values 0/N, 1/N, ..., N/N. This script computes the exact
    probability of each value and plots one panel per N. As N grows, the probabilities pile up
    around 0.6, which is what consistency (Equation (1)) means.

Inputs   none (the probabilities are computed, not estimated from data)
Output   output/coin_sampling.pdf
Run      python code/figure1_coin_sampling.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # draw to a file, no window needed
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import binom

# --- Settings -------------------------------------------------------------------------------
P = 0.6                  # true probability of heads
SAMPLE_SIZES = [10, 100, 1000]
OUTPUT = Path(__file__).resolve().parent.parent / "output" / "coin_sampling.pdf"

# --- Plot -----------------------------------------------------------------------------------
fig, axes = plt.subplots(1, len(SAMPLE_SIZES), figsize=(6.5, 2.4), sharex=True)
for ax, n in zip(axes, SAMPLE_SIZES):
    heads = np.arange(n + 1)               # possible numbers of heads: 0, 1, ..., n
    prob = binom.pmf(heads, n, P)          # exact probability of each number of heads
    share = heads / n                      # the corresponding estimate p_hat_N
    ax.vlines(share, 0, prob, color="tab:blue", lw=max(0.6, 6 / np.sqrt(n)))
    ax.axvline(P, color="black", ls="--", lw=0.9)   # the true value
    ax.set_title(f"$N = {n:,}$", fontsize=9)
    ax.set_xlim(0, 1)
    ax.set_ylim(bottom=0)
    ax.set_xlabel(r"Estimate $\hat{p}_N$", fontsize=8)
    ax.tick_params(labelsize=7)
axes[0].set_ylabel("Probability", fontsize=8)

fig.tight_layout()
OUTPUT.parent.mkdir(exist_ok=True)
fig.savefig(OUTPUT, metadata={"CreationDate": None})  # no timestamp, so reruns give identical files
print(f"Wrote {OUTPUT}")
