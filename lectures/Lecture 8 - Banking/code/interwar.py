"""Helper used by the Lecture 8 scripts: monthly data on output, money, and failures for 1919 to 1941.

monthly()  one row per month, January 1919 to December 1941, with
           production   industrial production (an index)
           money        the money supply M1, in billions of dollars
           prices       the wholesale price index, equal to 1 on average in 1926
           banks        deposits of the banks that failed in the month, in millions of dollars (from 1921)
           d_banks      the change from the month before in those deposits, in hundreds of millions of 1926 dollars,
                        counting the deposits of March 1933 at 15%, as Bernanke (1983) does
           d_businesses the same change for the debts of the firms that failed in the month

The series from FRED are not stored here; data/README.md names them and the files that fred() reads.

Failed banks: FRED's series ends in February 1933. The months from March 1933 to December 1936 come from the Federal
Reserve Bulletin of September 1937. For 1937 to 1941 the stored source gives yearly totals, which are spread evenly
over the months of the year.

Failed firms: the source changed its definition twice, so FRED has three overlapping series, A, B, and C. Each
change from one month to the next is computed within a single series, which the first series that covers both months
supplies: A until August 1938, B until December 1939, and C after that.
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
MONTHS = pd.period_range("1919-01", "1941-12", freq="M")


def fred(name):
    """One FRED series, by month."""
    table = pd.read_csv(DATA / "fred" / f"{name}.csv", index_col=0, parse_dates=True)
    series = pd.to_numeric(table.iloc[:, 0], errors="coerce")
    series.index = series.index.to_period("M")
    return series


def failed_bank_deposits():
    """Deposits of the banks that failed in each month, in millions of dollars."""
    deposits = fred("M09039USM144NNBR").loc[:"1933-02"].reindex(MONTHS)
    bulletin = pd.read_csv(DATA / "failing-banks" / "bulletin_1937.csv", index_col="year").drop(columns="printed_total")
    for year, row in bulletin.iterrows():
        for month, thousands in enumerate(row, start=1):
            if (year, month) >= (1933, 3):
                deposits[pd.Period(year=year, month=month, freq="M")] = thousands / 1000
    yearly = pd.read_csv(DATA / "failing-banks" / "yearly_1937_1941.csv", index_col="year")["deposits"]
    for year, thousands in yearly.items():
        deposits[str(year)] = thousands / 1000 / 12
    return deposits


def monthly():
    """Output, money, prices, and failures, by month."""
    data = pd.DataFrame({"production": fred("INDPRO"), "money": fred("M1474AUSM027SNBR"), "prices": fred("PPIACO")})
    data["prices"] = data["prices"] / data.loc["1926", "prices"].mean()
    data["banks"] = failed_bank_deposits()
    counted = data["banks"].copy()
    counted[pd.Period("1933-03")] *= 0.15
    data["d_banks"] = (counted / data["prices"]).diff() / 100
    a, b, c = [(fred(f"M0933{letter}USM144NNBR") / data["prices"]).sort_index().diff() / 100 for letter in "ABC"]
    data["d_businesses"] = a.reindex(data.index).fillna(b).fillna(c)   # A where it exists, then B, then C
    return data.reindex(MONTHS)
