# TfL BikePoint Data Pipeline

## Project Overview
This project is an end-to-end data engineering pipeline built using live data from the Transport for London (TfL) BikePoint API. It collects live bike station availability data, stores raw JSON snapshots, transforms nested API responses into analytics-ready tables, loads the processed data into DuckDB, and supports historical SQL analysis over multiple snapshots.

The project is designed to demonstrate practical data engineering skills using a real public API, structured Python modules, SQL, and a lightweight analytical database.

## Business Problem
Bike availability and docking space change continuously across London. This pipeline helps analyse:
- stations with very low bike availability
- stations with very low empty dock availability
- usage patterns across locations
- changes in station status over time

## Data Source
Source: Transport for London Unified API  
Endpoint: BikePoint

The API includes:
- station ID
- station name
- latitude and longitude
- number of bikes
- number of docks
- number of empty docks
- standard bikes
- e-bikes

## Tech Stack
- Python
- Pandas
- Requests
- DuckDB
- SQL
- PowerShell
- Git / GitHub

## Pipeline Flow
TfL API -> Raw JSON -> Processed CSV -> DuckDB -> SQL Queries

## Folder Structure
- `data/raw/` stores raw API snapshots
- `data/processed/` stores cleaned CSV output
- `src/ingestion/` contains API extraction logic
- `src/processing/` contains transformation logic
- `src/storage/` contains database loading and query runners
- `src/utils/` contains config helpers
- `sql/` stores SQL queries
- `tests/` stores test files
- `notebooks/` is reserved for analysis notebooks

## Main Scripts
- `src.ingestion.fetch_bikepoint` fetches live API data
- `src.processing.transform_bikepoint` flattens raw JSON into tabular format
- `src.storage.load_duckdb` loads processed data into DuckDB
- `src.storage.run_queries` runs SQL analysis queries
- `src.run_pipeline` runs the full pipeline end to end

## How to Run
1. Create a `.env` file in the project root
2. Add your API key:
   `TFL_APP_KEY=your_real_api_key_here`
3. Install dependencies:
   `python -m pip install -r requirements.txt`
4. Run the full pipeline:
   `python -m src.run_pipeline`
5. Run analysis queries:
   `python -m src.storage.run_queries`

## Current Output
The pipeline currently:
- fetches 797 bike stations
- stores raw timestamped JSON snapshots
- transforms nested fields into flat columns
- loads snapshot history into DuckDB
- prevents duplicate inserts for the same snapshot
- supports SQL analysis across multiple snapshots

## Example Metrics
You can analyse:
- total snapshots collected
- stations with zero bikes
- stations with highest bike availability
- average bikes and empty docks across London
- station behaviour over time

## Future Improvements
- add automated scheduling
- add data quality tests
- add station-level trend queries
- add dashboarding in Power BI or Streamlit
- add CI/CD and automated pipeline checks
