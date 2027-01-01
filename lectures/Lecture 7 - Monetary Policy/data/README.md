# Lecture 7 data

| Folder | Contents | Source | Used by |
|---|---|---|---|
| `french/` | `F-F_Research_Data_Factors.csv`, unzipped exactly as downloaded | Kenneth French's data library, <https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html>; file built from the October 2026 CRSP database. This copy was taken on 2026-12-27 from Lecture 4's `data/french/` folder, whose file was downloaded that day, and is identical to it | `code/french_data.py` (Table 1) |
| `bernanke-kuttner-2005/` | `table_ii.csv`, numbers copied by hand on 2026-12-27 | Bernanke, Ben S., and Kenneth N. Kuttner (2005), "What Explains the Stock Market's Reaction to Federal Reserve Policy?", *Journal of Finance* 60(3): 1221-1257, Table II (p. 1226) | `code/table2_event_study.py` (Table 2) |

## Series used from French's file

| Table and columns | Meaning |
|---|---|
| first (monthly) table: `Mkt-RF` | the market's return minus the risk-free rate, % per month. The market is the value-weighted portfolio of U.S. stocks |
| first (monthly) table: `RF` | the return on a one-month Treasury bill over the month, % per month |

The lecture's market return is `Mkt-RF` plus `RF`. The lecture's interest rate at the end of month n is measured from the `RF` of month n + 1, because a bill's return
over a month is, to a close approximation, fixed when the bill is bought, at the end of the month before. To state it
per year, the `RF` is multiplied by 365 and divided by the number of days in its month. The change in the interest rate
during month n is this interest rate at the end of month n minus the one at the end of month n - 1. Two features of the
file limit how exactly the series tracks a quoted interest rate: `RF` is rounded to 0.01% per month, which is
approximately 0.12 percentage points per year, and from June 2024 it is the return on an index of one-month bills (the
file's header). The lecture uses the months from July 1954 to December 2025, so the last change uses the `RF` of January
2026. French rebuilds the file every month, which adds months and can revise earlier ones, so a fresh download with
`python code/get_data.py` may change Table 1 slightly.

## Numbers copied from Bernanke and Kuttner (2005)

`table_ii.csv` holds the paper's Table II: regressions of the one-day return on the stock market (the CRSP
value-weighted return, in percent) on the anticipated and unanticipated parts of the change in the federal funds rate
target (in percentage points). The paper's regressions on the whole change, columns (a) and (c), are not copied.

| Column | Meaning |
|---|---|
| `sample` | `all_days`: the paper's full sample of 131 days from June 1989 through December 2002 (column (b)); `excluding_six_days`: the same without six days that the paper flags as having an unusually large influence on the estimates (column (d)) |
| `observations` | number of days |
| `regressor` | `expected_change` and `surprise_change`: the anticipated and unanticipated parts of the change, together in one regression |
| `estimate` | the estimated coefficient |
| `t_absolute` | the t-statistic as the paper prints it, without its sign |

The 131 days are the days on which the target changed and the days of meetings of the Federal Open Market Committee,
without September 17, 2001, which the paper excludes (p. 1225). The paper computes the unanticipated part of a change
from the change, on the day, in the rate implied by the federal funds futures contract of the current month, scaled up
by the number of days in the month divided by the number of days that remain (its Equation (1), p. 1224).
