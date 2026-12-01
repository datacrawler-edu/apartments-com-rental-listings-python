# Apartments.com rental listings Python examples

Run **Apartments.com Rental Scraper - Prices & Units** from Apify's web
interface without writing code, or integrate it with Python, JavaScript or cURL
to get structured **rental listing, unit and amenity data**.

This repository contains working request examples, sample input, sample output
and CSV data so you can understand the result format before running a live
request.

[Open Apartments.com Rental Scraper on Apify](https://apify.com/datascraperes/apartments-com-scraper?fpr=edudata)

## What this repository helps you do

- Search a US city or place for rental listings and compare advertised rents,
  bedroom ranges and availability.
- Collect unit and amenity details for a shortlist of property URLs or listing
  keys.
- Export rental data to JSON or CSV for market research, property monitoring or
  a CRM import.
- Run the hosted Actor without code or call it from Python, JavaScript or cURL.

## Example result

The repository includes a sanitized example in
[`data/sample-output.json`](data/sample-output.json) and a tabular version in
[`data/sample-output.csv`](data/sample-output.csv).

```json
{
  "listingKey": "kcdpnyc",
  "name": "Co/Op Tech Ridge",
  "address": "4712 E Yager Ln, Manor, TX 78653",
  "rentRange": "$999 - 2,504",
  "bedRange": "1 - 2 Beds",
  "units": [
    {
      "name": "All",
      "details": [
        {
          "modelName": "Abstractionist (60)",
          "beds": "1 Bed",
          "baths": "1 Bath",
          "area": "620SF",
          "rentRange": "$999",
          "availabilityText": "Now"
        }
      ]
    }
  ],
  "amenities": ["Pool", "Fitness Center", "Parking"]
}
```

## Run without code

You can run the hosted Actor directly from the Apify web interface. This is the
simplest option if you do not need to write a program.

1. Open [Apartments.com Rental Scraper on Apify](https://apify.com/datascraperes/apartments-com-scraper?fpr=edudata).
2. In the **Input** tab, enter a city and state such as `Austin, TX` in **City
   and state**.
3. Choose **Details** or **Quick**, set **Maximum listings**, and click
   **Start**.
4. Open the **Dataset** tab to inspect the results.
5. Export the Dataset as JSON or CSV when you need a file for a spreadsheet or
   another tool.

Use [`docs/no-code-guide.md`](docs/no-code-guide.md) for the field-by-field
walkthrough and [`data/sample-input.json`](data/sample-input.json) for a first
test input.

## Try it with Apify's free plan

Apify's Free plan includes **$5 in monthly prepaid usage** that can be spent in
the Apify Store or on your own Actors. No credit card is required to start. This
can cover a small first test of **Apartments.com Rental Scraper - Prices & Units**
while you have credit available; it is not unlimited free usage.

Unused credits expire at the end of the billing cycle and do not roll over.
Check the [current Apify pricing](https://apify.com/pricing?fpr=edudata) before
running a larger batch.

## Quick start for developers

### Python

#### 1. Install the client

```bash
pip install -r examples/python/requirements.txt
```

#### 2. Set your Apify token

```bash
export APIFY_API_TOKEN="your-token"
```

On Windows PowerShell:

```powershell
$env:APIFY_API_TOKEN = "your-token"
```

#### 3. Run the example

```bash
python examples/python/rental_listings.py
```

The example reads [`data/sample-input.json`](data/sample-input.json), starts the
hosted Actor and prints the returned Dataset items.

## Input example

```json
{
  "location": "Austin, TX",
  "maxItems": 3,
  "mode": "details"
}
```

See the complete field guide in [`docs/input-reference.md`](docs/input-reference.md).

## Request examples

### cURL

See [`examples/curl-request.md`](examples/curl-request.md) for the synchronous
API request.

### Python

See [`examples/python/rental_listings.py`](examples/python/rental_listings.py)
for a single city search,
[`examples/python/batch_cities.py`](examples/python/batch_cities.py) for a
sequential multi-city workflow, and
[`examples/python/export_dataset.py`](examples/python/export_dataset.py) to
export an existing Dataset to CSV without a new run.

### JavaScript

See [`examples/javascript/request.mjs`](examples/javascript/request.mjs).

All examples use the hosted Apify Actor. They do not expose a proxy, bypass
access controls or require the Actor source code locally.

## Output fields

The most useful fields are:

| Field | Meaning |
| --- | --- |
| `listingKey` | Stable seven-character Apartments.com listing identifier. |
| `name` | Property name. |
| `address` | One-line street address when published. |
| `rentRange` | Advertised rent range text. |
| `bedRange` | Bedroom range text. |
| `rentMin`, `rentMax`, `beds`, `availability` | Search-card summary values. |
| `units` | Available unit and floor-plan records in Details mode. |
| `amenities` | Amenity names or grouped amenity objects in Details mode. |
| `url`, `fees`, `reviews`, `noise`, `similar` | Optional enrichment fields. |

See [`docs/output-reference.md`](docs/output-reference.md) for the complete
output contract.

## Common use cases

Read [`docs/use-cases.md`](docs/use-cases.md) for complete examples covering:

- Comparing rents and availability across a city.
- Reviewing units, amenities and fees for a property shortlist.
- Exporting a Dataset to CSV.
- Building a small multi-city market snapshot.

## Scrape Apartments.com rentals by city with Python

Set `location` to a city and state, choose `quick` for summaries or `details`
for units and amenities, and set `maxItems` from 1 to 100. The Actor resolves the
first matching locality and searches its bounding box. The primary example is
[`examples/python/rental_listings.py`](examples/python/rental_listings.py).

## Export apartment rents, units and amenities to CSV

Run the Actor once, then pass the Dataset ID to
[`examples/python/export_dataset.py`](examples/python/export_dataset.py). The
export uses the Apify Dataset API and does not start another run. Nested values
such as `units` and `amenities` are JSON-encoded in their CSV cells.

## Get Apartments.com property details from URLs or listing keys

Put one or more property URLs or seven-character listing keys in `listingKeys`,
leave `location` empty, and use Details mode. Add `includeUrl`, `includeFees`,
`includeReviews`, `includeNoise` or `includeSimilar` when you need the optional
fields. A property that cannot be found is reported in the run log and skipped;
other rows are still delivered.

## FAQ

See [`docs/faq.md`](docs/faq.md) for questions derived from the actual Actor
behavior.

## Limits and pricing

The Actor accepts 1 to 100 unique listings per run. City searches use the
locality bounding box; the public input does not ask for coordinates. Details
mode performs more source requests per row than Quick mode.

Current public pay-per-event prices:

| Apify plan | Quick per 1,000 | Details total per 1,000 |
| --- | ---: | ---: |
| Free | $1.30 | $2.50 |
| Bronze | $1.20 | $2.30 |
| Silver | $1.10 | $2.15 |
| Gold | $1.00 | $2.00 |
| Platinum | $1.00 | $2.00 |
| Diamond | $1.00 | $2.00 |

The start event costs $0.00005 per run. Details total includes the listing event
plus the full-details event. Platform usage is included; there is no separate
usage charge. Prices are verified on 2026-12-01 and the live
[Actor page](https://apify.com/datascraperes/apartments-com-scraper?fpr=edudata)
is authoritative.

## Hosted version

Use the hosted version when you need repeatable execution, batching, scheduling,
API access or output storage without managing the scraping infrastructure
yourself. It can be run from the web interface or called programmatically:

[Open Apartments.com Rental Scraper on Apify](https://apify.com/datascraperes/apartments-com-scraper?fpr=edudata)

## Responsible use

Use the returned data lawfully and respect the terms, access rules and privacy
obligations that apply to your use case. Never commit API tokens or other
credentials to this repository.

## Support

For a problem with the examples, [open a GitHub
issue](https://github.com/datacrawler-edu/apartments-com-rental-listings-python/issues)
with the command, sanitized input and error message. For an execution problem,
include the Apify run ID but never include your token.

## License

This repository is released under the MIT License.
