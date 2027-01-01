"""Table 1 of Lecture 7: the market's return and the change in the interest rate.

Estimates one OLS regression on the months from July 1954 to December 2025 (handout section "Interest Rates and Stock
Returns in the Data"): the market's monthly return, in percent, on the change during the month in the interest
rate on a one-month Treasury bill, in percentage points with the rate stated per year (code/french_data.py). The
t-statistic uses the heteroskedasticity-robust standard errors of White (1980) with the small-sample adjustment
labeled HC1, as in Lecture 2. They are computed here from their formula, so this script needs only numpy and pandas.

Data     data/french/F-F_Research_Data_Factors.csv
Output   output/table1_returns_and_rates.tex (the table the handout includes) and .csv
Run      python code/table1_returns_and_rates.py   (from the lecture folder)
"""
from pathlib import Path

import numpy as np
import pandas as pd

from french_data import monthly

LECTURE = Path(__file__).resolve().parent.parent


def ols_robust(y, x):
    """OLS of y on a constant and x. Returns the two estimates and their HC1 standard errors."""
    X = np.column_stack([np.ones(len(x)), x])              # a column of ones for the intercept, then x
    XtX_inv = np.linalg.inv(X.T @ X)
    estimates = XtX_inv @ X.T @ y                          # the OLS formula
    residuals = y - X @ estimates
    middle = X.T @ (X * residuals[:, None] ** 2)           # each month weighted by its own squared residual
    n, k = X.shape
    covariance = XtX_inv @ middle @ XtX_inv * n / (n - k)  # White (1980), with the HC1 adjustment n / (n - k)
    return estimates, np.sqrt(np.diag(covariance))


data = monthly()
estimates, standard_errors = ols_robust(data["market_return"].to_numpy(), data["rate_change"].to_numpy())
slope, t_statistic = estimates[1], estimates[1] / standard_errors[1]

table = pd.DataFrame([{"months": len(data), "intercept": estimates[0], "estimate": slope,
                       "standard_error": standard_errors[1], "t_statistic": t_statistic}])
(LECTURE / "output").mkdir(exist_ok=True)
table.to_csv(LECTURE / "output" / "table1_returns_and_rates.csv", index=False, float_format="%.3f")
with open(LECTURE / "output" / "table1_returns_and_rates.tex", "w") as tex:   # the table the handout includes
    tex.write("\\begin{tabular}{lcc}\n\\toprule\n")
    tex.write(" & Estimate & $t$-statistic \\\\\n\\midrule\n")
    tex.write(f"Change in the interest rate & ${slope:.2f}$ & ${t_statistic:.2f}$ \\\\\n")
    tex.write("\\bottomrule\n\\end{tabular}\n")
print(table.round(3).to_string(index=False))
