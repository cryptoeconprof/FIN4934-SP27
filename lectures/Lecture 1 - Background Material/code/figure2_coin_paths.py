"""Figure 2 of Lecture 1: the share of heads settles on p as flips accumulate.

What it shows
    Simulates 20 separate data sets, each of 2,000 flips of a coin with p = 0.6. For each data
    set it tracks the estimate p_hat_N (the share of heads so far) after every flip. Early on the
    estimates differ widely. As N grows, every path settles on 0.6.

Inputs   none (the flips are simulated; the random seed makes the figure reproducible)
Output   output/coin_paths.pdf
Run      python code/figure2_coin_paths.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# --- Settings -------------------------------------------------------------------------------
P = 0.6               # true probability of heads
N_FLIPS = 2000        # flips per data set
N_DATASETS = 20       # number of simulated data sets
SEED = 2027           # fixed seed, so every run draws the same flips
OUTPUT = Path(__file__).resolve().parent.parent / "output" / "coin_paths.pdf"

# --- Simulate and plot ----------------------------------------------------------------------
rng = np.random.default_rng(SEED)
n = np.arange(1, N_FLIPS + 1)                       # 1, 2, ..., N_FLIPS

fig, ax = plt.subplots(figsize=(6.5, 2.8))
for _ in range(N_DATASETS):
    heads = rng.random(N_FLIPS) < P                 # True = heads, with probability P
    estimate = np.cumsum(heads) / n                 # share of heads after each flip
    ax.plot(n, estimate, lw=0.8, color="tab:blue", alpha=0.45)
ax.axhline(P, color="black", ls="--", lw=1, label=r"True $p = 0.6$")
ax.set_xscale("log")                                # spreads out the early flips
ax.set_ylim(0, 1)
ax.set_xlabel(r"Number of flips $N$ (log scale)")
ax.set_ylabel(r"Estimate $\hat{p}_N$")
ax.legend(frameon=False, fontsize=8, loc="lower right")

fig.tight_layout()
OUTPUT.parent.mkdir(exist_ok=True)
fig.savefig(OUTPUT, metadata={"CreationDate": None})  # no timestamp, so reruns give identical files
print(f"Wrote {OUTPUT}")
