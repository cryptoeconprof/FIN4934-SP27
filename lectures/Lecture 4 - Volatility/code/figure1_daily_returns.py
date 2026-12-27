"""Figure 1 of Lecture 4: the daily return of the U.S. stock market, July 1926 to December 2025.

Plots the market's return on every trading day, in percent. The figure shows that the size of the daily swings
differs across periods, and that large swings come in runs, as do small ones (handout section "Stochastic
Volatility").
Also counts, for the periods the handout names, the share of days on which the market moved by more than 2% in
either direction.

Data     data/french/F-F_Research_Data_Factors_daily.csv
Output   output/daily_returns.pdf and output/figure1_daily_returns.csv (the shares of days quoted in the handout)
Run      python code/figure1_daily_returns.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from french_data import daily

LECTURE = Path(__file__).resolve().parent.parent
LARGE = 2.0                                                  # a "large" daily move, percent, in either direction
PERIODS = {"1930 to 1934": ("1930", "1934"), "2008 to 2009": ("2008", "2009"), "1950 to 1969": ("1950", "1969")}

market = daily()

fig, ax = plt.subplots(figsize=(6.5, 3.2))
ax.plot(market.index, market, color="black", linewidth=0.4)
ax.axhline(0, color="gray", linewidth=0.5)
ax.set_xlabel("Day")
ax.set_ylabel("Daily return (%)")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "daily_returns.pdf", metadata={"CreationDate": None})

rows = []
for name, (start, end) in PERIODS.items():
    part = market.loc[start:end]
    rows.append({"period": name, "days": len(part), "share of days with a move above 2% (%)":
                 round(100 * (part.abs() > LARGE).mean(), 1)})
shares = pd.DataFrame(rows)
shares.to_csv(LECTURE / "output" / "figure1_daily_returns.csv", index=False)
print(shares.to_string(index=False))
