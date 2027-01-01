"""Helper used by the Lecture 3 scripts: the inputs that are the same for every option in the data.

    DATE        the pricing date, December 1, 2026
    EXPIRATION  the options' expiration date, September 17, 2027
    S           the S&P 500 index's closing level on DATE (from Yahoo Finance, in the file of option prices)
    T           time remaining until expiration in years (written T - t in the handout): calendar days from DATE
                to EXPIRATION, divided by 365
    r           the one-year Treasury yield on DATE (the Federal Reserve's H.15 release), used as the risk-free rate
    q           the S&P 500's dividend yield, 1.08%: Multpl's month-end value for November 30, 2026
                (https://www.multpl.com/s-p-500-dividend-yield/table/by-month), the last value before DATE
The quoted yields r and q are used directly as the formula's continuously compounded rates.
"""
from pathlib import Path

import pandas as pd

LECTURE = Path(__file__).resolve().parent.parent
DATE, EXPIRATION = "2026-12-01", "2027-09-17"

options = pd.read_csv(LECTURE / "data" / "yahoo" / "spx_options_20261201_exp20270917.csv")
treasury = pd.read_csv(LECTURE / "data" / "federal-reserve" / "FRB_H15.csv", skiprows=5, index_col=0)

S = float(options["index_close"].iloc[0])
T = (pd.Timestamp(EXPIRATION) - pd.Timestamp(DATE)).days / 365
r = float(treasury.loc[DATE, "RIFLGFCY01_N.B"]) / 100      # the column of the one-year yield
q = 0.0108
