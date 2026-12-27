"""Helper used by the Lecture 3 scripts: the illustrative option drawn in Figures 2, 3, and 4.

These figures use no data. They draw the Black-Scholes formula for one illustrative call option with strike K:
one year to expiration, a volatility of 30%, a risk-free rate of 5%, and no dividends. K is set to 1, so that
prices of the underlying are measured relative to the strike; only its position on the axis matters.
"""
K = 1.0        # the strike
T = 1.0        # time remaining until expiration, in years
SIGMA = 0.30   # volatility
R = 0.05       # risk-free rate
Q = 0.0        # dividend yield
