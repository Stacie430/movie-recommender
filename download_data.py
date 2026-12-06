"""Download and unpack the MovieLens 'latest-small' dataset into ./data."""
import io
import urllib.request
import zipfile
from pathlib import Path

URL = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
DATA = Path(__file__).parent / "data"

if (DATA / "ml-latest-small" / "ratings.csv").exists():
    print("Dataset already present.")
else:
    DATA.mkdir(exist_ok=True)
    print(f"Downloading {URL} …")
    with urllib.request.urlopen(URL) as response:
        payload = response.read()
    zipfile.ZipFile(io.BytesIO(payload)).extractall(DATA)
    print(f"Done: {DATA / 'ml-latest-small'}")
