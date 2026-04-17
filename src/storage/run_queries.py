from pathlib import Path
import duckdb

from src.utils.config import load_config


def main():
    config = load_config()
    project_root = config["project_root"]

    db_file = project_root / "bikepoint.duckdb"
    sql_file = project_root / "sql" / "analytics.sql"

    if not db_file.exists():
        raise FileNotFoundError(f"DuckDB file not found: {db_file}")

    if not sql_file.exists():
        raise FileNotFoundError(f"SQL file not found: {sql_file}")

    sql_text = sql_file.read_text(encoding="utf-8")
    queries = [q.strip() for q in sql_text.split(";") if q.strip()]

    conn = duckdb.connect(str(db_file))

    for i, query in enumerate(queries, start=1):
        print(f"\n--- Query {i} ---")
        print(query)
        print()
        df = conn.execute(query).fetchdf()
        print(df)

    conn.close()


if __name__ == "__main__":
    main()
