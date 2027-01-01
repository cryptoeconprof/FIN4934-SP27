"""Helper for the Lecture 5 scripts: the data of the four banks and the Structural GARCH model estimated on them.

Data (handout section "Equity Volatility in the Financial Crisis"), for each bank and each trading day of January 2007
to December 2016:
    return   the return on the equity, (price + dividend) / previous price - 1, minus its average over the sample
    ratio    the debt-to-equity ratio at the end of the previous trading day: total liabilities divided by the price of
             a share times the number of shares, with liabilities and shares from the most recent balance sheet

Model (handout sections "Structural GARCH" and "Estimation")
    variance of the assets   = omega + (alpha + gamma * [previous asset return negative]) * previous asset return^2
                               + beta * previous variance of the assets
    volatility of the equity = multiplier^phi * volatility of the assets
    asset return             = equity return / multiplier^phi
The multiplier is computed with the average volatility of the assets, sqrt(252 * omega / (1 - alpha - gamma/2 - beta))
per year, a risk-free rate of 3%, and two years until the debt is due. On the first day the variance of the assets
equals its average.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from statsmodels.tools.numdiff import approx_fprime, approx_hess

from leverage import leverage_multiplier

LECTURE = Path(__file__).resolve().parent.parent
FIRMS = {"BAC": "Bank of America", "C": "Citigroup", "JPM": "JPMorgan Chase", "WFC": "Wells Fargo"}
START, END = "2007-01-01", "2016-12-31"
R, T = 0.03, 2.0                                             # risk-free rate per year; years until the debt is due
DAYS = 252                                                   # trading days per year


def load(firm):
    """The bank's daily returns and debt-to-equity ratios, as described above."""
    prices = pd.read_csv(LECTURE / "data" / "yahoo" / "bank_prices.csv", parse_dates=["date"])
    prices = prices[prices["firm"] == firm].set_index("date")
    sheets = pd.read_csv(LECTURE / "data" / "sec" / "four_banks_2006Q4_2016Q4.csv", parse_dates=["date"])
    sheets = sheets[sheets["firm"] == firm].set_index("date")
    shares = sheets["shares_outstanding"].astype(float)
    if firm == "C":                                          # Citigroup replaced every 10 shares by 1 on May 9, 2011,
        shares[shares.index < "2011-05-09"] /= 10            # and Yahoo's earlier prices are already adjusted for it
    sheets = pd.DataFrame({"debt": sheets["total_liabilities"] * 1e6, "shares": shares})

    # A balance sheet dated on a weekend or holiday belongs to the last trading day before that date.
    sheets.index = [prices.index[prices.index <= date][-1] for date in sheets.index]
    daily = sheets.reindex(prices.index).ffill()
    ratio = daily["debt"] / (prices["close"] * daily["shares"])
    returns = (prices["close"] + prices["dividend"]) / prices["close"].shift() - 1
    data = pd.DataFrame({"return": returns, "ratio": ratio.shift()}).loc[START:END]
    data["return"] -= data["return"].mean()
    return data


def model(parameters, data):
    """The daily variance of the assets and the daily amplification, multiplier^phi, at given parameter values."""
    omega, alpha, gamma, beta, phi = parameters
    average = omega / (1 - alpha - gamma / 2 - beta)
    amplification = leverage_multiplier(data["ratio"].to_numpy(), np.sqrt(DAYS * average), R, T) ** phi
    asset_returns = data["return"].to_numpy() / amplification
    variance = np.empty(len(data))
    current = average
    for t, r in enumerate(asset_returns.tolist()):
        variance[t] = current
        current = omega + (alpha + gamma * (r < 0)) * r**2 + beta * current
    return variance, amplification


def day_terms(parameters, data):
    """Each day's contribution to the log-likelihood."""
    variance, amplification = model(parameters, data)
    stock_variance = amplification**2 * variance
    return -0.5 * (np.log(2 * np.pi * stock_variance) + data["return"].to_numpy() ** 2 / stock_variance)


def to_parameters(x):
    """Turn five unrestricted numbers into parameters for which every variance is positive and has an average.

    x holds the logarithm of the assets' average volatility per year, the persistence alpha + gamma/2 + beta, the share
    of it that is not beta, the share of that which is gamma/2 (these three as logits), and phi.
    """
    persistence, news, negative = 1 / (1 + np.exp(-np.asarray(x[1:4])))
    average = np.exp(2 * x[0]) / DAYS
    return np.array([average * (1 - persistence), persistence * news * (1 - negative),
                     2 * persistence * news * negative, persistence * (1 - news), x[4]])


def fit(data):
    """Maximum likelihood estimates of (omega, alpha, gamma, beta, phi), searched from several starting points."""
    def objective(x):
        if np.max(np.abs(x)) > 12:
            return 1e10
        value = -day_terms(to_parameters(x), data).sum()
        return value if np.isfinite(value) else 1e10
    best = None
    for volatility in (0.03, 0.08):
        for phi in (0.5, 1.2):
            start = [np.log(volatility), 4.5, -2.5, 0.0, phi]
            result = minimize(objective, start, method="Nelder-Mead", options={"maxiter": 700, "xatol": 1e-5, "fatol": 1e-6})
            if best is None or result.fun < best.fun:
                best = result
    best = minimize(objective, best.x, method="Nelder-Mead", options={"maxiter": 2000, "xatol": 1e-7, "fatol": 1e-9})
    return to_parameters(best.x), -best.fun


def standard_error_of_phi(parameters, data):
    """The standard error of the estimate of phi, valid whether or not returns are normal (Bollerslev and Wooldridge).

    It combines the curvature of the log-likelihood at the estimates with the variation of its daily slopes, both
    computed numerically.
    """
    omega, alpha, gamma, beta, phi = parameters
    persistence = alpha + gamma / 2 + beta
    logit = lambda p: np.log(p / (1 - p))
    x = np.array([np.log(DAYS * omega / (1 - persistence)) / 2, logit(persistence), logit(1 - beta / persistence),
                  logit(gamma / 2 / (persistence - beta)), phi])
    slopes = approx_fprime(x, lambda y: day_terms(to_parameters(y), data), centered=True)
    curvature = np.linalg.inv(approx_hess(x, lambda y: day_terms(to_parameters(y), data).sum()))
    return np.sqrt((curvature @ slopes.T @ slopes @ curvature)[4, 4])
