"""Tables 1 and 2 of Lecture 2: CAPM regressions for the 12 industry portfolios.

For each industry i, estimates by OLS the CAPM regression of the handout (section "Estimating Alphas and Betas"),
    R_i - R_f = alpha_i + beta_i * (R_m - R_f) + error,
on monthly data from July 1963 to December 2025. Table 1 reports beta_i and alpha_i. Table 2
reports the t-statistic of alpha_i (handout section "Standard Errors and t-Statistics"), with the heteroskedasticity-robust standard errors
of White (1980) (statsmodels HC1), which remain valid when the conditional variance of the error varies.

Data     data/french/12_Industry_Portfolios.csv (value-weighted returns)
         data/french/F-F_Research_Data_Factors.csv (market excess return, Treasury bill rate)
Output   output/tables1_2_industry_capm.csv, output/table1_industry_capm.tex, and
         output/table2_industry_tstats.tex (the tables that the handout includes)
Run      python code/tables1_2_industry_capm.py   (from the lecture folder)
"""
from pathlib import Path

import pandas as pd
import statsmodels.api as sm

from french_data import factors, read_monthly, START, END

OUTPUT = Path(__file__).resolve().parent.parent / "output"
NAMES = {"NoDur": "Consumer nondurables", "Durbl": "Consumer durables", "Manuf": "Manufacturing",
         "Enrgy": "Energy", "Chems": "Chemicals", "BusEq": "Business equipment",
         "Telcm": "Telecommunications", "Utils": "Utilities", "Shops": "Retail and wholesale",
         "Hlth": "Health care", "Money": "Finance", "Other": "Other"}

f = factors()
industries = read_monthly("12_Industry_Portfolios.csv", "Average Value Weighted Returns -- Monthly")
industries = industries.loc[START:END]
market = sm.add_constant(f["Mkt-RF"])          # constant (for alpha) and market excess return

rows = []
for code, name in NAMES.items():
    excess = industries[code] - f["RF"]         # industry excess return, % per month
    fit = sm.OLS(excess, market).fit(cov_type="HC1")  # HC1: heteroskedasticity-robust (White 1980)
    rows.append({"industry": name, "beta": fit.params["Mkt-RF"], "alpha": fit.params["const"],
                 "t_alpha": fit.tvalues["const"], "avg_excess": excess.mean()})

table = pd.DataFrame(rows).sort_values("beta").reset_index(drop=True)
OUTPUT.mkdir(exist_ok=True)
table.to_csv(OUTPUT / "tables1_2_industry_capm.csv", index=False, float_format="%.3f")

# Table 1 for the handout: beta and alpha by industry.
with open(OUTPUT / "table1_industry_capm.tex", "w") as tex:
    tex.write("\\begin{tabular}{lcc}\n\\toprule\n")
    tex.write("Industry & $\\hat{\\beta}_i$ & $\\hat{\\alpha}_i$ (\\% per month) \\\\\n\\midrule\n")
    for r in table.itertuples():
        tex.write(f"{r.industry} & ${r.beta:.2f}$ & ${r.alpha:.2f}$ \\\\\n")
    tex.write("\\bottomrule\n\\end{tabular}\n")

# Table 2 for the handout: t-statistic of each alpha, same industry order as Table 1.
with open(OUTPUT / "table2_industry_tstats.tex", "w") as tex:
    tex.write("\\begin{tabular}{lc}\n\\toprule\n")
    tex.write("Industry & $t$-statistic of $\\hat{\\alpha}_i$ \\\\\n\\midrule\n")
    for r in table.itertuples():
        tex.write(f"{r.industry} & ${r.t_alpha:.1f}$ \\\\\n")
    tex.write("\\bottomrule\n\\end{tabular}\n")

print(f"Sample: {len(f)} months, {f.index[0]} to {f.index[-1]}")
print(table.round(2).to_string(index=False))
