import json
from pathlib import Path

import pandas as pd

from src.utils.config import load_config


def extract_property_map(additional_properties: list) -> dict:
    """
    Convert the additionalProperties list into a simple key/value dictionary.
    """
    property_map = {}

    for item in additional_properties:
        key = item.get("key")
        value = item.get("value")

        if key is not None:
            property_map[key] = value

    return property_map


def transform_snapshot_file(input_file: Path) -> pd.DataFrame:
    """
    Transform a raw BikePoint snapshot JSON file into a flat dataframe.
    """
    with open(input_file, "r", encoding="utf-8") as f:
        payload = json.load(f)

    ingested_at = payload.get("ingested_at")
    records = payload.get("records", [])

    rows = []

    for station in records:
        props = extract_property_map(station.get("additionalProperties", []))

        rows.append(
            {
                "ingested_at": ingested_at,
                "station_id": station.get("id"),
                "station_name": station.get("commonName"),
                "place_type": station.get("placeType"),
                "lat": station.get("lat"),
                "lon": station.get("lon"),
                "nb_bikes": props.get("NbBikes"),
                "nb_docks": props.get("NbDocks"),
                "nb_empty_docks": props.get("NbEmptyDocks"),
                "nb_standard_bikes": props.get("NbStandardBikes"),
                "nb_ebikes": props.get("NbEBikes"),
            }
        )

    df = pd.DataFrame(rows)

    numeric_columns = [
        "nb_bikes",
        "nb_docks",
        "nb_empty_docks",
        "nb_standard_bikes",
        "nb_ebikes",
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


def main():
    config = load_config()
    project_root = config["project_root"]

    raw_dir = project_root / "data" / "raw"
    processed_dir = project_root / "data" / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)

    raw_files = sorted(raw_dir.glob("bikepoint_*.json"))

    if not raw_files:
        raise FileNotFoundError("No raw BikePoint snapshot files found in data/raw")

    latest_file = raw_files[-1]
    df = transform_snapshot_file(latest_file)

    output_file = processed_dir / "bikepoint_latest.csv"
    df.to_csv(output_file, index=False)

    print(f"Transformed file: {latest_file.name}")
    print(f"Saved processed CSV to: {output_file}")
    print(df.head())


if __name__ == "__main__":
    main()
