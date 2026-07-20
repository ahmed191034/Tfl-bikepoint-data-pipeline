"""
Unit tests for the BikePoint transform logic.

These cover the two core pieces of the processing step:
- extract_property_map: flattening TfL's additionalProperties list into a dict
- transform_snapshot_file: turning a raw snapshot JSON into a flat dataframe
"""

import json
import sys
from pathlib import Path

# Make the repo root importable so "from src..." resolves under pytest.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.processing.transform_bikepoint import (  # noqa: E402
    extract_property_map,
    transform_snapshot_file,
)


def test_extract_property_map_basic():
    props = [
        {"key": "NbBikes", "value": "12"},
        {"key": "NbDocks", "value": "20"},
        {"key": "NbEmptyDocks", "value": "8"},
    ]
    assert extract_property_map(props) == {
        "NbBikes": "12",
        "NbDocks": "20",
        "NbEmptyDocks": "8",
    }


def test_extract_property_map_skips_missing_keys():
    props = [
        {"key": None, "value": "ignored"},
        {"value": "no key at all"},
        {"key": "NbBikes", "value": "5"},
    ]
    assert extract_property_map(props) == {"NbBikes": "5"}


def test_extract_property_map_empty_list():
    assert extract_property_map([]) == {}


def test_transform_snapshot_file(tmp_path):
    payload = {
        "ingested_at": "2026-01-01T00:00:00Z",
        "records": [
            {
                "id": "BikePoints_1",
                "commonName": "Station A",
                "placeType": "BikePoint",
                "lat": 51.5,
                "lon": -0.1,
                "additionalProperties": [
                    {"key": "NbBikes", "value": "10"},
                    {"key": "NbDocks", "value": "20"},
                    {"key": "NbEmptyDocks", "value": "10"},
                    {"key": "NbStandardBikes", "value": "7"},
                    {"key": "NbEBikes", "value": "3"},
                ],
            }
        ],
    }
    input_file = tmp_path / "bikepoint_test.json"
    input_file.write_text(json.dumps(payload), encoding="utf-8")

    df = transform_snapshot_file(input_file)

    assert len(df) == 1
    row = df.iloc[0]
    assert row["station_id"] == "BikePoints_1"
    assert row["station_name"] == "Station A"
    assert row["ingested_at"] == "2026-01-01T00:00:00Z"

    # numeric columns should be parsed as numbers, not strings
    assert row["nb_bikes"] == 10
    assert row["nb_docks"] == 20
    assert str(df["nb_bikes"].dtype).startswith(("int", "float"))
