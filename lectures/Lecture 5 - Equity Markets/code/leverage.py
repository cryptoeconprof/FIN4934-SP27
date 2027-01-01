"""Helper for the Lecture 5 scripts: a firm's equity as a call option on its assets, and the leverage multiplier.

Everything is measured relative to the firm's debt D, because for given r, sigma, and T the leverage multiplier
depends only on the debt-to-equity ratio (handout section "Equity as a Call Option"):
    assets   value of the firm's assets divided by its debt (A_t / D in the handout)
    ratio    debt-to-equity ratio (D / E_t)
    sigma    volatility of the firm's assets, per year (sigma_A)
    r        risk-free rate, per year
    T        time until the debt is due, in years (T - t)
"""
import numpy as np
from scipy.stats import norm


def d1(assets, sigma, r, T):
    return (np.log(assets) + (r + sigma**2 / 2) * T) / (sigma * np.sqrt(T))


def equity(assets, sigma, r, T):
    """The value of the equity divided by the debt: the Black-Scholes formula with the debt as the strike."""
    d_1 = d1(assets, sigma, r, T)
    d_2 = d_1 - sigma * np.sqrt(T)
    return assets * norm.cdf(d_1) - np.exp(-r * T) * norm.cdf(d_2)


def assets_from_ratio(ratio, sigma, r, T):
    """The value of the assets divided by the debt at given positive debt-to-equity ratios (an array).

    Equity over debt is 1 / ratio. Because the value of the equity rises with the value of the assets, exactly one
    value of assets over debt gives that equity value. Newton's method finds it: starting from 1 / ratio + 1, which is
    at least as large, each step lowers the value of the assets by the remaining gap divided by delta.
    """
    target = 1 / ratio
    assets = target + 1
    for _ in range(100):
        step = (equity(assets, sigma, r, T) - target) / norm.cdf(d1(assets, sigma, r, T))
        assets = assets - step
        if np.max(np.abs(step), initial=0) < 1e-12:
            break
    return assets


def leverage_multiplier(ratio, sigma, r, T):
    """The leverage multiplier, delta times assets over equity, at given debt-to-equity ratios (a number or an array)."""
    ratio = np.atleast_1d(np.asarray(ratio, dtype=float))
    multiplier = np.ones(len(ratio))                         # no debt: the equity is the assets, so the multiplier is 1
    indebted = ratio[ratio > 0]
    assets = assets_from_ratio(indebted, sigma, r, T)
    multiplier[ratio > 0] = norm.cdf(d1(assets, sigma, r, T)) * assets * indebted
    return multiplier
