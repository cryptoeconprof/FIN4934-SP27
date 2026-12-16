"""Tables 1 and 2 of Lecture 1: the effect of police on crime, across and within cities.

Data
    data/levitt-1997/crime2.dta: Levitt (1997, American Economic Review) data on 59 large U.S.
    cities, 1960-1992, as distributed with McCrary (2002). One row per city-year. The regressions
    use 1971-1992, as in the handout. See data/README.md for the source and the variables used.

What it estimates (OLS, one regression per crime type)
    Police are counted on November 1, so x for year t is the count from November 1 of year t-1,
    the force in place during year t. Both tables use this x.
    Table 1, across cities:  y = alpha + beta * x + error              (Equation (4))
        y = log crimes per resident, x = log sworn police officers per resident, all city-years
        1971-1992.
    Table 2, within cities:  change in y in year t = gamma + beta * change in x in year t-1 + error
                                                                        (Equation (15))
        gamma is the constant left by differencing the common trend in Equation (14). The
        regression pools all cities and years.

Output   output/police_crime_results.csv, and the same table printed to the screen
Run      python code/tables1_2_police_crime.py   (from the lecture folder)
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

LECTURE = Path(__file__).resolve().parent.parent
DATA = LECTURE / "data" / "levitt-1997" / "crime2.dta"
OUTPUT = LECTURE / "output" / "police_crime_results.csv"

# --- Load and build variables ---------------------------------------------------------------
d = pd.read_stata(DATA)
d = d[d.year.between(1969, 1992)].sort_values(["city", "year"]).copy()

# Violent crime is the sum of the four violent offenses; murder is used on its own.
d["violent"] = d[["murder", "rape", "robbery", "assault"]].sum(axis=1, min_count=4)

# Logs of per-resident rates. (No city-year in 1971-1992 has zero murders; the guard below only
# protects against log(0).) City-years with a missing violent-crime category have no violent total,
# which is why the violent and murder regressions use slightly different numbers of city-years.
d["log_police"] = np.log(d.sworn / d.citypop)
for crime in ["violent", "murder"]:
    d["log_" + crime] = np.log((d[crime] / d.citypop).where(d[crime] > 0))
    d["change_" + crime] = d.groupby("city")["log_" + crime].diff()  # this year minus last

# x for year t: the police count from November 1 of the previous year, and its change.
d["log_police_lag"] = d.groupby("city")["log_police"].shift(1)
d["change_police_lag"] = d.groupby("city")["log_police_lag"].diff()

d = d[d.year.between(1971, 1992)]  # the paper's sample; earlier years only feed the lags


def ols_slope(data, y, x):
    """OLS of y on a constant and x; returns the slope and the number of observations used."""
    z = data[[y, x, "city"]].replace([np.inf, -np.inf], np.nan).dropna()
    fit = sm.OLS(z[y], sm.add_constant(z[x])).fit()
    return fit.params[x], int(fit.nobs)


# --- Estimate -------------------------------------------------------------------------------
rows = []
for crime in ["violent", "murder"]:
    # Table 1: across cities, in levels.
    beta, n = ols_slope(d, "log_" + crime, "log_police_lag")
    rows.append({"table": 1, "regression": "across cities", "crime": crime, "beta": beta, "N": n})

    # Table 2: within cities, in changes, with a constant (gamma in Equation (15)).
    beta, n = ols_slope(d, "change_" + crime, "change_police_lag")
    rows.append({"table": 2, "regression": "within cities", "crime": crime, "beta": beta, "N": n})

results = pd.DataFrame(rows)
OUTPUT.parent.mkdir(exist_ok=True)
results.to_csv(OUTPUT, index=False, float_format="%.3f")
print(results.round(2).to_string(index=False))
print(f"Wrote {OUTPUT}")
