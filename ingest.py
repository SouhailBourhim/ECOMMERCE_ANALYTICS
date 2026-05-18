import duckdb

DB_PATH = "data/ecommerce.duckdb"

def ingest():
    conn = duckdb.connect(DB_PATH)

    tables = ["customers", "products", "orders"]

    for table in tables:
        path = f"data/raw/{table}.csv"
        sql = f"CREATE OR REPLACE TABLE raw_{table} AS SELECT * FROM read_csv_auto('{path}')"
        conn.execute(sql)
        count = conn.execute(f"SELECT COUNT(*) FROM raw_{table}").fetchone()[0]
        print(f"✅ Loaded raw_{table} — {count} rows")

    conn.close()

if __name__ == "__main__":
    ingest()