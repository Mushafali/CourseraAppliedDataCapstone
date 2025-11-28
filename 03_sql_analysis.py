
"""
03 - EDA with SQL results
- Loads cleaned CSV into a local SQLite database and runs sample SQL queries
"""
import sqlite3
import pandas as pd
import os

DB = "data/project.db"
CSV = "data/cleaned_data.csv"

def create_db():
    if not os.path.exists(CSV):
        raise FileNotFoundError("Place cleaned CSV at data/cleaned_data.csv")
    df = pd.read_csv(CSV)
    conn = sqlite3.connect(DB)
    df.to_sql("dataset", conn, if_exists="replace", index=False)
    print("Table 'dataset' written to", DB)
    return conn

def sample_queries(conn):
    q1 = "SELECT COUNT(*) as total_rows FROM dataset;"
    q2 = "SELECT COUNT(DISTINCT some_column) FROM dataset;"  # <-- replace some_column
    q3 = "SELECT some_categorical, COUNT(*) as cnt FROM dataset GROUP BY some_categorical ORDER BY cnt DESC LIMIT 10;"  # replace names
    for q in [q1, q2, q3]:
        try:
            print("Query:", q)
            print(pd.read_sql(q, conn).head())
        except Exception as e:
            print("Error running query:", e)

if __name__ == "__main__":
    conn = create_db()
    sample_queries(conn)
