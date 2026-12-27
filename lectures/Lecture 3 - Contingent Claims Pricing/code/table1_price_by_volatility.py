"""Table 1 of Lecture 3: the Black-Scholes price of one call option at several volatilities.

The option has a strike of $100, and the underlying's price is also $100. Its other inputs are those of the
illustrative option in code/illustration.py (one year to expiration, a risk-free rate of 5%, no dividends).
The table gives the Black-Scholes price at volatilities of 10%, 20%, 30%, and 40%. Read from left to right,
it shows that a higher volatility gives a higher price. Read in reverse, it shows how a price reveals a
volatility, which is the idea behind implied volatility (handout section "Implied Volatility"). The table
uses no data.

Output   output/table1_price_by_volatility.tex (the table the handout includes) and .csv
Run      python code/table1_price_by_volatility.py   (from the lecture folder)
"""
from pathlib import Path

import pandas as pd

from black_scholes import call_price
from illustration import T, R, Q

LECTURE = Path(__file__).resolve().parent.parent
STRIKE = 100.0                          # strike, in dollars
UNDERLYING = 100.0                      # price of the underlying, in dollars
VOLATILITIES = [0.10, 0.20, 0.30, 0.40]

table = pd.DataFrame({"volatility": VOLATILITIES,
                      "price": [call_price(UNDERLYING, STRIKE, T, R, Q, sigma) for sigma in VOLATILITIES]})
(LECTURE / "output").mkdir(exist_ok=True)
table.to_csv(LECTURE / "output" / "table1_price_by_volatility.csv", index=False, float_format="%.4f")
with open(LECTURE / "output" / "table1_price_by_volatility.tex", "w") as tex:   # the table the handout includes
    tex.write("\\begin{tabular}{l" + "c" * len(VOLATILITIES) + "}\n\\toprule\n")
    tex.write("Volatility & " + " & ".join(f"{100 * v:.0f}\\%" for v in table["volatility"]) + " \\\\\n")
    tex.write("Black-Scholes price & " + " & ".join(f"\\${p:.2f}" for p in table["price"]) + " \\\\\n")
    tex.write("\\bottomrule\n\\end{tabular}\n")
print(table.round(2).to_string(index=False))
