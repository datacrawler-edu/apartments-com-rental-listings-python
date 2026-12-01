# Run Apartments.com Rental Scraper without code

You can use the hosted Actor from the Apify web interface without installing a
package or writing a script.

## Step-by-step

1. Open [Apartments.com Rental Scraper on Apify](https://apify.com/datascraperes/apartments-com-scraper?fpr=edudata).
2. Select the **Input** tab.
3. Enter a city and state, such as `Austin, TX`, in **City and state**.
4. Choose **Details** for units and amenities or **Quick** for summaries, set
   **Maximum listings**, and click **Start**.
5. When the run finishes, open the **Dataset** tab.
6. Review the rows and export the Dataset as JSON or CSV.

## First test

Start with [`data/sample-input.json`](../data/sample-input.json). It searches
Austin, TX for three Details rows so you can verify the output before a larger
batch.

## Use the monthly free usage credit

Apify's Free plan currently includes **$5 in monthly prepaid usage** and no
credit card is required to start. Use a small input first so you can test the
Actor while credit is available. The credit is not unlimited and unused credit
expires at the end of the billing cycle. See the
[current Apify pricing](https://apify.com/pricing?fpr=edudata).

## What to check in the output

- `listingKey` and `name` identify each property.
- `address`, `rentRange` and `bedRange` describe the listing.
- `units` and `amenities` appear in Details mode when the source publishes them.
- `url`, `fees`, `reviews`, `noise` and `similar` appear only when enabled and
  available.

A completed run can contain fewer rows than `maxItems` if the source has fewer
matching properties. Invalid input is reported in the run log with the field to
correct.

## Larger runs

`maxItems` accepts 1 to 100 unique properties per run. Details mode performs
more source requests per row than Quick mode. Use a small limit for a first run
and check the current pricing on the Actor page before a larger batch.
