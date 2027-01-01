"""Table 2 of Lecture 8: output and bank failures, 1921 to 1941, after Bernanke (1983).

Redoes Equation (3) of Table 2 in Bernanke (1983) from public data (handout section "Bank Failures and Output"), in two
steps:

1. The unanticipated growth of the money supply in a month is the residual from an OLS regression of the growth of the
   money supply on a constant and the four previous months' growth in output, in prices, and in the money supply. This
   regression uses every month from 1919 to 1941 for which the data exist.
2. The growth of output, minus its average, is regressed by OLS on its own two previous values, on unanticipated money
   growth in the month and the three previous months, and on the changes in the deposits of failed banks and in the debts
   of failed firms, in the month and the month before.

The deposits of March 1933, when the government closed every bank for several days, are those of the banks that had not
been allowed to reopen by the end of June. As in Bernanke (1983, p. 270), they are counted at 15% of their value
(code/interwar.py).

The two steps are then repeated with Bernanke's own values of industrial production (his Table 1, July 1929 to March 1933)
in place of FRED's. The growth of output from August 1929 to March 1933 is computed within his values, and every other
month and every other series stay the same. The handout quotes the two estimates for the deposits of failed banks.

Growth is 100 times the change in the logarithm, so it is in percent. The t-statistics of our estimates are the
estimates divided by the heteroskedasticity-robust standard errors of White (1980) with the small-sample adjustment HC1, as in
Lecture 2. Those of Bernanke (1983) are as printed in his table.

Data     data/fred/ (not stored here; see data/README.md) and data/failing-banks/, both read by code/interwar.py;
         data/bernanke-1983/table_2_equation_3.csv and table_1_industrial_production.csv
Output   output/table2_bank_failures.tex (the table the handout includes: the estimates for the deposits of failed banks,
         ours and Bernanke's) and .csv (our estimates of all ten parameters), and
         output/table2_bernanke_production.csv (the same ten with Bernanke's values of industrial production)
Run      python code/table2_bank_failures.py   (from the lecture folder)
"""
from pathlib import Path

import numpy as np
import pandas as pd

from interwar import monthly

LECTURE = Path(__file__).resolve().parent.parent


def ols(y, X):
    """OLS of y on the columns of X. Returns the estimates, the t-statistics, and the residuals."""
    data = pd.concat([y.rename("outcome"), X], axis=1).dropna()
    y, X = data["outcome"], data.drop(columns="outcome")
    inverse = np.linalg.inv(X.T.to_numpy() @ X.to_numpy())
    estimates = inverse @ X.T.to_numpy() @ y.to_numpy()
    residuals = y - X.to_numpy() @ estimates
    scores = X.to_numpy() * residuals.to_numpy()[:, None]
    covariance = len(y) / (len(y) - X.shape[1]) * inverse @ (scores.T @ scores) @ inverse   # HC1
    t_statistics = estimates / np.sqrt(np.diag(covariance))
    return pd.DataFrame({"estimate": estimates, "t_statistic": t_statistics}, index=X.columns), residuals


def output_regression(data, growth):
    """Both steps, for one set of growth rates. Returns the estimates with their t-statistics, and the residuals."""
    # Step 1: unanticipated money growth.
    past = pd.concat({f"{name}_{k}": growth[name].shift(k) for name in growth for k in range(1, 5)}, axis=1)
    _, money_shock = ols(growth["money"], past.assign(constant=1.0))
    money_shock = money_shock.reindex(data.index)

    # Step 2: output on unanticipated money growth and failures.
    output = growth["production"] - growth["production"].mean()
    X = pd.DataFrame({"output_1": output.shift(1), "output_2": output.shift(2),
                      **{f"money_{k}": money_shock.shift(k) for k in range(4)},
                      "banks_0": data["d_banks"], "banks_1": data["d_banks"].shift(1),
                      "businesses_0": data["d_businesses"], "businesses_1": data["d_businesses"].shift(1)})
    return ols(output, X)


data = monthly()
growth = 100 * np.log(data[["production", "money", "prices"]]).diff()
result, residuals = output_regression(data, growth)
print(f"{len(residuals)} months, {residuals.index[0]} to {residuals.index[-1]}")

# The same regression with the industrial production that Bernanke prints for July 1929 to March 1933.
printed = pd.read_csv(LECTURE / "data" / "bernanke-1983" / "table_1_industrial_production.csv", index_col="month")
printed.index = pd.PeriodIndex(printed.index, freq="M")
printed_growth = (100 * np.log(printed["industrial_production"])).diff().dropna()
growth_his = growth.copy()
growth_his.loc[printed_growth.index, "production"] = printed_growth
result_his, _ = output_regression(data, growth_his)

# Bernanke measures growth as a fraction and failures in millions of dollars. Here growth is in percent and failures
# are in hundreds of millions, so his estimates for failures are multiplied by 100 times 100.
paper = pd.read_csv(LECTURE / "data" / "bernanke-1983" / "table_2_equation_3.csv", index_col="regressor")
paper.loc[paper.index != "money", "estimate"] *= 100 * 100
names = {"banks_0": ("Change in deposits of failed banks, same month", "banks"),
         "banks_1": ("Change in deposits of failed banks, month before", "banks_lag")}
(LECTURE / "output").mkdir(exist_ok=True)
result.to_csv(LECTURE / "output" / "table2_bank_failures.csv", float_format="%.4f", index_label="regressor")
result_his.to_csv(LECTURE / "output" / "table2_bernanke_production.csv", float_format="%.4f", index_label="regressor")
lines = [r"\begin{tabular}{lcccc}", r"\toprule",
         r" & \multicolumn{2}{c}{Our estimates} & \multicolumn{2}{c}{Bernanke (1983)} \\",
         r"\cmidrule(lr){2-3} \cmidrule(lr){4-5}",
         r" & Estimate & $t$-statistic & Estimate & $t$-statistic \\", r"\midrule"]
for name, (label, in_paper) in names.items():
    lines.append(f"{label} & ${result.loc[name, 'estimate']:.2f}$ & ${result.loc[name, 't_statistic']:.2f}$"
                 f" & ${paper.loc[in_paper, 'estimate']:.2f}$ & ${paper.loc[in_paper, 't_statistic']:.2f}$ \\\\")
lines += [r"\bottomrule", r"\end{tabular}"]
(LECTURE / "output" / "table2_bank_failures.tex").write_text("\n".join(lines) + "\n")
print(result.round(3).to_string())
print("With Bernanke's values of industrial production for July 1929 to March 1933:")
print(result_his.loc[["banks_0", "banks_1"]].round(3).to_string())
october = pd.Period("1931-10")
print(f"October 1931: deposits of failed banks rose by {100 * data.loc[october, 'd_banks']:.0f} million 1926 dollars, "
      f"which goes with output growth lower by {-data.loc[october, 'd_banks'] * result.loc['banks_0', 'estimate']:.1f}")
