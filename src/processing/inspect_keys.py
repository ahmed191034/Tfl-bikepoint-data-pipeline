import json
from pathlib import Path

from src.utils.config import load_config


def main():
    config = load_config()
    project_root = config["project_root"]

    raw_dir = project_root / "data" / "raw"
    raw_files = sorted(raw_dir.glob("bikepoint_*.json"))

    if not raw_files:
        raise FileNotFoundError("No raw files found in data/raw")

    latest_file = raw_files[-1]

    with open(latest_file, "r", encoding="utf-8") as f:
        payload = json.load(f)

    records = payload.get("records", [])

    unique_keys = set()

    for station in records:
        for item in station.get("additionalProperties", []):
            key = item.get("key")
            if key:
                unique_keys.add(key)

    print(f"Latest file: {latest_file.name}")
    print("\nUnique additionalProperties keys:\n")
    for key in sorted(unique_keys):
        print(key)


if __name__ == "__main__":
    main()
