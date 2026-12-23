"""Helper used by the Lecture 2 scripts: read monthly tables from Kenneth French's CSV files.

Each French CSV file holds several tables one after another (monthly returns, annual returns, and
so on), each introduced by a title line. read_monthly() finds the table under a given title and
returns it as a DataFrame indexed by month, with returns in percent. Missing values, which French
codes as -99.99 or -999, become NaN.
"""
import io
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data" / "french"

# Sample used throughout Lecture 2.
START, END = "1963-07", "2025-12"


def read_monthly(file_name, title=None):
    """Return the monthly table of a French CSV file in data/french/.

    title: text of the line that introduces the table (e.g., "Value Weight Returns -- Monthly").
           If omitted, the first table in the file is used.
    """
    lines = (DATA / file_name).read_text(encoding="latin-1").splitlines()
    if title is None:
        header = next(i for i, line in enumerate(lines) if line.startswith(","))
    else:
        header = next(i for i, line in enumerate(lines) if title in line) + 1
    rows = []
    for line in lines[header + 1:]:
        first = line.split(",")[0].strip()
        if not (first.isdigit() and len(first) == 6):  # monthly rows start with YYYYMM
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header]] + rows)), index_col=0)
    table.columns = [c.strip() for c in table.columns]
    table.index = pd.PeriodIndex(table.index.astype(str), freq="M")
    return table.astype(float).replace([-99.99, -999], np.nan)


def factors():
    """Market excess return (Mkt-RF) and one-month Treasury bill rate (RF), % per month."""
    return read_monthly("F-F_Research_Data_Factors.csv").loc[START:END, ["Mkt-RF", "RF"]]
