# dbt models for the BikePoint pipeline

Run the Python pipeline first so that `bikepoint.duckdb` exists in the repo root. Then, from the repo root:

    pip install dbt-duckdb
    cd dbt
    dbt build --profiles-dir .
    dbt docs generate --profiles-dir .
    dbt docs serve --profiles-dir .

Models: `stg_bikepoint` (clean snapshots), `dim_station` (one row per station), `fct_station_daily` (daily empty and full rates).
