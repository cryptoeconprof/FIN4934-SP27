# Lecture 3 code

Run every script from the lecture folder (the folder that contains `Lecture 3.tex`). Figures 1 to 4 and Table 1 need no
data. Figure 5 uses option prices from Yahoo Finance, which are not stored here because their source allows personal use
only. The [data guide](../data/README.md) says which prices they are, how to get them, and what file the script reads.
The scripts read only from `data/` and write only to `output/`. The required Python packages are listed in
`requirements.txt` at the top of the repository.

| Script | Produces | Handout item |
|---|---|---|
| `figure1_payoff.py` | `output/payoff.pdf` | Figure 1 (uses no data) |
| `figure2_black_scholes_price.py` | `output/black_scholes_price.pdf` | Figure 2 (uses no data) |
| `figure3_delta.py` | `output/delta.pdf` | Figure 3 (uses no data) |
| `figure4_vega.py` | `output/vega.pdf` | Figure 4 (uses no data) |
| `table1_price_by_volatility.py` | `output/table1_price_by_volatility.tex`, `.csv` | Table 1 (uses no data) |
| `figure5_implied_volatility.py` | `output/implied_volatility.pdf`, `output/figure5_implied_volatility.csv` | Figure 5 and the implied volatilities quoted in the section "Implied Volatility" |
| `black_scholes.py` | (helper) | the Black-Scholes call price, delta, vega, and implied volatility, as in the handout's equations; used by the figure scripts |
| `inputs.py` | (helper) | the inputs shared by every option in the data: index level, time to expiration, risk-free rate, dividend yield |
| `illustration.py` | (helper) | the illustrative option of Figures 2, 3, and 4 and Table 1 (one year, volatility 30%, rate 5%, no dividends) |
