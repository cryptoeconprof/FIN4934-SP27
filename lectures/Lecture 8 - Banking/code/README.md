# Lecture 8 code

Run every script from the lecture folder (the folder that contains `Lecture 8.tex`), for example `python
code/figure1_loan_or_bond.py`. Figure 1 needs no data. Figure 2 and Table 2 use monthly series from FRED, which are not
stored here. The [data guide](../data/README.md) names the series, explains how to get them, and names the files that
the scripts read. The scripts read only from `data/` and write only to `output/`. They need only `numpy`, `pandas`, and
`matplotlib`, which are listed in `requirements.txt` at the top of the repository.

| Script | Produces | Handout item |
|---|---|---|
| `figure1_loan_or_bond.py` | `output/loan_or_bond.pdf` | Figure 1 (uses no data; the values in the script only set the scale, and the vertical axis marks $L$ and $X$ in place of numbers). The horizontal axis runs from 0 to 1, and each payment is drawn only where it is at most $X$ |
| `figure2_failures_and_output.py` | `output/failures_and_output.pdf`, `output/figure2_failures_and_output.csv` | Figure 2 and the numbers quoted beside it |
| `table2_bank_failures.py` | `output/table2_bank_failures.tex`, `.csv`, `output/table2_bernanke_production.csv` | Table 2 and the numbers quoted beside it |
| `interwar.py` | (helper) | reads output, money, prices, and the failures of banks and firms for 1919 to 1941, by month |

Table 1 has no script: its numbers are those of James (1987), in `data/james-1987/table_4.csv`. `output/` holds every file
in the table above except `figure2_failures_and_output.csv`, which repeats the monthly series from FRED. The script for
Figure 2 writes it.

The handout includes Table 2 directly from `output/`, so rerunning its script updates the handout.

Details of the estimation that the handout leaves to the code:

- **Table 2.** Growth is 100 times the change in the logarithm. The regression that predicts money growth has a constant and
  uses the months from June 1919 to December 1941. The t-statistics of our estimates use the heteroskedasticity-robust standard
  errors of White (1980) with the small-sample adjustment HC1, as in Lecture 2. Bernanke's are as printed in his table. `output/table2_bank_failures.csv` holds the estimates of all ten parameters.
  Bernanke (1983) states growth as a fraction and failures in millions of dollars, so the script multiplies his estimates
  for failures by 10,000. The handout's table shows only the two estimates for the deposits of failed banks.
- **Bernanke's industrial production beside Table 2.** The handout quotes our estimates with the values that Bernanke prints for July
  1929 to March 1933 in place of FRED's. The growth of output from August 1929 to March 1933 is computed within his values, and
  every other month and series stay the same. The new values enter both steps, because past growth of output also predicts money
  growth. `output/table2_bernanke_production.csv` holds the estimates of all ten parameters.
- **March 1933 in Table 2.** The government closed every bank for several days in that month. The deposits are those of the banks
  that had not been allowed to reopen by the end of June, and `interwar.py` counts them at 15% of their value, as Bernanke (1983,
  p. 270) does.
- **Figure 2.** The deposits of failed banks are divided by the wholesale price index, which `interwar.py` sets to 1 on average in
  1926, so they are in millions of dollars at 1926 prices.
