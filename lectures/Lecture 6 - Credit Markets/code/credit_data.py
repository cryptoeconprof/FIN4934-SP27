"""Helper for the Lecture 6 scripts: reads the ten-year bond data and computes yields, expected returns, and risk premia.

The data are from Table 1 of Huang and Huang (2012); see data/README.md. All rates are in percent, and yields, expected
returns, and risk premia are per year, as in the handout.
"""
from pathlib import Path

import pandas as pd

from merton import RISK_FREE, YEARS, bond_price, calibrate, expected_payment, risk_premium

LECTURE = Path(__file__).resolve().parent.parent
TREASURY_YIELD = 100 * RISK_FREE  # percent per year; the risk-free rate that Huang and Huang (2012, p. 168) use


def expected_return(yield_, default_rate, recovery_rate, years):
    """The handout's expected return, mu = (1 + y) [1 - p(1 - w)]^(1 / (T - t)) - 1, compounded once a year.

    All rates are in percent, and so is the result, which is per year.
    """
    y = yield_ / 100
    p = default_rate / 100
    w = recovery_rate / 100
    return 100 * ((1 + y) * (1 - p * (1 - w)) ** (1 / years) - 1)


def ten_year_bonds():
    """One row per rating, with the yield, expected return, and risk premium in the data.

    Each yield is the Treasury yield plus the credit spread that Huang and Huang (2012) report.
    """
    bonds = pd.read_csv(LECTURE / "data" / "huang-huang-2012" / "ten_year_bonds.csv")
    bonds["treasury_yield"] = TREASURY_YIELD
    bonds["yield"] = TREASURY_YIELD + bonds["observed_spread"]
    bonds["expected_return"] = expected_return(bonds["yield"], bonds["default_rate_10y"], bonds["recovery_rate"], YEARS)
    bonds["risk_premium"] = bonds["expected_return"] - TREASURY_YIELD
    return bonds


def calibrated_bonds():
    """The rows of ten_year_bonds() with the inputs of Merton's model that match each rating, and the model's results.

    The price of the bond and the expected payment are in dollars for each $100 of face value.
    """
    bonds = ten_year_bonds()
    for row, bond in bonds.iterrows():
        face_value, volatility, asset_return = calibrate(bond["leverage_ratio"] / 100, bond["default_rate_10y"] / 100,
                                                         bond["equity_premium"] / 100)
        bonds.loc[row, "face_value_to_assets"] = face_value
        bonds.loc[row, "asset_volatility"] = 100 * volatility
        bonds.loc[row, "asset_return"] = 100 * asset_return
        bonds.loc[row, "price_model"] = 100 * bond_price(face_value, volatility) / face_value
        bonds.loc[row, "expected_payment_model"] = 100 * expected_payment(face_value, volatility, asset_return) / face_value
        bonds.loc[row, "risk_premium_model"] = 100 * risk_premium(face_value, volatility, asset_return)
    return bonds
