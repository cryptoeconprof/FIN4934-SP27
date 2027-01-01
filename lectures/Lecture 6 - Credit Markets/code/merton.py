"""Helper for the Lecture 6 scripts: Merton's model of the debt of a firm (handout section "The Risk Premium in Merton's Model").

The value of the firm's assets A_t is set to one, so the face value D, the price of the bond B_t, and the expected payment
E[B_T] are all relative to the value of the assets. Rates and returns are decimals per year, compounded once a year.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm

YEARS = 10        # T - t, the maturity of the bond
RISK_FREE = 0.08  # r, the yield of a Treasury bond, as in Table 1


def d1(rate, face_value, volatility):
    """The handout's d1(x) for the rate x, with A_t = 1."""
    return (np.log(1 / face_value) + (np.log(1 + rate) + volatility**2 / 2) * YEARS) / (volatility * np.sqrt(YEARS))


def d2(rate, face_value, volatility):
    """The handout's d2(x) for the rate x, with A_t = 1."""
    return d1(rate, face_value, volatility) - volatility * np.sqrt(YEARS)


def bond_price(face_value, volatility):
    """The price of the bond, B_t. Because A_t = 1, it is also the leverage ratio, B_t / A_t."""
    return (1 - norm.cdf(d1(RISK_FREE, face_value, volatility))
            + face_value / (1 + RISK_FREE)**YEARS * norm.cdf(d2(RISK_FREE, face_value, volatility)))


def expected_payment(face_value, volatility, asset_return):
    """The expected payment to investors in the bond, E[B_T]."""
    return ((1 + asset_return)**YEARS * (1 - norm.cdf(d1(asset_return, face_value, volatility)))
            + face_value * norm.cdf(d2(asset_return, face_value, volatility)))


def risk_premium(face_value, volatility, asset_return):
    """The risk premium on the bond, mu - r (the handout's boxed equation)."""
    growth = expected_payment(face_value, volatility, asset_return) / bond_price(face_value, volatility)
    return growth**(1 / YEARS) - 1 - RISK_FREE


def calibrate(leverage_ratio, default_rate, equity_premium):
    """The inputs D / A_t, sigma_A, and mu_A that match the leverage ratio, the default rate, and the equity's risk premium.

    For a given volatility, the leverage ratio determines D and the default rate then determines mu_A. The volatility is the
    one at which the equity's risk premium matches as well.
    """
    def other_inputs(volatility):
        # the face value at which the model's leverage ratio is the one in the data
        face_value = brentq(lambda face: bond_price(face, volatility) - leverage_ratio, leverage_ratio, 1e6, xtol=1e-13)
        # the default rate is 1 - N(d2(mu_A)), so d2(mu_A) is known, and the formula for d2 gives mu_A
        d2_needed = norm.ppf(1 - default_rate)
        log_growth = (d2_needed * volatility * np.sqrt(YEARS) - np.log(1 / face_value)) / YEARS + volatility**2 / 2
        return face_value, np.exp(log_growth) - 1

    def equity_premium_gap(volatility):
        face_value, asset_return = other_inputs(volatility)
        multiplier = norm.cdf(d1(RISK_FREE, face_value, volatility)) / (1 - leverage_ratio)  # LM_t = N(d1(r)) A_t / E_t
        return multiplier * (asset_return - RISK_FREE) - equity_premium

    volatility = brentq(equity_premium_gap, 0.05, 1, xtol=1e-13)
    face_value, asset_return = other_inputs(volatility)
    return face_value, volatility, asset_return
