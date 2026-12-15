
from pathlib import Path
import pandas as pd
import sqlite3

DATA_FOLDER = Path(__file__).parent / "DATA"
CSV_FILE = DATA_FOLDER / "raw.csv"
DB_FILE = DATA_FOLDER / "app.db"

def load_csv():
    df = pd.read_csv(CSV_FILE)

    conn = sqlite3.connect(DB_FILE)

    df.to_sql("records", conn, if_exists="replace", index=False)

    conn.close()

    print(f"Loaded {len(df)} earthquake records into the database.")

if __name__ == "__main__":
    load_csv()
