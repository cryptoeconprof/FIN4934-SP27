"""Figure 1 of Lecture 8: the payment that a firm promises on a bond and on a bank loan.

Plots Equations (2) and (4) of the handout section "What Makes Banks Special", which follows a simplified version of
Diamond (1991) in which each firm borrows only once. A firm borrows L. A good firm has a safe project, which pays X. A
bad firm has a risky project, which pays Y with probability PI and nothing otherwise. The fraction of good firms is q.
Investors in a bond do not screen. A bank spends C on screening each firm that applies, finds out whether the firm is
good or bad, and lends only to a good firm. The horizontal axis runs from 0 to 1. Each payment is drawn only where it is
at most X, the most that a good firm can pay, because the handout considers payments of at most X. As q falls to 0,
the payment on the loan grows without limit, and the payment on the bond rises to L / PI, which is above X. The bond is
therefore cheaper both when q is high and when q is low, and the loan is cheaper in between. When q is close to 0, both
payments are above X, and a good firm can afford neither.
The figure uses no data. The values below only set the scale of the picture, and the vertical axis marks L and X in
place of numbers.

Output   output/loan_or_bond.pdf
Run      python code/figure1_loan_or_bond.py   (from the lecture folder)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

LECTURE = Path(__file__).resolve().parent.parent
L = 1.0      # amount borrowed
X = 2.4      # what the safe project pays
PI = 0.4     # probability that the risky project succeeds
C = 0.15     # what the bank spends on screening a firm

# The handout's conditions are L < X < Y and PI * Y < L. The figure does not use Y. A value of Y that meets both exists
# when X < L / PI.
assert L < X < L / PI


def bond(q):
    """Equation (2)."""
    return L / (q + (1 - q) * PI)


def loan(q):
    """Equation (4)."""
    return L + C / q


first_bond = (L / X - PI) / (1 - PI)               # the q at which the payment on the bond is equal to X
first_loan = C / (X - L)                           # the q at which the payment on the loan is equal to X
q_bond = np.linspace(first_bond, 1, 1_000_001)
q_loan = np.linspace(first_loan, 1, 1_000_001)
assert first_bond < first_loan                     # wherever the loan is drawn, the bond is drawn too
cheaper = loan(q_loan) < bond(q_loan)
low, high = q_loan[1:][cheaper[1:] != cheaper[:-1]]          # the payments are equal exactly twice (or this line fails)
assert (cheaper == ((q_loan >= low) & (q_loan < high))).all()             # the loan is cheaper only between the two
print(f"the bond is drawn from q = {first_bond:.3f}, the loan from q = {first_loan:.3f}, "
      f"and the two payments are equal at q = {low:.3f} and q = {high:.3f}")

fig, ax = plt.subplots(figsize=(5.2, 2.7))
ax.plot(q_bond[::2500], bond(q_bond[::2500]), color="black", linewidth=2)
ax.plot(q_loan[::2500], loan(q_loan[::2500]), color="black", linewidth=2, linestyle="--")
ax.axhline(X, color="gray", linewidth=0.8, linestyle=":")
for q in (low, high):
    ax.plot([q, q], [0.90, X], color="gray", linewidth=0.8, linestyle=":")
ax.text(0.40, 1.68, "Bond", ha="left")
ax.text(0.30, 1.30, "Bank loan", ha="right")
for left, right, words in [(0, low, "The bond\nis cheaper"), (low, high, "The loan\nis cheaper"), (high, 1, "The bond\nis cheaper")]:
    ax.text((left + right) / 2, X + 0.05, words, ha="center", va="bottom", color="dimgray", fontsize=9)
ax.spines["left"].set_bounds(0.90, X)               # the axis ends at X, so it does not touch the label at the left
ax.set_xlim(0, 1)
ax.set_ylim(0.90, 2.85)
ax.set_xticks([0, 1], ["0", "1"])
ax.set_yticks([L, X], ["$L$", "$X$"])
ax.set_xlabel("Fraction of good firms, $q$")
ax.set_ylabel("Promised payment")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(LECTURE / "output").mkdir(exist_ok=True)
fig.savefig(LECTURE / "output" / "loan_or_bond.pdf", metadata={"CreationDate": None})
