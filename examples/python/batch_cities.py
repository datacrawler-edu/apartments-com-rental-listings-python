"""Run several city searches in sequence and print a compact result per city."""

from __future__ import annotations

import json
import os
from datetime import timedelta
from urllib.request import Request, urlopen

from apify_client import ApifyClient


ACTOR_ID = "datascraperes/apartments-com-scraper"
CITIES = ["Austin, TX", "Denver, CO"]


def run_city(client: ApifyClient, token: str, city: str) -> list[dict]:
    run_input = {"location": city, "maxItems": 2, "mode": "quick"}
    request = Request(
        "https://api.apify.com/v2/acts/" + ACTOR_ID.replace("/", "~")
        + "/runs?timeout=300&maxTotalChargeUsd=0.02",
        data=json.dumps(run_input).encode("utf-8"),
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=30) as response:
        run_id = json.load(response)["data"]["id"]

    run = client.run(run_id).wait_for_finish(wait_duration=timedelta(seconds=300))
    if run is None or run.status != "SUCCEEDED":
        raise RuntimeError(f"Inspect the existing run {run_id} before starting another one.")
    return list(client.dataset(run.default_dataset_id).iterate_items())


def main() -> None:
    token = os.environ.get("APIFY_API_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_API_TOKEN before running this example.")

    client = ApifyClient(token, max_retries=1)
    for city in CITIES:
        rows = run_city(client, token, city)
        print(json.dumps({"city": city, "rows": len(rows), "listings": rows}, ensure_ascii=False))


if __name__ == "__main__":
    main()
