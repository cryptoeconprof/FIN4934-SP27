"""Tables 1 and 2 and Figure 2 of Lecture 5: the Structural GARCH model for four large banks.

Estimates the model by maximum likelihood on the daily equity returns of Bank of America, Citigroup, JPMorgan Chase,
and Wells Fargo from January 2007 to December 2016 (handout section "Equity Volatility in the Financial Crisis"). At
the estimates, the volatility of each bank's equity is the volatility of the bank's assets times its amplification,
the leverage multiplier to the power phi. Table 1 reports phi with its standard error and the t-statistic of phi = 0,
and the csv file holds all the parameters. Figure 2 plots the three series from January 2007 to December 2009. Table 2
averages them over the days before the crisis (January to June 2007) and during it (from September 15, 2008, when
Lehman Brothers failed, to June 2009). It also writes the averages of the three
series in October 2008 and March 2009, which the section quotes for Wells Fargo, and the unconditional volatility of each
bank's assets per year, in the csv file of Table 1. The script takes approximately one minute.

Data     data/yahoo/bank_prices.csv (not stored here; see data/README.md), data/sec/four_banks_2006Q4_2016Q4.csv
Output   output/table1_estimates.tex and .csv, output/table2_crisis.tex and .csv,
         output/october_2008_march_2009.csv, output/bank_volatility.pdf
Run      python code/tables1_2_figure2_banks.py   (from the lecture folder)
"""
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from structural_garch import DAYS, FIRMS, LECTURE, fit, load, model, standard_error_of_phi

BEFORE, DURING = ("2007-01-01", "2007-06-30"), ("2008-09-15", "2009-06-30")
MONTHS = ("2008-10", "2009-03")
SERIES = {"stock": "Volatility of the equity\n(% per year)", "assets": "Volatility of the assets\n(% per year)",
          "amplification": "Amplification"}

estimates, averages, months, paths = [], [], [], {}
for firm, name in FIRMS.items():
    data = load(firm)
    parameters, likelihood = fit(data)
    variance, amplification = model(parameters, data)
    assets = 100 * np.sqrt(DAYS * variance)                  # daily variance to volatility per year, in percent
    paths[name] = pd.DataFrame({"stock": amplification * assets, "assets": assets, "amplification": amplification,
                                "ratio": data["ratio"]}, index=data.index)
    omega, alpha, gamma, beta, phi = parameters
    estimates.append({"bank": name, "omega": 1e4 * omega, "alpha": alpha, "gamma": gamma, "beta": beta, "phi": phi,
                      "standard error of phi": standard_error_of_phi(parameters, data), "days": len(data),
                      "log-likelihood": likelihood,          # omega for returns in percent
                      "unconditional volatility": 100 * np.sqrt(DAYS * omega / (1 - alpha - gamma / 2 - beta))})
    row = {"bank": name}
    for period, (start, end) in {"before": BEFORE, "during": DURING}.items():
        for item, value in paths[name].loc[start:end].mean().items():
            row[f"{item} {period}"] = value
    averages.append(row)
    for month in MONTHS:
        months.append({"bank": name, "month": month, **paths[name].loc[month].mean()})
estimates, averages, months = pd.DataFrame(estimates), pd.DataFrame(averages), pd.DataFrame(months)
estimates["t for phi = 0"] = estimates["phi"] / estimates["standard error of phi"]    # phi = 0: no leverage effect
output = LECTURE / "output"
output.mkdir(exist_ok=True)
estimates.to_csv(output / "table1_estimates.csv", index=False, float_format="%.6f")
averages.to_csv(output / "table2_crisis.csv", index=False, float_format="%.3f")
months.to_csv(output / "october_2008_march_2009.csv", index=False, float_format="%.3f")

with open(output / "table1_estimates.tex", "w") as tex:      # the tables the handout includes
    tex.write("\\begin{tabular}{lccc}\n\\toprule\n")
    tex.write("& $\\hat{\\phi}$ & Standard error & $t$-statistic \\\\\n\\midrule\n")
    for e in estimates.to_dict("records"):
        tex.write(f"{e['bank']} & ${e['phi']:.2f}$ & ${e['standard error of phi']:.2f}$ & ${e['t for phi = 0']:.1f}$ \\\\\n")
    tex.write("\\bottomrule\n\\end{tabular}\n")
with open(output / "table2_crisis.tex", "w") as tex:
    tex.write("\\begin{tabular}{lcccccc}\n\\toprule\n")
    tex.write("& \\multicolumn{2}{c}{Volatility of the equity} & \\multicolumn{2}{c}{Volatility of the assets} "
              "& \\multicolumn{2}{c}{Amplification} \\\\\n")
    tex.write("\\cmidrule(lr){2-3} \\cmidrule(lr){4-5} \\cmidrule(lr){6-7}\n")
    tex.write("& Before & During & Before & During & Before & During \\\\\n\\midrule\n")
    for a in averages.to_dict("records"):
        cells = [f"{a[f'{item} {period}']:.1f}" + ("" if item == "amplification" else "\\%")
                 for item in SERIES for period in ("before", "during")]
        tex.write(f"{a['bank']} & " + " & ".join(cells) + " \\\\\n")
    tex.write("\\bottomrule\n\\end{tabular}\n")

fig, axes = plt.subplots(3, 4, figsize=(7.2, 4.3), sharex=True, sharey="row")
for column, (name, path) in enumerate(paths.items()):
    for row, (item, label) in enumerate(SERIES.items()):
        ax = axes[row, column]
        ax.plot(path.loc["2007":"2009", item], color="black", linewidth=0.8)
        ax.axvline(pd.Timestamp("2008-09-15"), color="gray", linestyle=":", linewidth=0.9)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(labelsize=8)
        if row == 0:
            ax.set_title(name, fontsize=9)
        if column == 0:
            ax.set_ylabel(label, fontsize=8)
        ax.xaxis.set_major_locator(mdates.YearLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
for ax in axes[:, 0]:                                       # each row has one scale, set after all banks are drawn
    ax.set_ylim(bottom=0)
fig.align_ylabels(axes[:, 0])
fig.tight_layout()
fig.savefig(output / "bank_volatility.pdf", metadata={"CreationDate": None})
print(estimates.round(4).to_string(index=False))
print(averages.round(2).to_string(index=False))
print(months.round(2).to_string(index=False))
