"""Table 3 of Lecture 2: the CAPM regression for value stocks.

Value stocks: the value-weighted portfolio of the 30% of stocks with the highest ratio of book
value to market value (French's "Hi 30"). Estimates the CAPM regression of the handout (section "Estimating Alphas and Betas") on monthly data from July 1963 to December
2025 and reports the average excess return, beta, alpha, and the t-statistic of alpha, with the market's
average excess return for comparison. Standard
errors are heteroskedasticity-robust (White 1980, statsmodels HC1).

Data     data/french/Portfolios_Formed_on_BE-ME.csv (value-weighted returns)
         data/french/F-F_Research_Data_Factors.csv
Output   output/table3_value_capm.csv and output/table3_value_capm.tex (the table the handout includes)
Run      python code/table3_value_capm.py   (from the lecture folder)
"""
from pathlib import Path

import pandas as pd
import statsmodels.api as sm

from french_data import factors, read_monthly, START, END

OUTPUT = Path(__file__).resolve().parent.parent / "output"
PORTFOLIOS = {"Hi 30": "Value stocks"}

f = factors()
sorted_bm = read_monthly("Portfolios_Formed_on_BE-ME.csv", "Value Weight Returns -- Monthly")
sorted_bm = sorted_bm.loc[START:END]
market = sm.add_constant(f["Mkt-RF"])

rows = []
for column, name in PORTFOLIOS.items():
    excess = sorted_bm[column] - f["RF"]
    fit = sm.OLS(excess, market).fit(cov_type="HC1")  # HC1: heteroskedasticity-robust (White 1980)
    rows.append({"portfolio": name, "avg_excess": excess.mean(), "beta": fit.params["Mkt-RF"],
                 "alpha": fit.params["const"], "t_alpha": fit.tvalues["const"]})
rows.append({"portfolio": "Market", "avg_excess": f["Mkt-RF"].mean(), "beta": 1.0,
             "alpha": 0.0, "t_alpha": float("nan")})

table = pd.DataFrame(rows)
OUTPUT.mkdir(exist_ok=True)
table.to_csv(OUTPUT / "table3_value_capm.csv", index=False, float_format="%.3f")
with open(OUTPUT / "table3_value_capm.tex", "w") as tex:  # the table the handout includes
    tex.write("\\begin{tabular}{lcccc}\n\\toprule\n")
    tex.write("Portfolio & Average excess return & $\\hat{\\beta}_i$ & $\\hat{\\alpha}_i$ & $t$-statistic of $\\hat{\\alpha}_i$ \\\\\n\\midrule\n")
    for r in table.itertuples():
        if r.portfolio == "Market":
            tex.write(f"Market & ${r.avg_excess:.2f}$ & $1$ & & \\\\\n")
        else:
            tex.write(f"{r.portfolio} & ${r.avg_excess:.2f}$ & ${r.beta:.2f}$ & ${r.alpha:.2f}$ & ${r.t_alpha:.1f}$ \\\\\n")
    tex.write("\\bottomrule\n\\end{tabular}\n")
print(table.round(2).to_string(index=False))
