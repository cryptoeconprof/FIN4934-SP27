# Lecture 6 data

`huang-huang-2012/ten_year_bonds.csv` holds numbers for ten-year bonds of six credit ratings, copied by hand on December
27 and 30, 2026 from Table 1 of Huang, Jing-Zhi, and Ming Huang (2012), "How Much of the Corporate-Treasury Yield Spread
Is Due to Credit Risk?", *Review of Asset Pricing Studies* 2(2): 153-202. All numbers except `rating` are in percent, and
spreads are in percent per year.

| Column | Meaning | Source in the paper |
|---|---|---|
| `rating` | Moody's credit rating | Table 1, column 1 |
| `leverage_ratio` | average market value of debt divided by the value of the firm's assets (Standard & Poor's) | Table 1, column 2 |
| `equity_premium` | risk premium on the firms' equity, per year; the authors' estimate from the leverage ratio, based on the regression results of Bhandari (1988) | Table 1, column 3 |
| `default_rate_10y` | fraction of bonds that defaulted within ten years, 1973 to 1998 (Moody's) | Table 1, column 6 |
| `recovery_rate` | average fraction of the promised amount that investors recovered in default (Moody's); one number for all ratings | Table 1, column 7 |
| `observed_spread` | average yield minus the yield of a Treasury bond of similar maturity: January 1973 to December 1993 for Aaa to Baa, and from a separate study for Ba and B | Table 1, column 9 |

The paper reports spreads, not yields. The scripts add them to a Treasury yield of 8%, the interest rate that the paper uses (p. 168),
which is set in `code/merton.py`.
