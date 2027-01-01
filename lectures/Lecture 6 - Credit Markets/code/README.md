# Lecture 6 code

Run every script from the lecture folder (the folder that contains `Lecture 6.tex`), for example
`python code/table1_risk_premium.py`. The scripts read only `data/` and write only to `output/`. The required Python
packages are listed in `requirements.txt` at the top of the repository.

| Script | Produces | Handout item |
|---|---|---|
| `table1_risk_premium.py` | `output/table1_risk_premium.tex`, `output/table1_risk_premium.csv` | Table 1 |
| `figure1_merton_premium.py` | `output/merton_premium.pdf`, `output/figure1_merton_premium.csv` | Figure 1 and the values quoted beside it |
| `table2_calibration.py` | `output/table2_calibration.tex`, `output/table2_calibration.csv` | Table 2 and the price and expected payment quoted for a Baa bond in the model |
| `figure2_model_premium.py` | `output/model_premium.pdf`, `output/figure2_model_premium.csv` | Figure 2 |
| `credit_data.py` | (helper) | reads the data and computes yields, expected returns, and risk premia; used by the scripts for Tables 1 and 2 and Figure 2 |
| `merton.py` | (helper) | the equations of Merton's model and its calibration; used by `credit_data.py` and the script for Figure 1 |
