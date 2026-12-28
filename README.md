# TfL Bike Point Data Pipeline

An end-to-end pipeline that turns London's live bike-share feed into a queryable history for
availability and demand analysis.

## Problem
The TfL BikePoint API shows a live snapshot of 797 docking stations but keeps no history.
Without history you cannot see which stations regularly run empty or full, or how demand shifts
over time, which is exactly the insight operators need to rebalance bikes effectively.

## Data
Live JSON from the TfL BikePoint API (797 stations), captured over time.

## Approach
- **Ingestion:** a Python script pulling a live snapshot from the API each time it is run.
- **Transformation:** flattened nested JSON into structured tables, with deduplication logic to
  avoid double-counting repeated snapshots.
- **Storage:** loaded into DuckDB for fast local SQL querying.
- **Modelling (dbt):** a staging model, a station table and a daily table of empty and full rates,
  with data tests for missing values, duplicates and negative counts.
- **Analysis:** SQL queries to find the stations with the fewest and most bikes; the daily table
  shows how often each station is empty or full.

## Result
A reliable historical dataset that converts a live-only feed into trend analysis, surfacing
persistently empty or full stations and demand patterns that would otherwise be invisible.

## Business takeaway
The same pattern (ingest an API, clean and de-duplicate, store, then analyse) is how you build a
single source of truth for any operational feed, supporting better rebalancing and capacity
decisions.

## How to run
    pip install -r requirements.txt dbt-duckdb
    python -m src.run_pipeline
    cd dbt
    dbt build --profiles-dir .

## Tech stack
Python, REST API, JSON flattening, DuckDB, SQL, dbt.
