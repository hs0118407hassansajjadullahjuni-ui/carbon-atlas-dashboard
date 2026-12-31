"""Download the original open dataset into data/."""
from pathlib import Path
from urllib.request import urlretrieve

URL = "https://catalog.ourworldindata.org/emissions/owid_co2/owid_co2.csv"
TARGET = Path(__file__).parent / "data" / "owid_co2.csv"
TARGET.parent.mkdir(parents=True, exist_ok=True)
print(f"Downloading {URL} -> {TARGET}")
urlretrieve(URL, TARGET)
print(f"Saved {TARGET.stat().st_size:,} bytes")
