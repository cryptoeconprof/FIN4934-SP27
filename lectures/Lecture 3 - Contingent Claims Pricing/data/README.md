# Lecture 3 data

The Treasury yield comes from FRED and is stored here. The option prices come from Yahoo Finance, whose terms allow personal use only. They are therefore
not stored in this repository. Each user downloads them with the lecture's script, exactly as the instructor did:

    python code/get_data.py      (from the lecture folder)

| Folder | Contents | Source | Used by |
|---|---|---|---|
| `fred/` | `DGS1.csv`, the daily one-year Treasury constant-maturity yield (percent), as downloaded; December 1, 2026: 4.69 | FRED, Federal Reserve Bank of St. Louis, <https://fred.stlouisfed.org/series/DGS1>; downloaded 2026-12-22 by `code/get_data.py` | `code/inputs.py` (used by the figure scripts) |
| `yahoo/` (created by `code/get_data.py`, not in the repository) | `spx_options_20261201_exp20270917.csv`: closing prices on December 1, 2026 of the S&P 500 index (SPX) options expiring September 17, 2027 (172 contracts with a price that day), with the index's closing level that day (7,404.20) | Yahoo Finance, through the `yfinance` package | Lecture 3 scripts |

The pricing date and the contracts are fixed, so the download gives the same data whenever it is run, as long as the
contracts are still listed (before September 17, 2027). Two downloads on December 22, 2026 were identical. Each
contract's closing price is its last trade of the day, which may have occurred before the index's close. SPX options
can be exercised only at expiration (they are European) and are settled in cash.

The S&P 500 dividend yield used in the calculations, 1.08%, is not a data file: it is Multpl's month-end value for
November 30, 2026 (<https://www.multpl.com/s-p-500-dividend-yield/table/by-month>), written into the scripts.
