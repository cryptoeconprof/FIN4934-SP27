# Lecture 1 data

| Folder | Contents | Source | Used by |
|---|---|---|---|
| `levitt-1997/` | `crime2.dta` (Stata format, one row per city-year, 59 large U.S. cities, 1960-1992) | Levitt (1997, *American Economic Review*) data with McCrary's mayoral election dates, from McCrary's public replication archive, <https://eml.berkeley.edu/replications/mccrary/mccrary.zip>, file `data/crime2.dta`; downloaded 2026-12-15 | `code/tables1_2_police_crime.py` (Tables 1 and 2) |

The coin-flip figures use no data: their probabilities are computed and their flips are simulated.

## Variables used from `crime2.dta`

| Variable | Meaning |
|---|---|
| `city`, `name` | city identifier and name |
| `year` | year |
| `sworn` | sworn police officers employed by the city on November 1 of the year (FBI Uniform Crime Reports) |
| `citypop` | city population |
| `murder`, `rape`, `robbery`, `assault` | reported violent crimes of each type in the year (FBI Uniform Crime Reports) |

`variables_levitt.txt` is Levitt's own description of every variable; `readme_mccrary.txt` is McCrary's note on the
file. To re-download the file from the source, run `python code/get_data.py` from the lecture folder.
