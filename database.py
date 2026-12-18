import sqlite3
import pandas as pd

DB_PATH = "weather_database.db"

def save_to_database(df, db_path=DB_PATH):
    with sqlite3.connect(db_path) as conn:
        df.to_sql("weather_records", conn, if_exists="replace",
                  index=False, chunksize=5000)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_weather_city ON weather_records(city)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_weather_date ON weather_records(date)")
    return db_path

def read_query(query, db_path=DB_PATH):
    with sqlite3.connect(db_path) as conn:
        return pd.read_sql_query(query, conn)

def get_record_count(db_path=DB_PATH):
    result = read_query("SELECT COUNT(*) AS total FROM weather_records", db_path)
    return int(result.iloc[0]["total"])
