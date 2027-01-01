# Lecture 3 data

The Treasury yield comes from FRED and is stored here. The option prices come from Yahoo Finance, whose terms allow
personal use only, so they are not stored here.

| Folder | Contents | Source | Used by |
|---|---|---|---|
| `fred/` | `DGS1.csv`, the daily one-year Treasury constant-maturity yield (percent), as downloaded; December 1, 2026: 4.69 | FRED, Federal Reserve Bank of St. Louis, <https://fred.stlouisfed.org/series/DGS1>; downloaded 2026-12-22 | `code/inputs.py` (used by the figure scripts) |
| `yahoo/` (not stored here) | `spx_options_20261201_exp20270917.csv`: closing prices on December 1, 2026 of the S&P 500 index (SPX) options expiring September 17, 2027 (172 contracts with a price that day), with the index's closing level that day (7,404.20) | Yahoo Finance, <https://finance.yahoo.com>; downloaded 2026-12-22 | `code/inputs.py` and `code/figure5_implied_volatility.py` |

Columns of `spx_options_20261201_exp20270917.csv` that the scripts read, with one row for each contract:

| Column | Meaning |
|---|---|
| `type`, `strike` | `call` or `put`, and the strike price in index points |
| `Close`, `Volume` | the price of the contract's last trade on December 1, 2026, and the number of contracts traded that day |
| `index_close` | the index's closing level that day, the same in every row |

Each contract's closing price is its last trade of the day, which may have occurred before the index's close. SPX options
can be exercised only at expiration (they are European) and are settled in cash.

The S&P 500 dividend yield used in the calculations, 1.08%, is not a data file: it is Multpl's month-end value for
November 30, 2026 (<https://www.multpl.com/s-p-500-dividend-yield/table/by-month>), written into the scripts.
