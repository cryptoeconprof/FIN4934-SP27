"""Helper used by the Lecture 4 scripts: the GARCH model and the monthly volatility series built from it.

All volatilities are in percent. Notation follows the handout (section "The GARCH Model"):
r is the market's daily return minus its average over the sample, and the variance of r on a day,
given the returns of all earlier days, is

    variance today = omega + alpha * (yesterday's r squared) + beta * (yesterday's variance).

fit()      estimates omega, alpha, and beta by maximum likelihood (the arch package) and returns them with r
           and the model's variance for every day. The sample's first day has no earlier returns, so the arch
           package sets its variance from a weighted average of the first 75 squared returns.
monthly()  builds, for every month after the first, three series (handout section "Volatility and Returns"):
           actual         the square root of the sum of the model's variances of the month's days (each day's
                          variance comes from the model's equation and the returns before that day)
           anticipated    the square root of the sum of the expected values of the same daily variances, given
                          the returns up to the end of the previous month. The first day's variance is already
                          known then. The expected value for each later day is the model's equation with both
                          yesterday's r squared and yesterday's variance replaced by the expected value of the
                          variance of the day before, because a day's r squared equals its variance on average.
           unanticipated  actual minus anticipated
           All three use the estimates from the whole sample.
"""
import numpy as np
import pandas as pd
from arch import arch_model

from french_data import daily


def fit():
    """Estimate the GARCH model on the market's daily returns. Returns (parameters, r, variance)."""
    market = daily()
    r = market - market.mean()                                   # the daily return minus its average
    result = arch_model(r, mean="Zero", vol="GARCH", p=1, q=1).fit(disp="off")
    parameters = {"omega": result.params["omega"], "alpha": result.params["alpha[1]"],
                  "beta": result.params["beta[1]"]}
    variance = result.conditional_volatility ** 2                # the model's variance for each day
    return parameters, r, variance


def monthly():
    """Actual, anticipated, and unanticipated volatility of each month, percent per month."""
    parameters, r, variance = fit()
    omega, alpha, beta = parameters["omega"], parameters["alpha"], parameters["beta"]
    rows = {}
    for month, days in variance.groupby(variance.index.to_period("M")):
        forecasts = [days.iloc[0]]                               # the first day's variance, known at the end of
        for _ in days.index[1:]:                                 # the previous month; then each later day
            forecasts.append(omega + alpha * forecasts[-1] + beta * forecasts[-1])
        rows[month] = {"actual": np.sqrt(days.sum()), "anticipated": np.sqrt(sum(forecasts))}
    table = pd.DataFrame.from_dict(rows, orient="index")
    table["unanticipated"] = table["actual"] - table["anticipated"]
    return table.iloc[1:]                                        # the first month has no earlier returns
