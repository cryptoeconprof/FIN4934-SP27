"""Table 1 of Lecture 4: estimates of the GARCH model for the U.S. stock market's daily returns.

Estimates omega, alpha, and beta of the GARCH model (handout section "The GARCH Model") by maximum likelihood
(handout section "Maximum Likelihood") on the market's daily returns from July 1, 1926 to December 31, 2025, each
taken minus the sample's average daily return.

Data     data/french/F-F_Research_Data_Factors_daily.csv
Output   output/table1_garch_estimates.tex (the table the handout includes) and .csv
Run      python code/table1_garch_estimates.py   (from the lecture folder)
"""
from pathlib import Path

import pandas as pd

from volatility import fit

LECTURE = Path(__file__).resolve().parent.parent

parameters, r, variance = fit()
omega, alpha, beta = parameters["omega"], parameters["alpha"], parameters["beta"]
summary = pd.DataFrame([{"item": "omega", "value": omega}, {"item": "alpha", "value": alpha},
                        {"item": "beta", "value": beta}, {"item": "number of days", "value": len(r)}])
(LECTURE / "output").mkdir(exist_ok=True)
summary.to_csv(LECTURE / "output" / "table1_garch_estimates.csv", index=False, float_format="%.4f")
with open(LECTURE / "output" / "table1_garch_estimates.tex", "w") as tex:   # the table the handout includes
    tex.write("\\begin{tabular}{ccc}\n\\toprule\n")
    tex.write("$\\hat{\\omega}$ & $\\hat{\\alpha}$ & $\\hat{\\beta}$ \\\\\n\\midrule\n")
    tex.write(f"${omega:.4f}$ & ${alpha:.4f}$ & ${beta:.4f}$ \\\\\n")
    tex.write("\\bottomrule\n\\end{tabular}\n")
print(summary.to_string(index=False))
