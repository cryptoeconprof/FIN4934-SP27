"""Table 1 of Lecture 6: the expected return and the risk premium of ten-year corporate bonds, by rating.

The expected return is computed from the yield, the default rate, and the recovery rate of each rating, and the risk
premium is the expected return minus the Treasury yield (handout section "The Risk Premium on Corporate Bonds").

Input    data/huang-huang-2012/ten_year_bonds.csv
Output   output/table1_risk_premium.tex and output/table1_risk_premium.csv
Run      python code/table1_risk_premium.py   (from the lecture folder)
"""
from credit_data import LECTURE, ten_year_bonds

bonds = ten_year_bonds()

columns = {"yield": "Yield, $y$", "default_rate_10y": "Default rate, $p$",
           "expected_return": r"Expected return, $\mu$", "risk_premium": r"Risk premium, $\mu - r$"}
lines = [r"\begin{tabular}{l" + "c" * len(columns) + "}", r"\toprule",
         "Rating & " + " & ".join(columns.values()) + r" \\", r"\midrule"]
for _, bond in bonds.iterrows():
    lines.append(bond["rating"] + " & " + " & ".join(f"{bond[column]:.2f}" for column in columns) + r" \\")
lines += [r"\bottomrule", r"\end{tabular}"]
(LECTURE / "output").mkdir(exist_ok=True)
(LECTURE / "output" / "table1_risk_premium.tex").write_text("\n".join(lines) + "\n")

table = bonds[["rating", "yield", "default_rate_10y", "recovery_rate", "expected_return", "treasury_yield",
               "risk_premium"]]
table.to_csv(LECTURE / "output" / "table1_risk_premium.csv", index=False, float_format="%.4f")
print(table.round(2).to_string(index=False))
