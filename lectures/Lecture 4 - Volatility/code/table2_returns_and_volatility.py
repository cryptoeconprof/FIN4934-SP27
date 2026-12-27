"""Table 2 of Lecture 4: the market's excess return and unanticipated volatility.

Estimates one OLS regression on the months from August 1926 to December 2025 (handout section "Volatility and
Returns"): the market's monthly excess return on the month's unanticipated volatility, which is the month's
volatility in the GARCH model minus its anticipated volatility (code/volatility.py). Both are in percent per month. The
t-statistic uses heteroskedasticity-robust standard errors (White 1980, statsmodels HC1), as in Lecture 2, with the
GARCH estimates taken as given.

Data     data/french/F-F_Research_Data_Factors_daily.csv (volatility)
         data/french/F-F_Research_Data_Factors.csv (monthly excess return)
Output   output/table2_returns_and_volatility.tex (the table the handout includes) and .csv
Run      python code/table2_returns_and_volatility.py   (from the lecture folder)
"""
from pathlib import Path

import pandas as pd
import statsmodels.api as sm

from french_data import monthly as excess_return
from volatility import monthly as volatility

LECTURE = Path(__file__).resolve().parent.parent

data = volatility()
data["excess_return"] = excess_return().loc[data.index]

fit = sm.OLS(data["excess_return"], sm.add_constant(data[["unanticipated"]])).fit(cov_type="HC1")
table = pd.DataFrame([{"months": int(fit.nobs), "estimate": fit.params["unanticipated"],
                       "t_statistic": fit.tvalues["unanticipated"]}])
(LECTURE / "output").mkdir(exist_ok=True)
table.to_csv(LECTURE / "output" / "table2_returns_and_volatility.csv", index=False, float_format="%.3f")
with open(LECTURE / "output" / "table2_returns_and_volatility.tex", "w") as tex:   # the table the handout includes
    tex.write("\\begin{tabular}{lcc}\n\\toprule\n")
    tex.write(" & Estimate & $t$-statistic \\\\\n\\midrule\n")
    tex.write(f"Unanticipated volatility & ${fit.params['unanticipated']:.2f}$ & ${fit.tvalues['unanticipated']:.1f}$ \\\\\n")
    tex.write("\\bottomrule\n\\end{tabular}\n")
print(table.round(3).to_string(index=False))
