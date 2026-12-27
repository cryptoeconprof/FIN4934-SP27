"""Helper used by the Lecture 3 scripts: the Black-Scholes formula for a call option and what follows from it.

All functions take the same inputs, named as in the handout:
    S      current price of the underlying (S_t in the handout)
    K      strike
    T      time remaining until expiration, in years (T - t in the handout)
    r      risk-free rate (per year, continuously compounded)
    q      dividend yield of the underlying (per year, continuously compounded)
    sigma  volatility of the underlying (per year)
"""
import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm


def d1(S, K, T, r, q, sigma):
    return (np.log(S / K) + (r - q + sigma**2 / 2) * T) / (sigma * np.sqrt(T))


def call_price(S, K, T, r, q, sigma):
    """The Black-Scholes price of a call option (the handout's boxed formula)."""
    d_1 = d1(S, K, T, r, q, sigma)
    d_2 = d_1 - sigma * np.sqrt(T)
    return S * np.exp(-q * T) * norm.cdf(d_1) - K * np.exp(-r * T) * norm.cdf(d_2)


def delta(S, K, T, r, q, sigma):
    """Delta: the derivative of the call price with respect to S, holding the other inputs fixed."""
    return np.exp(-q * T) * norm.cdf(d1(S, K, T, r, q, sigma))


def vega(S, K, T, r, q, sigma):
    """Vega: the derivative of the call price with respect to sigma, holding the other inputs fixed."""
    return S * np.exp(-q * T) * norm.pdf(d1(S, K, T, r, q, sigma)) * np.sqrt(T)


def implied_volatility(price, S, K, T, r, q):
    """The sigma at which the Black-Scholes price equals the observed price.

    There is no formula for it, so it is found numerically: because the call price rises with sigma
    (vega is positive), a search between a very low and a very high sigma finds the one value that matches.
    """
    return brentq(lambda sigma: call_price(S, K, T, r, q, sigma) - price, 1e-4, 3.0)
