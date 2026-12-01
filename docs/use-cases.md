# Use cases

## Compare rents across a city

Use a city search in Details or Quick mode to collect a small sample of
properties and compare advertised rents, bedroom ranges and availability.

```json
{
  "location": "Austin, TX",
  "maxItems": 25,
  "mode": "quick"
}
```

Inspect `rentMin`, `rentMax`, `beds` and `availability`. Keep `listingKey` to
join repeated runs.

## Review units and amenities for a shortlist

Use Details mode and optional fees, reviews or noise data for known properties.
Start with property URLs or listing keys so the result stays focused.

```json
{
  "location": "",
  "listingKeys": ["kcdpnyc"],
  "maxItems": 1,
  "mode": "details",
  "includeFees": true,
  "includeReviews": true
}
```

Inspect `units`, `amenities`, `fees` and `reviews`. Missing optional values mean
the source did not return them.

## Export a Dataset to CSV

Run the Actor once, then pass the Dataset ID to the export example. No new run
is started and no additional events are charged.

```bash
python examples/python/export_dataset.py <dataset-id>
```

The CSV includes the main listing, rent, unit and amenity columns. Nested values
are JSON-encoded in their cell.

## Build a market snapshot over several cities

Run the batch example for a short list of cities, then combine the rows in your
own database. Use `listingKey` for deduplication.

```bash
python examples/python/batch_cities.py
```

The example keeps each city run small and sequential so it is easy to stop.
