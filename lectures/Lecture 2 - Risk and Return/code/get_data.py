"""Re-download the raw data for Lecture 2 from Kenneth French's data library.

The data are already stored in data/french/, so this script is needed only to restore them or
to check them against the source. Note that French updates his files each month, so a fresh
download will add recent months; the lecture's results use July 1963 to December 2025 only.

Source   https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
Run      python code/get_data.py   (from the lecture folder)
"""
import io
import urllib.request
import zipfile
from pathlib import Path

BASE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
FILES = ["F-F_Research_Data_Factors", "12_Industry_Portfolios", "Portfolios_Formed_on_BE-ME"]
TARGET = Path(__file__).resolve().parent.parent / "data" / "french"

TARGET.mkdir(parents=True, exist_ok=True)
for name in FILES:
    raw = urllib.request.urlopen(f"{BASE}{name}_CSV.zip", timeout=60).read()
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        for member in archive.namelist():
            (TARGET / member).write_bytes(archive.read(member))
            print(f"Wrote {TARGET / member}")
