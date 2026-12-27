# Lectures

**Reader:** students

| Lecture | Handout | Code | Data |
|---|---|---|---|
| 1. Background Material (estimation, regression, and causal inference) | [PDF](<Lecture 1 - Background Material/Lecture 1.pdf>) | [code](<Lecture 1 - Background Material/code/README.md>) | [data](<Lecture 1 - Background Material/data/README.md>) |
| 2. Risk and Return (the CAPM, estimating and testing alphas, and multi-factor models) | [PDF](<Lecture 2 - Risk and Return/Lecture 2.pdf>) | [code](<Lecture 2 - Risk and Return/code/README.md>) | [data](<Lecture 2 - Risk and Return/data/README.md>) |
| 3. Contingent Claims Pricing (call options, the Black-Scholes formula, delta and vega, implied volatility, and stochastic volatility) | [PDF](<Lecture 3 - Contingent Claims Pricing/Lecture 3.pdf>) | [code](<Lecture 3 - Contingent Claims Pricing/code/README.md>) | [data](<Lecture 3 - Contingent Claims Pricing/data/README.md>) |
| 4. Volatility (stochastic volatility, the GARCH model, maximum likelihood, and volatility and returns) | [PDF](<Lecture 4 - Volatility/Lecture 4.pdf>) | [code](<Lecture 4 - Volatility/code/README.md>) | [data](<Lecture 4 - Volatility/data/README.md>) |

See the [syllabus](../syllabus/syllabus.pdf) for the class schedule.

## Folder layout

Each lecture has one folder, `Lecture N - <Topic>/`, with the same layout:

| Path | Contents |
|---|---|
| `Lecture N.pdf`, `Lecture N.tex` | the handout and its source |
| `code/` | one commented Python script per figure or table, named after it (e.g., `figure1_...py`, `tables1_2_...py`), plus `get_data.py` when the lecture uses downloaded data; `code/README.md` maps scripts to handout items |
| `data/` | the raw data exactly as downloaded, one subfolder per source; `data/README.md` gives each source, its download date, and the variables used |
| `output/` | figures and tables produced by the scripts; the handout includes them from here |

Run the scripts from the lecture folder, for example `python code/figure1_coin_sampling.py`. Scripts read only
`data/` and write only `output/`, so rerunning a script reproduces the corresponding handout item. The required
Python packages are listed in [requirements.txt](../requirements.txt). All data are public. The option prices of
Lecture 3 are not stored here, because their source allows personal use only: run `python code/get_data.py` in that
lecture's folder to download them, as its [data guide](<Lecture 3 - Contingent Claims Pricing/data/README.md>) explains.
