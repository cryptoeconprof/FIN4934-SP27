"""Table 2 of Lecture 6: the calibration of Merton's model to the firms of each rating.

For each rating, the inputs D / A_t, sigma_A, and mu_A solve the three calibration equations of the handout section "The
Credit Spread Puzzle", so that the model matches the leverage ratio, the default rate, and the risk premium on the equity in
the data. The last column is the risk premium on the bond that the model then implies.

Input    data/huang-huang-2012/ten_year_bonds.csv
Output   output/table2_calibration.tex and output/table2_calibration.csv
Run      python code/table2_calibration.py   (from the lecture folder)
"""
from credit_data import LECTURE, calibrated_bonds

bonds = calibrated_bonds()

columns = {"leverage_ratio": (r"$B_t/A_t$", 2), "default_rate_10y": (r"$p$", 2), "equity_premium": (r"$\mu_E - r$", 2),
           "face_value_to_assets": (r"$D/A_t$", 2), "asset_volatility": (r"$\sigma_A$", 1), "asset_return": (r"$\mu_A$", 1),
           "risk_premium_model": (r"$\mu - r$", 2)}
lines = [r"\begin{tabular}{l" + "c" * len(columns) + "}", r"\toprule",
         r"& \multicolumn{3}{c}{Data} & \multicolumn{3}{c}{Inputs} & Model \\",
         r"\cmidrule(lr){2-4} \cmidrule(lr){5-7} \cmidrule(lr){8-8}",
         r"& Leverage & Default & Equity risk & Face value & Volatility & Expected return & Bond risk \\",
         r"& ratio, & rate, & premium, & to assets, & of assets, & on assets, & premium, \\",
         "Rating & " + " & ".join(symbol for symbol, _ in columns.values()) + r" \\", r"\midrule"]
for _, bond in bonds.iterrows():
    lines.append(bond["rating"] + " & "
                 + " & ".join(f"{bond[column]:.{digits}f}" for column, (_, digits) in columns.items()) + r" \\")
lines += [r"\bottomrule", r"\end{tabular}"]
(LECTURE / "output").mkdir(exist_ok=True)
(LECTURE / "output" / "table2_calibration.tex").write_text("\n".join(lines) + "\n")

table = bonds[["rating", *columns, "price_model", "expected_payment_model"]]
table.to_csv(LECTURE / "output" / "table2_calibration.csv", index=False, float_format="%.4f")
print(table.round(4).to_string(index=False))
