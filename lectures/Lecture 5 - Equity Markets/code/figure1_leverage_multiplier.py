"""Figure 1 of Lecture 5: the leverage multiplier against the debt-to-equity ratio.

Plots the leverage multiplier of the Black-Scholes-Merton model (handout section "Equity as a Call Option") for a
firm whose debt is due in two years and whose assets have a volatility of 17.5% per year, with a risk-free rate of 3%.
These are the inputs of Figure 1 of Engle and Siriwardane (2018), whose Black-Scholes-Merton line this figure
reproduces. The figure uses no data. It also writes the numbers that the handout quotes. They are the multiplier at
three debt-to-equity ratios and the factor exp(-r (T - t)) N(d2) that multiplies the ratio. The assets over equity and
delta, whose product is also the multiplier, are written beside them.

Output   output/leverage_multiplier.pdf and output/figure1_leverage_multiplier.csv
Run      python code/figure1_leverage_multiplier.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import norm

from leverage import assets_from_ratio, d1, leverage_multiplier

LECTURE = Path(__file__).resolve().parent.parent
SIGMA = 0.175  # volatility of the firm's assets, per year
R = 0.03       # risk-free rate, per year
T = 2.0        # time until the debt is due, in years
LARGEST = 40   # largest debt-to-equity ratio shown

ratios = np.linspace(0, LARGEST, 401)
multipliers = leverage_multiplier(ratios, SIGMA, R, T)

fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.plot(ratios, multipliers, color="black", linewidth=2)
ax.set_xlim(0, LARGEST)
ax.set_ylim(0, 8)
ax.set_xticks(range(0, LARGEST + 1, 10))
ax.set_xlabel("Debt-to-equity ratio")
ax.set_ylabel("Leverage multiplier")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "leverage_multiplier.pdf", metadata={"CreationDate": None})

quoted = pd.DataFrame([{"debt-to-equity ratio": ratio, "leverage multiplier": leverage_multiplier(ratio, SIGMA, R, T)[0]}
                       for ratio in (0, 1, 10)])
indebted = quoted["debt-to-equity ratio"] > 0
assets = assets_from_ratio(quoted.loc[indebted, "debt-to-equity ratio"].to_numpy(dtype=float), SIGMA, R, T)
quoted.loc[indebted, "assets over equity"] = assets * quoted.loc[indebted, "debt-to-equity ratio"]
quoted.loc[indebted, "delta"] = norm.cdf(d1(assets, SIGMA, R, T))
quoted.loc[indebted, "factor"] = np.exp(-R * T) * norm.cdf(d1(assets, SIGMA, R, T) - SIGMA * np.sqrt(T))
quoted.to_csv(LECTURE / "output" / "figure1_leverage_multiplier.csv", index=False, float_format="%.4f")
print(quoted.round(4).to_string(index=False))
