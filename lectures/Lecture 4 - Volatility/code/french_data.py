"""Helper used by the Lecture 4 scripts: read the market's returns from Kenneth French's CSV files.

daily()    the market's return on each trading day, July 1926 to December 2025, in percent per day.
           It is French's daily market excess return (Mkt-RF) plus the daily Treasury bill rate (RF).
monthly()  the market's excess return (Mkt-RF) in each month of the same period, in percent per month.
"""
import io
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data" / "french"

# Sample used throughout Lecture 4.
START, END = "1926-07", "2025-12"


def _first_table(file_name, date_digits):
    """Return the first table of a French CSV file: the rows whose first field is a date with that many digits."""
    lines = (DATA / file_name).read_text(encoding="latin-1").splitlines()
    header = next(i for i, line in enumerate(lines) if line.startswith(","))
    rows = []
    for line in lines[header + 1:]:
        first = line.split(",")[0].strip()
        if not (first.isdigit() and len(first) == date_digits):
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header]] + rows)), index_col=0)
    table.columns = [c.strip() for c in table.columns]
    return table.astype(float)


def daily():
    """The market's daily return, percent per day, indexed by date."""
    table = _first_table("F-F_Research_Data_Factors_daily.csv", 8)       # daily rows start with YYYYMMDD
    table.index = pd.to_datetime(table.index.astype(str), format="%Y%m%d")
    return (table["Mkt-RF"] + table["RF"]).loc[START:END].rename("market")


def monthly():
    """The market's monthly excess return, percent per month, indexed by month."""
    table = _first_table("F-F_Research_Data_Factors.csv", 6)             # monthly rows start with YYYYMM
    table.index = pd.PeriodIndex(table.index.astype(str), freq="M")
    return table["Mkt-RF"].loc[START:END].rename("excess_return")
