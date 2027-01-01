# Lecture 5 data

The banks' debt and share counts come from their public reports and are stored here. The share prices come from Yahoo
Finance, whose terms allow personal use only, so they are not stored here.

| Folder | Contents | Source | Used by |
|---|---|---|---|
| `sec/` | `four_banks_2006Q4_2016Q4.csv`, total liabilities and shares outstanding of Bank of America (BAC), Citigroup (C), JPMorgan Chase (JPM), and Wells Fargo (WFC) at the end of each quarter from December 2006 to December 2016 | the banks' 10-Q and 10-K reports as first filed with the U.S. Securities and Exchange Commission (sec.gov), read from the reports and, for most quarters from June 2009 on, from the SEC's structured data (data.sec.gov); downloaded 2026-12-27; `code/get_sec_data.py` builds the file | `code/structural_garch.py` |
| `yahoo/` (not stored here) | `bank_prices.csv`: daily closing prices and dividends of the same four banks, December 1, 2006 to December 30, 2016 (2,538 trading days for each bank) | Yahoo Finance, <https://finance.yahoo.com>; downloaded 2026-12-27 | `code/structural_garch.py` |

Columns of `bank_prices.csv`, which has one row for each bank and trading day:

| Column | Meaning |
|---|---|
| `firm`, `date` | stock ticker (BAC, C, JPM, or WFC) and the trading day, written as 2006-12-01 |
| `close` | closing price in dollars, adjusted by Yahoo for stock splits but not for dividends |
| `dividend` | dividend per share, in dollars, if the stock began trading without it that day, and zero otherwise |

Yahoo revises its prices, so prices taken from Yahoo later can differ slightly from those that the handout uses.

Columns of `four_banks_2006Q4_2016Q4.csv`:

| Column | Meaning |
|---|---|
| `firm`, `date` | stock ticker and the date of the balance sheet |
| `total_liabilities` | total liabilities, in millions of dollars |
| `shares_outstanding`, `shares_date` | common shares outstanding and the date of the count, which is usually the date on the report's cover, up to two months after the balance sheet |
| `form`, `accession` | the report, and the SEC's identifier of it |

- Citigroup has one extra row, dated July 30, 2009. It adds to the June count the 17,372 million shares that Citigroup
  issued, or agreed to issue through securities that convert into common stock, between July 23 and July 30, 2009 in
  exchange for preferred stock and trust preferred securities, as listed in its report for June 2009. The liabilities in that row are those of June 30.
- Share counts are as reported. Citigroup replaced every 10 shares by 1 on May 9, 2011. Yahoo's earlier prices are already
  adjusted for this, so `code/structural_garch.py` divides the earlier share counts by 10.
- Wells Fargo's figures for December 31, 2008 include Wachovia, which it acquired that day. Bank of America acquired Merrill
  Lynch on January 1, 2009: the new shares are in the count that goes with the December 2008 balance sheet, and Merrill's
  liabilities enter with the March 2009 balance sheet.
- On each day, the handout's debt-to-equity ratio uses the liabilities of the most recent balance sheet and the share count given in the same
  report. Citigroup's July 30, 2009 row is the one exception.

## How to get the share prices

1. On [Yahoo Finance](https://finance.yahoo.com), open the page of each bank (BAC, C, JPM, and WFC) and select
   **Historical Data**.
2. Set the time period to December 1, 2006 through December 30, 2016 and the frequency to daily. The page shows the
   prices and dividends at no cost. Downloading them as a file requires a paid Yahoo Finance subscription, so a student
   without one copies the table from the page into a spreadsheet.
3. Use the column for the closing price adjusted for splits only, not the one that is also adjusted for dividends. The
   page lists each dividend on a row of its own.
4. Save the prices of the four banks in one file, `data/yahoo/bank_prices.csv`, with the columns listed for that file
   above and each bank's days in order from the earliest to the latest. The order matters because the script computes
   each return from the row before.

The course's AI Assistant can turn the copied tables into this file. Yahoo does not allow programs to collect its data, so
the student copies the tables. The estimates behind the handout's tables are in `output/`.
