# cURL request

Replace `YOUR_APIFY_TOKEN` before running the request. The input file contains a
small city search (`Austin, TX`, 3 Details rows).

```bash
curl --request POST \
  "https://api.apify.com/v2/acts/datascraperes~apartments-com-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  --header "Content-Type: application/json" \
  --data @data/sample-input.json
```

The synchronous endpoint waits for the run and returns the default Dataset
items. For longer jobs or a large `maxItems`, start an asynchronous run and read
the default Dataset after completion:

```bash
curl --request POST \
  "https://api.apify.com/v2/acts/datascraperes~apartments-com-scraper/runs?token=YOUR_APIFY_TOKEN" \
  --header "Content-Type: application/json" \
  --data @data/sample-input.json
```

Then read the `defaultDatasetId` from the run response:

```bash
curl "https://api.apify.com/v2/datasets/DATASET_ID/items?token=YOUR_APIFY_TOKEN&format=json"
```

Never commit a real API token.
