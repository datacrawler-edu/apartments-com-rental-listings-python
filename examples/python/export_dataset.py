"""Export an existing Apartments.com Dataset to CSV without starting a new run."""

from __future__ import annotations

import csv
import json
import os
import sys
from pathlib import Path

from apify_client import ApifyClient


FIELDS = [
    "listingKey",
    "name",
    "address",
    "rentRange",
    "bedRange",
    "rentMin",
    "rentMax",
    "beds",
    "availability",
    "url",
    "units",
    "amenities",
]


def cell(value: object) -> str:
    if value is None:
        return ""
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


def main() -> None:
    token = os.environ.get("APIFY_API_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_API_TOKEN before running this example.")
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python export_dataset.py <dataset-id>")

    dataset_id = sys.argv[1]
    output = Path(f"apartments-{dataset_id}.csv")
    client = ApifyClient(token, max_retries=1)
    rows = client.dataset(dataset_id).iterate_items()

    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: cell(row.get(field)) for field in FIELDS})

    print(f"Wrote {output.resolve()}")


if __name__ == "__main__":
    main()
