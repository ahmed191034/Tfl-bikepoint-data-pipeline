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
- **Ingestion:** a Python script pulling live data from the API on a schedule.
- **Transformation:** flattened nested JSON into structured tables, with deduplication logic to
  avoid double-counting repeated snapshots.
- **Storage:** loaded into DuckDB for fast local SQL querying.
- **Analysis:** SQL queries to flag stations with low bike or dock availability and to track
  usage trends over time.

## Result
A reliable historical dataset that converts a live-only feed into trend analysis, surfacing
persistently empty or full stations and demand patterns that would otherwise be invisible.

## Business takeaway
The same pattern (ingest an API, clean and de-duplicate, store, then analyse) is how you build a
single source of truth for any operational feed, supporting better rebalancing and capacity
decisions.

## Tech stack
Python, REST API, JSON flattening, DuckDB, SQL.
