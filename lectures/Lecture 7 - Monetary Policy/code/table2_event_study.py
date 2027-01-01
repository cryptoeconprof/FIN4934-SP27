"""Table 2 of Lecture 7: the estimates of Bernanke and Kuttner (2005).

Table 2 (handout section "The Causal Effect of the Interest Rate on Stock Prices") reproduces estimates in the paper's
Table II: the responses of the stock market's one-day return to the unanticipated and anticipated parts of the change in
the federal funds rate target, from one regression on both parts. The paper prints each t-statistic without its sign.
This script gives each t-statistic the sign of its estimate, so that it is the estimate divided by its standard error,
as in Lecture 2.

Input    data/bernanke-kuttner-2005/table_ii.csv
Output   output/table2_event_study.tex, output/table2_event_study.csv
Run      python code/table2_event_study.py   (from the lecture folder)
"""
from pathlib import Path

import numpy as np
import pandas as pd

LECTURE = Path(__file__).resolve().parent.parent
PAPER = LECTURE / "data" / "bernanke-kuttner-2005"
(LECTURE / "output").mkdir(exist_ok=True)

event = pd.read_csv(PAPER / "table_ii.csv")
event["t_statistic"] = np.sign(event["estimate"]) * event["t_absolute"]

# One row for each part, with its estimate and t-statistic in each of the two samples.
rows = []
for label, regressor in [("Unanticipated part", "surprise_change"), ("Anticipated part", "expected_change")]:
    cells = [label]
    for sample in ["all_days", "excluding_six_days"]:
        row = event[(event["sample"] == sample) & (event["regressor"] == regressor)].iloc[0]
        cells += [f"${row['estimate']:.2f}$", f"${row['t_statistic']:.2f}$"]
    rows.append(" & ".join(cells) + r" \\")
lines = [r"\begin{tabular}{lcccc}", r"\toprule",
         r" & \multicolumn{2}{c}{All 131 days} & \multicolumn{2}{c}{Excluding outliers} \\",
         r"\cmidrule(lr){2-3} \cmidrule(lr){4-5}",
         r" & Estimate & $t$-statistic & Estimate & $t$-statistic \\", r"\midrule",
         *rows,
         r"\bottomrule", r"\end{tabular}"]
(LECTURE / "output" / "table2_event_study.tex").write_text("\n".join(lines) + "\n")

event.to_csv(LECTURE / "output" / "table2_event_study.csv", index=False, float_format="%.2f")
print(event[["sample", "regressor", "estimate", "t_statistic"]].to_string(index=False))
