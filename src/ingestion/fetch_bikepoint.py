import json
from datetime import datetime, timezone
from pathlib import Path

import requests

from src.utils.config import load_config


API_URL = "https://api.tfl.gov.uk/BikePoint"


def fetch_bikepoint_data(app_key: str):
    """
    Fetch live BikePoint data from the TfL API.
    """
    params = {}
    if app_key:
        params["app_key"] = app_key

    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def save_raw_snapshot(data, output_dir: Path) -> Path:
    """
    Save the raw API response as a timestamped JSON snapshot.
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_file = output_dir / f"bikepoint_{timestamp}.json"

    payload = {
        "ingested_at": datetime.now(timezone.utc).isoformat(),
        "source": "tfl_bikepoint",
        "record_count": len(data),
        "records": data,
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    return output_file


def main():
    config = load_config()
    app_key = config["tfl_app_key"]
    project_root = config["project_root"]

    raw_output_dir = project_root / "data" / "raw"

    data = fetch_bikepoint_data(app_key=app_key)
    output_file = save_raw_snapshot(data=data, output_dir=raw_output_dir)

    print(f"Fetched {len(data)} bike stations")
    print(f"Saved raw snapshot to: {output_file}")


if __name__ == "__main__":
    main()
