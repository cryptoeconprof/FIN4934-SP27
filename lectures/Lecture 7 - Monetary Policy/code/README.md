# Lecture 7 code

Run every script from the lecture folder (the folder that contains `Lecture 7.tex`), for example
`python code/table1_returns_and_rates.py`. Each script reads only from `data/` and writes only to `output/`. The scripts
need only `numpy` and `pandas`, which are listed in `requirements.txt` at the top of the repository.

| Script | Produces | Handout item |
|---|---|---|
| `table1_returns_and_rates.py` | `output/table1_returns_and_rates.tex`, `.csv` | Table 1 and the estimate quoted beside it |
| `table2_event_study.py` | `output/table2_event_study.tex`, `.csv` | Table 2 and the estimates quoted beside it |
| `french_data.py` | (helper) | reads the market's monthly return and the Treasury bill rate from French's file and builds the change in the interest rate during each month; used by the Table 1 script |
| `get_data.py` | `data/french/F-F_Research_Data_Factors.csv` | re-downloads the stored data from its source |

The handout includes its two tables directly from `output/`, so rerunning a table script updates the handout.

Table 1 is the lecture's own regression. Table 2 contains no new estimates: it presents numbers that are
copied from Bernanke and Kuttner (2005) into `data/bernanke-kuttner-2005/`.
