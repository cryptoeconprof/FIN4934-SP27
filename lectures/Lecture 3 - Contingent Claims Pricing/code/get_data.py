"""Download the data for Lecture 3: option prices from Yahoo Finance and the Treasury yield from FRED.

The data are the closing prices on December 1, 2026 of the S&P 500 index (SPX) options that expire on
September 17, 2027, together with the index's own closing level that day. Because the date and the
contracts are fixed, everyone who runs this script gets the same data, whenever they run it (as long as
the contracts are still listed, that is, before September 17, 2027).

Yahoo Finance's data are for personal use only, so they cannot be posted in this repository. Each user
downloads them with this script, exactly as the instructor did.

Steps
  1. Ask Yahoo for the list of SPX options expiring on EXPIRATION (calls and puts, every strike).
  2. Download each contract's daily prices for DATE. Contracts with no price that day (for example,
     strikes listed later) are left out.
  3. Download the S&P 500 index's closing level for DATE.
  4. Download the one-year Treasury yield (FRED series DGS1), which is public and is stored in data/fred/.

Output   data/yahoo/spx_options_20261201_exp20270917.csv, one row per contract, with columns
             contractSymbol  Yahoo's identifier for the contract
             type            "call" or "put"
             strike          strike price, in index points
             expiration      expiration date
             date            the pricing date
             Open, High, Low, Close, Volume
                             the contract's daily prices that day as Yahoo reports them (Close is the price
                             of the last trade of the day; Volume is the number of contracts traded)
             index_close     the S&P 500 index's closing level that day
         data/fred/DGS1.csv, the daily one-year Treasury constant-maturity yield, in percent, as downloaded
Source   Yahoo Finance, through the yfinance package (https://github.com/ranaroussos/yfinance);
         FRED, Federal Reserve Bank of St. Louis (https://fred.stlouisfed.org/series/DGS1)
Run      python code/get_data.py   (from the lecture folder)
"""
from pathlib import Path

import logging
import urllib.request

import pandas as pd
import yfinance as yf

DATE = "2026-12-01"          # pricing date: the first business day of December 2026
NEXT_DAY = "2026-12-02"      # Yahoo's end date is exclusive
EXPIRATION = "2027-09-17"    # the options' expiration date
TARGET = Path(__file__).resolve().parent.parent / "data" / "yahoo"
logging.getLogger("yfinance").setLevel(logging.CRITICAL)  # silence notices about contracts with no price that day

# Step 1: the contracts.
chain = yf.Ticker("^SPX").option_chain(EXPIRATION)
contracts = pd.concat([chain.calls.assign(type="call"), chain.puts.assign(type="put")])
contracts = contracts[["contractSymbol", "type", "strike"]].reset_index(drop=True)

# Step 2: each contract's prices on DATE, requested in batches.
rows = []
symbols = contracts["contractSymbol"].tolist()
for start in range(0, len(symbols), 100):
    batch = symbols[start:start + 100]
    prices = yf.download(batch, start=DATE, end=NEXT_DAY, group_by="ticker", auto_adjust=False,
                         progress=False, threads=True)
    for symbol in batch:
        if symbol not in prices.columns.get_level_values(0):
            continue
        day = prices[symbol].dropna(how="all")
        if len(day) == 1:
            rows.append({"contractSymbol": symbol, **day.iloc[0][["Open", "High", "Low", "Close", "Volume"]].to_dict()})
data = contracts.merge(pd.DataFrame(rows), on="contractSymbol")
data.insert(3, "expiration", EXPIRATION)
data.insert(4, "date", DATE)

# Step 3: the index's closing level on DATE.
index = yf.Ticker("^SPX").history(start=DATE, end=NEXT_DAY, auto_adjust=False)
data["index_close"] = float(index["Close"].iloc[0])

data = data.sort_values(["type", "strike"]).reset_index(drop=True)
TARGET.mkdir(parents=True, exist_ok=True)
path = TARGET / "spx_options_20261201_exp20270917.csv"
data.to_csv(path, index=False)
print(f"Wrote {len(data)} of {len(contracts)} listed contracts to {path}")
print(f"S&P 500 index close on {DATE}: {data['index_close'].iloc[0]:.2f}")

# Step 4: the one-year Treasury yield from FRED (public data, stored in the repository).
fred = TARGET.parent / "fred"
fred.mkdir(parents=True, exist_ok=True)
raw = urllib.request.urlopen("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS1", timeout=60).read()
(fred / "DGS1.csv").write_bytes(raw)
print(f"Wrote {fred / 'DGS1.csv'}")
