
"""
01 - Data collection & wrangling
- Edit DATA_URL to point to your dataset (CSV)
- This script downloads (if URL provided) and performs basic cleaning
- Outputs cleaned CSV to data/cleaned_data.csv
"""
import os
import pandas as pd

DATA_URL = ""  # <-- put your raw CSV URL here (or leave empty and place file in data/)
RAW_PATH = "data/raw.csv"
CLEAN_PATH = "data/cleaned_data.csv"

def download_if_needed():
    if DATA_URL:
        import requests
        r = requests.get(DATA_URL)
        open(RAW_PATH, "wb").write(r.content)
        print("Downloaded dataset to", RAW_PATH)
    else:
        if not os.path.exists(RAW_PATH):
            raise FileNotFoundError("No DATA_URL provided and data/raw.csv not found. Place your CSV at data/raw.csv")

def basic_cleaning():
    df = pd.read_csv(RAW_PATH)
    print("Initial shape:", df.shape)
    # Example cleaning steps (customize)
    # 1. Lowercase column names
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    # 2. Drop duplicates
    df = df.drop_duplicates()
    # 3. Handle missing values - example: drop rows with >50% missing
    df = df.loc[df.isnull().mean(axis=1) <= 0.5]
    # 4. Cast datetimes if present
    for c in df.columns:
        if "date" in c or "time" in c:
            try:
                df[c] = pd.to_datetime(df[c])
            except Exception:
                pass
    df.to_csv(CLEAN_PATH, index=False)
    print("Cleaned data saved to", CLEAN_PATH)
    return df

if __name__ == "__main__":
    download_if_needed()
    df = basic_cleaning()
