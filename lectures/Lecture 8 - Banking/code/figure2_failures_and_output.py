"""Figure 2 of Lecture 8: bank failures and output, July 1929 to February 1933.

The upper panel shows the deposits of the banks that failed in each month, at 1926 prices: the deposits in dollars
divided by the wholesale price index, which is equal to 1 on average in 1926. The lower panel shows industrial
production, set to 100 in July 1929 (handout section "Bank Failures and Output"). The figure ends in the month before
the government closed every bank in the country for several days.

Data     data/fred/ (not stored here; see data/README.md), read by code/interwar.py
Output   output/failures_and_output.pdf and output/figure2_failures_and_output.csv
Run      python code/figure2_failures_and_output.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib.pyplot as plt

from interwar import monthly

LECTURE = Path(__file__).resolve().parent.parent

data = monthly().loc["1929-07":"1933-02", ["banks", "prices", "production"]]
data["banks"] = data["banks"] / data["prices"]                       # millions of dollars at 1926 prices
data = data.drop(columns="prices")
data["production"] = 100 * data["production"] / data.loc["1929-07", "production"]
dates = data.index.to_timestamp()

fig, (top, bottom) = plt.subplots(2, 1, figsize=(6.0, 3.7), sharex=True)
top.bar(dates, data["banks"], width=22, color="gray")
top.set_ylabel("Millions of dollars\nat 1926 prices")
top.set_title("Bank failures: deposits of the banks that failed in the month", fontsize=10, loc="left")
bottom.plot(dates, data["production"], color="black", linewidth=2)
bottom.set_ylim(40, 105)
bottom.set_ylabel("July 1929 = 100")
bottom.set_title("Output: industrial production", fontsize=10, loc="left")
for ax in (top, bottom):
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "failures_and_output.pdf", metadata={"CreationDate": None})
data.to_csv(LECTURE / "output" / "figure2_failures_and_output.csv", float_format="%.2f", index_label="month")
print(data.round(1).to_string())
print(f"Rise in October 1931: {data['banks'].diff()['1931-10']:.0f} million dollars at 1926 prices")
