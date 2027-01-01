# Lectures

**Reader:** students

| Lecture | Handout | Code | Data |
|---|---|---|---|
| 1. Background Material (estimation, regression, and causal inference) | [PDF](<Lecture 1 - Background Material/Lecture 1.pdf>) | [code](<Lecture 1 - Background Material/code/README.md>) | [data](<Lecture 1 - Background Material/data/README.md>) |
| 2. Risk and Return (the CAPM, estimating and testing alphas, and multi-factor models) | [PDF](<Lecture 2 - Risk and Return/Lecture 2.pdf>) | [code](<Lecture 2 - Risk and Return/code/README.md>) | [data](<Lecture 2 - Risk and Return/data/README.md>) |
| 3. Contingent Claims Pricing (call options, the Black-Scholes formula, delta and vega, implied volatility, and stochastic volatility) | [PDF](<Lecture 3 - Contingent Claims Pricing/Lecture 3.pdf>) | [code](<Lecture 3 - Contingent Claims Pricing/code/README.md>) | [data](<Lecture 3 - Contingent Claims Pricing/data/README.md>) |
| 4. Volatility (stochastic volatility, the GARCH model, maximum likelihood, and volatility and returns) | [PDF](<Lecture 4 - Volatility/Lecture 4.pdf>) | [code](<Lecture 4 - Volatility/code/README.md>) | [data](<Lecture 4 - Volatility/data/README.md>) |
| 5. Equity Markets (equity as a call option, the leverage multiplier, Structural GARCH, and equity volatility in the financial crisis) | [PDF](<Lecture 5 - Equity Markets/Lecture 5.pdf>) | [code](<Lecture 5 - Equity Markets/code/README.md>) | [data](<Lecture 5 - Equity Markets/data/README.md>) |
| 6. Credit Markets (yields and expected returns, the risk premium on corporate bonds, Merton's model, and the credit spread puzzle) | [PDF](<Lecture 6 - Credit Markets/Lecture 6.pdf>) | [code](<Lecture 6 - Credit Markets/code/README.md>) | [data](<Lecture 6 - Credit Markets/data/README.md>) |
| 7. Monetary Policy (interest rates and stock prices, and the effect of unanticipated changes in the interest rate) | [PDF](<Lecture 7 - Monetary Policy/Lecture 7.pdf>) | [code](<Lecture 7 - Monetary Policy/code/README.md>) | [data](<Lecture 7 - Monetary Policy/data/README.md>) |
| 8. Banking (what makes banks special, the information in bank loans, and bank failures and output) | [PDF](<Lecture 8 - Banking/Lecture 8.pdf>) | [code](<Lecture 8 - Banking/code/README.md>) | [data](<Lecture 8 - Banking/data/README.md>) |

See the [syllabus](../syllabus/syllabus.pdf) for the class schedule.

## Folder layout

Each lecture has one folder, `Lecture N - <Topic>/`, with the same layout:

| Path | Contents |
|---|---|
| `Lecture N.pdf`, `Lecture N.tex` | the handout and its source |
| `code/` | one commented Python script per figure or table, named after it (e.g., `figure1_...py`, `tables1_2_...py`), plus, for some lectures, `get_data.py`, which downloads the data; `code/README.md` maps scripts to handout items |
| `data/` | the raw data exactly as downloaded, one subfolder per source; `data/README.md` gives each source, its download date, and the variables used |
| `output/` | figures and tables produced by the scripts; the handout includes them from here |

Run the scripts from the lecture folder, for example `python code/figure1_coin_sampling.py`. Scripts read only
`data/` and write only `output/`, so rerunning a script reproduces the corresponding handout item. The required
Python packages are listed in [requirements.txt](../requirements.txt). All data are public. The option prices of
Lecture 3 are not stored here, because their source allows personal use only: run `python code/get_data.py` in that
lecture's folder to download them, as its [data guide](<Lecture 3 - Contingent Claims Pricing/data/README.md>) explains.
The share prices of Lecture 5 and the monthly series from FRED of Lecture 8 are not stored here either. The data guides of
[Lecture 5](<Lecture 5 - Equity Markets/data/README.md>) and [Lecture 8](<Lecture 8 - Banking/data/README.md>) say what the
data are, where they come from, and which files the scripts read.
