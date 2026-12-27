# Lecture 4 data

| Folder | Contents | Source | Used by |
|---|---|---|---|
| `french/` | `F-F_Research_Data_Factors_daily.csv`, `F-F_Research_Data_Factors.csv`, unzipped exactly as downloaded | Kenneth French's data library, <https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html>; files built from the October 2026 CRSP database; downloaded 2026-12-27 | all Lecture 4 scripts |

## Series used

| File | Table and columns | Meaning |
|---|---|---|
| `F-F_Research_Data_Factors_daily.csv` | the daily table: `Mkt-RF`, `RF` | the market's daily excess return and the daily Treasury bill rate, % per day; their sum is the market's daily return |
| `F-F_Research_Data_Factors.csv` | first (monthly) table: `Mkt-RF` | the market's excess return, % per month |

The market is the value-weighted portfolio of U.S. stocks. French updates these files monthly, so
`python code/get_data.py` will add later days and months. The lecture uses July 1926 to December 2025 only, so the
results do not change.
