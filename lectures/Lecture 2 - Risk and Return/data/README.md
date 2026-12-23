# Lecture 2 data

| Folder | Contents | Source | Used by |
|---|---|---|---|
| `french/` | `F-F_Research_Data_Factors.csv`, `12_Industry_Portfolios.csv`, `Portfolios_Formed_on_BE-ME.csv`, unzipped exactly as downloaded | Kenneth French's data library, <https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html>; files built from the October 2026 CRSP database; downloaded 2026-12-16 | all Lecture 2 scripts |

## Series used

| File | Table and columns | Meaning |
|---|---|---|
| `F-F_Research_Data_Factors.csv` | first (monthly) table: `Mkt-RF`, `RF` | market excess return and one-month Treasury bill rate, % per month |
| `12_Industry_Portfolios.csv` | "Average Value Weighted Returns -- Monthly": all 12 columns | value-weighted returns of 12 industry portfolios, % per month |
| `Portfolios_Formed_on_BE-ME.csv` | "Value Weight Returns -- Monthly": `Hi 30` | value-weighted return of the 30% of stocks with the highest book-to-market ratio (value stocks), % per month |

French updates these files monthly, so `python code/get_data.py` will add later months. The lecture uses July 1963
to December 2025 only, so the results do not change.
