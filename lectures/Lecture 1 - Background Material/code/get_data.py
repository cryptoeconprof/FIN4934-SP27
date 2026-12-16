"""Re-download the raw data for Lecture 1 from its public source.

The data are already stored in data/levitt-1997/, so this script is needed only to check the
stored copy against the source or to restore it. It downloads McCrary's public replication
archive and extracts crime2.dta into data/levitt-1997/.

Source   https://eml.berkeley.edu/replications/mccrary/mccrary.zip
Run      python code/get_data.py   (from the lecture folder)
"""
import io
import urllib.request
import zipfile
from pathlib import Path

URL = "https://eml.berkeley.edu/replications/mccrary/mccrary.zip"
TARGET = Path(__file__).resolve().parent.parent / "data" / "levitt-1997" / "crime2.dta"

raw = urllib.request.urlopen(URL, timeout=120).read()
with zipfile.ZipFile(io.BytesIO(raw)) as archive:
    member = next(name for name in archive.namelist() if name.endswith("data/crime2.dta"))
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(archive.read(member))
print(f"Wrote {TARGET}")
