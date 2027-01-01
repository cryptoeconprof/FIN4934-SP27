"""Build data/sec/four_banks_2006Q4_2016Q4.csv: the four banks' total liabilities and shares outstanding, by quarter.

The figures come from the banks' quarterly (10-Q) and annual (10-K) reports to the U.S. Securities and Exchange Commission
(SEC), as first filed. They reach the file in two ways.

  1. Reports filed before the SEC began to collect the banks' figures as structured data, and the few later quarters that the
     structured data lack: the figures were read from the reports and are listed in REPORTS below. To open a report, search
     for its accession number at https://www.sec.gov/edgar/search/.
  2. All other quarters: this script downloads the figures from the SEC's structured data (data.sec.gov).

Four entries need a word of explanation.
  - Citigroup's annual reports for 2006 to 2008 give the shares outstanding as shares issued minus shares that the bank holds
    itself, so REPORTS lists the difference.
  - Citigroup's row for July 30, 2009 adds to the June count the 17,372 million shares that it issued, or agreed to issue,
    between July 23 and July 30, 2009, as listed in its report for June 2009.
  - Citigroup's report for March 2009 gives a rounded share count, 5,512,800,000.
  - Wells Fargo's share count in its annual report for 2009 is read from the report's cover.

The SEC asks everyone who downloads its data with a program to give a contact email address. Set yours before you run the
script. It is sent only to the SEC and is not saved.

Output   data/sec/four_banks_2006Q4_2016Q4.csv (columns described in data/README.md)
Run      SEC_CONTACT=<your email address> python code/get_sec_data.py   (from the lecture folder)
"""
import csv
import json
import os
import time
import urllib.request
from datetime import date
from pathlib import Path

TARGET = Path(__file__).resolve().parent.parent / "data" / "sec" / "four_banks_2006Q4_2016Q4.csv"
COLUMNS = ["firm", "date", "total_liabilities", "shares_outstanding", "shares_date", "form", "accession"]
SEC_NUMBER = {"BAC": 70858, "C": 831001, "JPM": 19617, "WFC": 72971}      # the SEC's identifier of each bank
FIRST = {"BAC": "2009-06-30", "C": "2009-09-30", "JPM": "2009-06-30", "WFC": "2009-06-30"}   # first quarter downloaded
LAST = "2016-12-31"

# Total liabilities in millions of dollars, and shares outstanding, as read from the reports.
REPORTS = """
BAC,2006-12-31,1324465,4472315428,"February 26, 2007",10-K,0001193125-07-042036
BAC,2007-03-31,1367301,4437771404,"April 30, 2007",10-Q,0001193125-07-108222
BAC,2007-06-30,1398608,4437353406,"July 31, 2007",10-Q,0001193125-07-175583
BAC,2007-09-30,1440253,4438318140,"October 31, 2007",10-Q,0001193125-07-242080
BAC,2007-12-31,1568943,4442228781,"February 25, 2008",10-K,0001193125-08-041665
BAC,2008-03-31,1580193,4452783993,"April 30, 2008",10-Q,0001193125-08-107941
BAC,2008-06-30,1554184,4560112687,"July 31, 2008",10-Q,0001193125-08-170071
BAC,2008-09-30,1670138,5017579321,"October 31, 2008",10-Q,0001193125-08-228086
BAC,2008-12-31,1640891,6401387626,"February 25, 2009",10-K,0001193125-09-041126
BAC,2009-03-31,2082414,6402966457,"April 30, 2009",10-Q,0001193125-09-103338
BAC,2011-03-31,2043656,10132963189,"April 30, 2011",10-Q,0000950123-11-045620
BAC,2011-06-30,2039143,10134295342,"July 31, 2011",10-Q,0000950123-11-072937
C,2006-12-31,1764535,4911993785,"December 31, 2006",10-K,0001193125-07-038505
C,2007-03-31,1898883,4946439087,"March 31, 2007",10-Q,0001047469-07-003703
C,2007-06-30,2093112,4974552734,"June 30, 2007",10-Q,0001104659-07-058831
C,2007-09-30,2231153,4981134274,"September 30, 2007",10-Q,0001047469-07-008376
C,2007-12-31,2074033,4994581518,"December 31, 2007",10-K,0001193125-08-036445
C,2008-03-31,2071629,5249833103,"March 31, 2008",10-Q,0001047469-08-005768
C,2008-06-30,1963980,5445393308,"June 30, 2008",10-Q,0001047469-08-008604
C,2008-09-30,1924069,5449539904,"September 30, 2008",10-Q,0001047469-08-011506
C,2008-12-31,1796840,5450068088,"December 31, 2008",10-K,0001193125-09-041237
C,2009-03-31,1676651,5512800000,"March 31, 2009",10-Q,0001047469-09-005290
C,2009-06-30,1694365,5507716974,"June 30, 2009",10-Q,0001047469-09-007400
C,2009-07-30,1694365,22879716974,"July 30, 2009",10-Q,0001047469-09-007400
JPM,2006-12-31,1235730,3473349593,"January 31, 2007",10-K,0000950123-07-003015
JPM,2007-03-31,1291214,3416114978,"April 30, 2007",10-Q,0000950123-07-007195
JPM,2007-06-30,1338831,3383895701,"July 31, 2007",10-Q,0000950123-07-011115
JPM,2007-09-30,1359597,3359043795,"October 31, 2007",10-Q,0000950123-07-015226
JPM,2007-12-31,1438926,3396539059,"January 31, 2008",10-K,0001193125-08-043536
JPM,2008-03-31,1517235,3426631526,"April 30, 2008",10-Q,0000950123-08-005523
JPM,2008-06-30,1642494,3437039645,"July 31, 2008",10-Q,0000950123-08-009300
JPM,2008-09-30,2105626,3732357534,"October 31, 2008",10-Q,0000950123-08-014621
JPM,2008-12-31,2008168,3757923192,"January 31, 2009",10-K,0000950123-09-003840
JPM,2009-03-31,1908994,3759160375,"April 30, 2009",10-Q,0000950123-09-008271
WFC,2006-12-31,436120,3378619486,"January 31, 2007",10-K,0000950134-07-004518
WFC,2007-03-31,439766,3339747324,"April 30, 2007",10-Q,0000950134-07-010415
WFC,2007-06-30,492564,3342457892,"July 31, 2007",10-Q,0000950134-07-016974
WFC,2007-09-30,500989,3354374522,"October 31, 2007",10-Q,0000950134-07-022973
WFC,2007-12-31,527814,3296806740,"January 31, 2008",10-K,0000950134-08-003822
WFC,2008-03-31,547062,3302624899,"April 30, 2008",10-Q,0000950134-08-009056
WFC,2008-06-30,561110,3308961432,"July 31, 2008",10-Q,0000950134-08-014705
WFC,2008-09-30,575404,3325244156,"October 27, 2008",10-Q,0000950134-08-018788
WFC,2008-12-31,1210555,4237777218,"January 31, 2009",10-K,0000950134-09-003967
WFC,2009-03-31,1178834,4263860323,"April 30, 2009",10-Q,0000950134-09-010238
"""
WELLS_FARGO_2009 = (5180727661, "January 31, 2010")                       # shares on the cover of the 2009 annual report


def download(bank, item):
    """Every figure that a bank has reported for one item of the SEC's structured data."""
    url = f"https://data.sec.gov/api/xbrl/companyconcept/CIK{SEC_NUMBER[bank]:010d}/{item}.json"
    request = urllib.request.Request(url, headers={"User-Agent": os.environ["SEC_CONTACT"]})
    time.sleep(0.2)                                                       # the SEC limits how fast one may download
    figures = json.load(urllib.request.urlopen(request, timeout=60))["units"]
    return next(iter(figures.values()))


def in_words(day):
    """A date such as 2009-07-31 written as July 31, 2009."""
    day = date.fromisoformat(day)
    return f"{day:%B} {day.day}, {day.year}"


rows = [dict(zip(COLUMNS, line)) for line in csv.reader(REPORTS.strip().splitlines())]
listed = {(row["firm"], row["date"]) for row in rows}
for bank in SEC_NUMBER:
    # Total liabilities on each date, from the first 10-Q or 10-K that reports them.
    liabilities = {}
    for figure in download(bank, "us-gaap/Liabilities"):
        day = figure["end"]
        if figure["form"] in ("10-Q", "10-K") and FIRST[bank] <= day <= LAST and (bank, day) not in listed:
            if day not in liabilities or figure["filed"] < liabilities[day]["filed"]:
                liabilities[day] = figure
    # The share count on the cover of the same report.
    shares = {figure["accn"]: (figure["val"], in_words(figure["end"]))
              for figure in download(bank, "dei/EntityCommonStockSharesOutstanding")}
    for day, figure in liabilities.items():
        count = WELLS_FARGO_2009 if (bank, day) == ("WFC", "2009-12-31") else shares[figure["accn"]]
        rows.append(dict(zip(COLUMNS, [bank, day, round(figure["val"] / 1e6), *count, figure["form"], figure["accn"]])))

rows.sort(key=lambda row: (row["firm"], row["date"]))
with open(TARGET, "w", newline="") as file:
    writer = csv.DictWriter(file, COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
print(f"Wrote {len(rows)} rows to {TARGET}")
