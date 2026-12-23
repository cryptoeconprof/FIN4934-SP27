# Lecture 2 code

Run every script from the lecture folder (the folder that contains `Lecture 2.tex`), for example
`python code/tables1_2_industry_capm.py`. Each script reads only from `data/` and writes only to `output/`. All results
use monthly data from July 1963 to December 2025. The required Python packages are listed in `requirements.txt` at
the top of the repository.

| Script | Produces | Handout item |
|---|---|---|
| `tables1_2_industry_capm.py` | `output/table1_industry_capm.tex`, `output/table2_industry_tstats.tex`, `output/tables1_2_industry_capm.csv` | Tables 1 and 2 |
| `table3_value_capm.py` | `output/table3_value_capm.tex`, `.csv` | Table 3 |
| `french_data.py` | (helper) | reads the monthly tables of French's CSV files; used by the scripts above |
| `get_data.py` | `data/french/*.csv` | re-downloads the stored data from its source |

The handout includes the three tables directly from `output/`, so rerunning a table script updates the handout.
