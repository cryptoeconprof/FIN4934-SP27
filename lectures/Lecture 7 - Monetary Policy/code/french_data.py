"""Helper used by the Lecture 7 scripts: read the market's return and the Treasury bill rate.

monthly()  one row per month, July 1954 to December 2025, with
           market_return  the market's return in the month, in percent. French reports the market's return minus the
                          risk-free rate (Mkt-RF) and the risk-free rate (RF), so the return is their sum
           rate_change    the change during the month in the interest rate on a one-month Treasury bill,
                          in percentage points, with the interest rate stated per year

French's RF for a month is the return on a one-month Treasury bill over that month, in percent per month. That return
is, to a close approximation, fixed when the bill is bought, at the end of the month before. The interest rate at the
end of month n is therefore measured from the RF of month n + 1. To state it per year, the RF is divided by the
fraction of a year that the month covers, that is, multiplied by 365 and divided by the number of days in the month.
(Multiplying by 12 instead would make the interest rate appear to change whenever consecutive months differ in
length, for example to fall at the end of every January.) The change in the interest rate during month n is the interest rate at the end of month n minus the
interest rate at the end of month n - 1.
"""
import io
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data" / "french"

# Sample used in Lecture 7. It starts when the Fed's own data on the federal funds rate begin.
START, END = "1954-07", "2025-12"


def _monthly_table():
    """Return the first (monthly) table of French's file: the rows whose first field is a six-digit date."""
    lines = (DATA / "F-F_Research_Data_Factors.csv").read_text(encoding="latin-1").splitlines()
    header = next(i for i, line in enumerate(lines) if line.startswith(","))
    rows = []
    for line in lines[header + 1:]:
        first = line.split(",")[0].strip()
        if not (first.isdigit() and len(first) == 6):
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header]] + rows)), index_col=0)
    table.columns = [c.strip() for c in table.columns]
    table.index = pd.PeriodIndex(table.index.astype(str), freq="M")
    return table.astype(float)


def monthly():
    """The market's return and the change in the Treasury bill rate, by month."""
    table = _monthly_table()
    per_year = table["RF"] * 365 / table.index.days_in_month   # each month's RF, stated per year
    rate_at_end = per_year.shift(-1)       # interest rate at the end of month n: from the RF of month n + 1
    rate_at_start = per_year               # interest rate at the end of month n - 1: from the RF of month n
    data = pd.DataFrame({"market_return": table["Mkt-RF"] + table["RF"], "rate_change": rate_at_end - rate_at_start})
    return data.loc[START:END]
