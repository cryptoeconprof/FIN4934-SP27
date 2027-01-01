# Lecture 8 data

The numbers copied from papers and from the Federal Reserve's publications are stored here. The seven monthly series from
FRED are not. They are listed below, each with a link to its page.

| Folder | Contents | Source | Used by |
|---|---|---|---|
| `james-1987/` | `table_4.csv`, numbers copied by hand on 2026-12-29 | James, Christopher (1987), "Some Evidence on the Uniqueness of Bank Loans", *Journal of Financial Economics* 19(2): 217-235, Table 4 (p. 225) | Table 1 of the handout |
| `fred/` (not stored here) | seven monthly series (below) | FRED, Federal Reserve Bank of St. Louis, <https://fred.stlouisfed.org>; downloaded 2026-12-28 | `code/interwar.py` (Figure 2 and Table 2) |
| `failing-banks/` | `bulletin_1937.csv` and `yearly_1937_1941.csv`, deposits of the banks that failed, in thousands of dollars, copied by hand on 2026-12-28 | *Federal Reserve Bulletin*, September 1937, Table 13, and *Banking and Monetary Statistics*, 1943, Table 66, both on <https://fraser.stlouisfed.org> | `code/interwar.py` |
| `bernanke-1983/` | `table_2_equation_3.csv`, numbers copied by hand on 2026-12-29, and `table_1_industrial_production.csv`, his index of industrial production for July 1929 to March 1933 (1935-39 = 100), copied on 2026-12-31 | Bernanke, Ben S. (1983), "Nonmonetary Effects of the Financial Crisis in the Propagation of the Great Depression", *American Economic Review* 73(3): 257-276, Table 2, Equation (3) (p. 269) and Table 1 (p. 262) | `code/table2_bank_failures.py` |

## Series from FRED (`fred/`)

The scripts read each series from a file in `data/fred/` that is named by the series, for example `data/fred/INDPRO.csv`.
The file is the series in FRED's CSV format: one row for each month, with the date in the first column and the value in the
second. FRED can revise a series, so results from a later copy can differ slightly from the handout.

| Series | Meaning |
|---|---|
| [`INDPRO`](https://fred.stlouisfed.org/series/INDPRO) | industrial production, seasonally adjusted (an index) |
| [`M1474AUSM027SNBR`](https://fred.stlouisfed.org/series/M1474AUSM027SNBR) | the money supply M1, seasonally adjusted, in billions of dollars |
| [`PPIACO`](https://fred.stlouisfed.org/series/PPIACO) | wholesale prices of all goods (an index) |
| [`M09039USM144NNBR`](https://fred.stlouisfed.org/series/M09039USM144NNBR) | deposits of the banks that failed in the month, in millions of dollars, January 1921 to February 1933 |
| [`M0933AUSM144NNBR`](https://fred.stlouisfed.org/series/M0933AUSM144NNBR), [`M0933BUSM144NNBR`](https://fred.stlouisfed.org/series/M0933BUSM144NNBR), [`M0933CUSM144NNBR`](https://fred.stlouisfed.org/series/M0933CUSM144NNBR) | debts of the businesses that failed in the month, in millions of dollars. The source changed its definition twice, so there are three overlapping series |

- FRED's bank series ends in February 1933. The Bulletin gives the months from January 1933 to December 1936. For 1937 to 1941, the
  stored source gives only the total of each year, which `code/interwar.py` spreads evenly over the months. These totals are small.
  The largest, for 1939, is $35 million.
- For March 1933, the deposits are those of the banks that had not been allowed to reopen by the middle of that year.

## How to get the series from FRED

FRED's terms allow downloads for personal, non-commercial use but do not allow stored copies to be shared. For each
series in the table above:

1. Open the series' page with its link, select **Max** for the date range, and select **Download**, then **CSV (data)**.
2. Save the file as `data/fred/` followed by the series' name, for example `data/fred/INDPRO.csv`.

With the seven files in place, the scripts for Figure 2 and Table 2 run as they are.
