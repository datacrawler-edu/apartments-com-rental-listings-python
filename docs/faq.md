# FAQ

## Can I run this Actor without Python or code?

Yes. Open the [hosted Actor](https://apify.com/datascraperes/apartments-com-scraper?fpr=edudata),
enter a city and state in the **Input** tab, choose Details or Quick, and click
**Start**. Inspect or export the results from the **Dataset** tab. See
[`no-code-guide.md`](no-code-guide.md).

## Can I test this Actor with Apify's free plan?

Apify's Free plan currently includes **$5 in monthly prepaid usage**. A small
city search can be tested while that credit is available. The credit is not
unlimited, unused credit expires at the end of the billing cycle, and current
terms are on the [Apify pricing page](https://apify.com/pricing?fpr=edudata).

## How do I scrape Apartments.com rentals by city with Python?

Use the hosted Actor with `location` set to a city and state, choose `quick` or
`details`, and run [`examples/python/rental_listings.py`](../examples/python/rental_listings.py).
The sample input uses Austin, TX and three Details rows.

## Can I use property URLs instead of a city?

Yes. Put one or more Apartments.com property URLs or seven-character listing
keys in `listingKeys`, leave `location` empty, and use Details mode. A missing
property is reported in the run log and skipped; valid rows are still delivered.

## How do I export the results to CSV?

Use the **Dataset** tab in the Apify Console, or pass an existing Dataset ID to
[`examples/python/export_dataset.py`](../examples/python/export_dataset.py). The
export example does not start another run.

## What does Details mode add?

Details mode returns unit and floor-plan records and amenities. It also enables
the optional `includeUrl`, `includeFees`, `includeReviews`, `includeNoise` and
`includeSimilar` fields. Quick mode returns search-card summaries only.

## Why is a field null or missing?

Apartments.com does not publish every field for every property. The Actor keeps
the published value and uses `null` when the source provides nothing. It does
not invent values.

## How is the Actor priced?

The public model is pay-per-event. Quick mode charges the rental-listing event;
Details mode also charges the full-details event for each successful detail row.
The current prices depend on the Apify plan tier and are shown on the
[hosted Actor](https://apify.com/datascraperes/apartments-com-scraper?fpr=edudata).
The start event is $0.00005 per run.

## Is `mapBounds` an input?

No. A city or place query resolves the locality and its bounding box
automatically. The public input is the city and state, optional property URLs or
keys, and the documented options.
