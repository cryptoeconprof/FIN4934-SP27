"""Figure 1 of Lecture 6: the risk premium on a corporate bond in Merton's model, against the leverage ratio.

Plots the handout's boxed equation for the risk premium (section "The Risk Premium in Merton's Model") for two volatilities of
the firm's assets. The bond is due in ten years, the risk-free rate is 8% per year, and the expected return on the assets is
13% per year. The figure uses no data. The script goes through values of the face value D; each gives one leverage ratio and
one risk premium.

Output   output/merton_premium.pdf and output/figure1_merton_premium.csv
Run      python code/figure1_merton_premium.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from merton import bond_price, risk_premium

LECTURE = Path(__file__).resolve().parent.parent
ASSET_RETURN = 0.13                     # expected return on the firm's assets, per year
VOLATILITIES = {0.30: "--", 0.20: "-"}  # volatility of the firm's assets, per year, and its line style
LARGEST = 80                            # largest leverage ratio shown, in percent

face_value = np.geomspace(0.001, 100, 20000)  # D relative to the value of the assets
points = np.array([13, 43, 66])  # average leverage ratios of Aaa, Baa, and B firms, as rounded in the handout
values = pd.DataFrame({"leverage_ratio": points})

fig, ax = plt.subplots(figsize=(4.8, 2.5))
for volatility, style in VOLATILITIES.items():
    leverage = 100 * bond_price(face_value, volatility)
    premium = 100 * risk_premium(face_value, volatility, ASSET_RETURN)
    ax.plot(leverage, premium, style, color="black", linewidth=2, label=f"Volatility of the assets: {volatility:.0%}")
    values[f"risk_premium_volatility_{volatility:.0%}"] = np.interp(points, leverage, premium)
ax.set_xlim(0, LARGEST)
ax.set_ylim(0, 3.2)
ax.set_xlabel("Leverage ratio (%)")
ax.set_ylabel("Risk premium on the bond\n(% per year)")
ax.legend(frameon=False, loc="upper left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "merton_premium.pdf", metadata={"CreationDate": None})

values.to_csv(LECTURE / "output" / "figure1_merton_premium.csv", index=False, float_format="%.4f")
print(values.round(4).to_string(index=False))
