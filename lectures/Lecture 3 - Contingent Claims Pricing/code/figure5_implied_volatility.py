"""Figure 5 of Lecture 3: implied volatility across strikes for S&P 500 index call options.

For each call option in the sample, finds the volatility at which the Black-Scholes price equals the option's
closing price on December 1, 2026. This is the option's implied volatility (handout section "Implied
Volatility"). The figure plots it against the strike. The inputs other than the strike and the price are the
same for every option (see code/inputs.py).

Sample   call options on the S&P 500 index expiring September 17, 2027 that traded on December 1, 2026, with
         strikes between 80% and 145% of the index level. Calls with strikes below 80% are excluded: their
         prices consist almost entirely of what they would pay if exercised immediately, so small errors in
         those prices move their implied volatilities a lot.

Data     data/yahoo/spx_options_20261201_exp20270917.csv (created by code/get_data.py; not in the repository)
         data/fred/DGS1.csv
Output   output/implied_volatility.pdf and output/figure5_implied_volatility.csv (summary numbers only)
Run      python code/figure5_implied_volatility.py   (from the lecture folder, after python code/get_data.py)
"""
import matplotlib.pyplot as plt
import pandas as pd

from black_scholes import implied_volatility
from inputs import LECTURE, S, T, r, q, options

LOWEST, HIGHEST = 0.80, 1.45     # strike range, as a share of the index level

calls = options[(options["type"] == "call") & (options["Volume"] > 0)]
calls = calls[(calls["strike"] >= LOWEST * S) & (calls["strike"] <= HIGHEST * S)].copy()
calls["implied_volatility"] = [implied_volatility(price, S, K, T, r, q)
                               for price, K in zip(calls["Close"], calls["strike"])]

fig, ax = plt.subplots(figsize=(6.5, 4))
ax.plot(calls["strike"], 100 * calls["implied_volatility"], "o", color="black", markersize=4)
ax.axvline(S, color="gray", linestyle="--", linewidth=1)
ax.annotate(f"Index level {S:,.0f}", xy=(S, ax.get_ylim()[1]), xytext=(5, -12),
            textcoords="offset points", color="gray", fontsize=9)
ax.set_xlabel("Strike (index points)")
ax.set_ylabel("Implied volatility (% per year)")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "implied_volatility.pdf", metadata={"CreationDate": None})

# Summary numbers that the handout's section "Implied Volatility" reports. The full list of implied volatilities
# is not written to a file: together with the public inputs it would reveal Yahoo's prices, which may not be posted.
highest, lowest = calls["implied_volatility"].idxmax(), calls["implied_volatility"].idxmin()
nearest = (calls["strike"] - S).abs().idxmin()
summary = pd.DataFrame(
    [{"item": "number of calls", "strike": "", "value": len(calls)}]
    + [{"item": name, "strike": calls.loc[i, "strike"], "value": round(100 * calls.loc[i, "implied_volatility"], 1)}
       for name, i in [("highest implied volatility (%)", highest), ("lowest implied volatility (%)", lowest),
                       ("implied volatility at the strike nearest the index level (%)", nearest),
                       ("implied volatility at the highest strike (%)", calls["strike"].idxmax())]])
summary.to_csv(LECTURE / "output" / "figure5_implied_volatility.csv", index=False)
print(f"S = {S:.2f}, T = {T:.4f} years, r = {r:.4f}, q = {q:.4f}")
print(summary.to_string(index=False))
