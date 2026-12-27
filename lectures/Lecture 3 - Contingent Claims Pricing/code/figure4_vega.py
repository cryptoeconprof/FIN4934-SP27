"""Figure 4 of Lecture 3: vega, the slope of the Black-Scholes price with respect to volatility.

Left panel   the payoff and Black-Scholes price of Figure 2 (volatility 30%), together with the Black-Scholes
             price of the same option at a higher volatility (60%). The price is higher at the higher volatility
             at every price of the underlying.
Right panel  the Black-Scholes price against volatility, with the price of the underlying at 80% of the strike.
             The slope of this curve is the option's vega, and the slope changes along the curve.
The figure uses no data: it draws the illustrative option of code/illustration.py (handout section "Risk Management").

Output   output/vega.pdf
Run      python code/figure4_vega.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from black_scholes import call_price
from illustration import K, T, SIGMA, R, Q

LECTURE = Path(__file__).resolve().parent.parent
HIGHER_SIGMA = 0.60                          # the higher volatility of the left panel
PRICE_RIGHT = 0.8 * K                        # price of the underlying in the right panel

prices = np.linspace(0.01 * K, 2 * K, 400)
fig, (left, right) = plt.subplots(1, 2, figsize=(9, 3.4))

left.plot(prices, np.maximum(prices - K, 0), color="gray", linewidth=2, linestyle="--", label="Payoff at expiration")
left.plot(prices, call_price(prices, K, T, R, Q, SIGMA), color="black", linewidth=2, label="Price, lower volatility")
left.plot(prices, call_price(prices, K, T, R, Q, HIGHER_SIGMA), color="black", linewidth=2, linestyle=":",
          label="Price, higher volatility")
left.set_xticks([K])
left.set_xticklabels(["$K$"])
left.set_xlim(0, 2 * K)
left.set_ylim(-0.05 * K, 1.2 * K)
left.set_xlabel("Price of the underlying")
left.set_ylabel("Black-Scholes price")
left.legend(frameon=False, loc="upper left")
left.set_title("Higher volatility raises the price", fontsize=10)

sigmas = np.linspace(0.02, 1.00, 300)
right.plot(100 * sigmas, call_price(PRICE_RIGHT, K, T, R, Q, sigmas), color="black", linewidth=2)
right.set_xlim(0, 100)
right.set_ylim(0, None)
right.set_xlabel("Volatility (% per year)")
right.set_ylabel("Black-Scholes price")
right.set_title("The slope of the price is vega", fontsize=10)

for ax in (left, right):
    ax.set_yticks([0])
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "vega.pdf", metadata={"CreationDate": None})
