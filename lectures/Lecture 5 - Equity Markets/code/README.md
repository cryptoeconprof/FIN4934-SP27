# Lecture 5 code

Run every script from the lecture folder (the folder that contains `Lecture 5.tex`), for example `python
code/figure1_leverage_multiplier.py`. Figure 1 needs no data. Tables 1 and 2 and Figure 2 use the banks' share prices,
which are not stored here because their source allows personal use only. The [data guide](../data/README.md) says which
prices they are, how to get them, and what file the script reads. The scripts read only from `data/`, and all but
`get_sec_data.py` write only to `output/`. The required Python packages are listed in `requirements.txt` at the top of
the repository.

| Script | Produces | Handout item |
|---|---|---|
| `get_sec_data.py` | `data/sec/four_banks_2006Q4_2016Q4.csv` | the banks' debt and share counts, which are already stored. Run it only to rebuild the file: `SEC_CONTACT=<your email address> python code/get_sec_data.py`. It lists the figures that were read from the reports by hand and downloads the others from the SEC |
| `figure1_leverage_multiplier.py` | `output/leverage_multiplier.pdf`, `output/figure1_leverage_multiplier.csv` | Figure 1 and the numbers quoted beside it, which are the multiplier and the factor that multiplies the debt-to-equity ratio (uses no data) |
| `tables1_2_figure2_banks.py` | `output/table1_estimates.tex`, `.csv`, `output/table2_crisis.tex`, `.csv`, `output/october_2008_march_2009.csv`, `output/bank_volatility.pdf` | Tables 1 and 2, Figure 2, and the numbers quoted in the section "Equity Volatility in the Financial Crisis" (approximately one minute) |
| `leverage.py` | (helper) | the value of equity as a call option on the firm's assets, and the value of the assets and the leverage multiplier at a given debt-to-equity ratio, as in the handout's equations |
| `structural_garch.py` | (helper) | the four banks' returns and debt-to-equity ratios, and the Structural GARCH model with its maximum likelihood estimates and the standard error of phi |

Details of the estimation that the handout leaves to the code:

- The average volatility of the assets, used in the leverage multiplier, is the square root of 252 omega / (1 - alpha - gamma/2 - beta) per
  year. It takes gains and losses of the same size to be equally likely. The variance of the assets on the first day equals the average.
- Because the multiplier depends only on the debt-to-equity ratio, the code works with the value of the assets divided by the debt. It
  computes the multiplier as delta times assets over equity, which the handout shows is one plus the debt-to-equity ratio times
  exp(-r (T - t)) N(d2).
- Daily returns include dividends. The debt-to-equity ratio of a day uses the share price at the end of the day before and the most recent
  balance sheet (see `data/README.md`).
- `output/table1_estimates.csv` holds the estimates of all five parameters. Table 1 shows phi, its standard error, and the t-statistic of phi = 0.
  The standard errors remain valid when returns are not normally distributed (Bollerslev and Wooldridge, 1992).
