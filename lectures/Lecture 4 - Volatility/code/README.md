# Lecture 4 code

Run every script from the lecture folder (the folder that contains `Lecture 4.tex`), for example
`python code/figure1_daily_returns.py`. Each script reads only from `data/` and writes only to `output/`. All results use
the U.S. stock market's returns from July 1926 to December 2025. The required Python packages are listed in
`requirements.txt` at the top of the repository.

| Script | Produces | Handout item |
|---|---|---|
| `figure1_daily_returns.py` | `output/daily_returns.pdf`, `output/figure1_daily_returns.csv` | Figure 1 and the shares of days quoted beside it |
| `table1_garch_estimates.py` | `output/table1_garch_estimates.tex`, `.csv` | Table 1 |
| `table2_returns_and_volatility.py` | `output/table2_returns_and_volatility.tex`, `.csv` | Table 2 |
| `volatility.py` | (helper) | estimates the GARCH model and builds each month's volatility in the model, its anticipated volatility, and unanticipated volatility, as in the handout's equations; used by the table scripts |
| `french_data.py` | (helper) | reads the market's daily returns and monthly excess returns from French's CSV files; used by the scripts above |
| `get_data.py` | `data/french/*.csv` | re-downloads the stored data from its source |

The handout includes the two tables directly from `output/`, so rerunning a table script updates the handout.
