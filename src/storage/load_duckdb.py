from pathlib import Path

import duckdb
import pandas as pd

from src.utils.config import load_config


def main():
    config = load_config()
    project_root = config["project_root"]

    processed_file = project_root / "data" / "processed" / "bikepoint_latest.csv"
    db_file = project_root / "bikepoint.duckdb"

    if not processed_file.exists():
        raise FileNotFoundError(f"Processed file not found: {processed_file}")

    df = pd.read_csv(processed_file)

    if df.empty:
        raise ValueError("Processed CSV is empty.")

    snapshot_time = df["ingested_at"].iloc[0]

    conn = duckdb.connect(str(db_file))

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS bikepoint_history (
            ingested_at TIMESTAMP,
            station_id VARCHAR,
            station_name VARCHAR,
            place_type VARCHAR,
            lat DOUBLE,
            lon DOUBLE,
            nb_bikes DOUBLE,
            nb_docks DOUBLE,
            nb_empty_docks DOUBLE,
            nb_standard_bikes DOUBLE,
            nb_ebikes DOUBLE
        )
        """
    )

    existing_count = conn.execute(
        """
        SELECT COUNT(*)
        FROM bikepoint_history
        WHERE ingested_at = ?
        """,
        [snapshot_time]
    ).fetchone()[0]

    if existing_count > 0:
        print(f"Snapshot already exists for ingested_at = {snapshot_time}")
        print("No new rows inserted.")
    else:
        conn.execute(
            f"""
            INSERT INTO bikepoint_history
            SELECT *
            FROM read_csv_auto('{processed_file.as_posix()}', HEADER=TRUE)
            """
        )
        print(f"Inserted new snapshot for ingested_at = {snapshot_time}")

    total_rows = conn.execute("SELECT COUNT(*) FROM bikepoint_history").fetchone()[0]
    snapshot_count = conn.execute("SELECT COUNT(DISTINCT ingested_at) FROM bikepoint_history").fetchone()[0]

    print(f"Loaded data into DuckDB: {db_file}")
    print("Table checked: bikepoint_history")
    print(f"Total rows in history table: {total_rows}")
    print(f"Total snapshots stored: {snapshot_count}")

    conn.close()


if __name__ == "__main__":
    main()
