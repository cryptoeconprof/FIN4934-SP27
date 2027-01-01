"""Figure 2 of Lecture 6: the risk premium on ten-year corporate bonds in Merton's model and in the data, by rating.

The risk premium in the data is that of Table 1. The risk premium in the model is that of Table 2, from the inputs that match
the firms of each rating (handout section "The Credit Spread Puzzle").

Input    data/huang-huang-2012/ten_year_bonds.csv
Output   output/model_premium.pdf and output/figure2_model_premium.csv
Run      python code/figure2_model_premium.py   (from the lecture folder)
"""
import matplotlib.pyplot as plt
import numpy as np

from credit_data import LECTURE, calibrated_bonds

bonds = calibrated_bonds()

fig, ax = plt.subplots(figsize=(6.2, 2.4))
place = np.arange(len(bonds))
width = 0.32
for shift, column, label, color in [(-0.5, "risk_premium_model", "Model", "gray"),
                                    (0.5, "risk_premium", "Data", "black")]:
    ax.bar(place + shift * (width + 0.02), bonds[column], width, color=color, label=label)
ax.set_xticks(place, bonds["rating"])
ax.set_xlabel("Rating")
ax.set_ylabel("Risk premium on the bond\n(% per year)")
ax.legend(frameon=False, loc="upper left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "model_premium.pdf", metadata={"CreationDate": None})

table = bonds[["rating", "risk_premium_model", "risk_premium"]]
table.to_csv(LECTURE / "output" / "figure2_model_premium.csv", index=False, float_format="%.4f")
print(table.round(3).to_string(index=False))
