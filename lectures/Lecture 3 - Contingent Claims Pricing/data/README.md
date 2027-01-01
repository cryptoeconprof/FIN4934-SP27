# Lecture 3 data

The Treasury yield comes from the Federal Reserve, whose data are in the public domain, and is stored here. The option
prices come from Yahoo Finance, whose terms allow personal use only, so they are not stored here.

| Folder | Contents | Source | Used by |
|---|---|---|---|
| `federal-reserve/` | `FRB_H15.csv`, daily Treasury constant-maturity yields (percent), December 1 to 30, 2026, as downloaded. The scripts read the one-year yield, column `RIFLGFCY01_N.B`; December 1, 2026: 4.69 | Board of Governors of the Federal Reserve System, H.15 release, <https://www.federalreserve.gov/releases/h15/>; downloaded 2027-01-01 | `code/inputs.py` (used by the Figure 5 script) |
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

## How to get the option prices

Yahoo Finance shows the latest option prices, so the prices of December 1, 2026 may no longer be available there. A
student can reproduce the analysis for a current date instead:

1. On [Yahoo Finance](https://finance.yahoo.com), open the page of the S&P 500 index (`^SPX`), select **Options**, and choose an
   expiration date several months away.
2. For call options with strikes between 80% and 145% of the index's level, record the strike, the price of the last trade,
   and the volume. Record the index's level on the same day.
3. Enter these numbers, without commas, in a file with the columns above and save it in `data/yahoo/`. Leave out the
   options that did not trade that day.
4. In the student's own copy of the scripts, change the name of the file, the pricing date, the expiration date, the Treasury
   yield, and the dividend yield in `code/inputs.py`. Write the two yields as decimals, for example 0.0469 for 4.69%. The
   Federal Reserve publishes the one-year Treasury yield for each business day in its
   [H.15 release](https://www.federalreserve.gov/releases/h15/), and the page of Multpl linked above lists the dividend
   yield.

The implied volatilities will differ from those in the handout because the prices are from a different date. The implied
volatilities that the handout quotes are in `output/figure5_implied_volatility.csv`.
