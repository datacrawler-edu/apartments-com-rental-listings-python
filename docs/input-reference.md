# Input reference

The hosted Actor accepts these public fields. Unknown fields are rejected; the
removed `mapBounds` field is not part of the contract.

| Field | Type | Required | Example | Description |
| --- | --- | :---: | --- | --- |
| `location` | string | No | `Austin, TX` | City and state, ZIP code or place name. The Actor resolves the first matching locality and searches its bounding box. |
| `listingKeys` | array of strings | No | `["kcdpnyc"]` | Up to 100 Apartments.com property URLs or seven-character listing keys. These properties are processed first. |
| `mode` | string | No | `details` | `details` returns units and amenities and enables enrichments; `quick` returns listing summaries. Defaults to `details`. |
| `maxItems` | integer | No | `3` | Maximum unique listings to save, from 1 to 100. Defaults to 10. |
| `includeUrl` | boolean | No | `false` | Add the canonical Apartments.com property URL. Details mode only. |
| `includeFees` | boolean | No | `false` | Add published property and unit fees. Details mode only. |
| `includeReviews` | boolean | No | `false` | Add the first page of up to 10 public resident reviews. Details mode only. |
| `includeNoise` | boolean | No | `false` | Add the available sound score and source categories. Details mode only. |
| `includeSimilar` | boolean | No | `false` | Add related property summaries. Details mode only. |

## Validation and limits

- Enter at least one of `location` or `listingKeys`.
- `maxItems` must be a whole number from 1 to 100.
- `listingKeys` accepts no more than 100 entries; duplicates are de-duplicated.
- A property URL must use HTTPS on `apartments.com` or `www.apartments.com`.
- Optional enrichment flags are rejected in Quick mode.
- `location` is limited to 120 characters and one line.
- Invalid input is reported in the run log with the field name; the run does
  not produce rows for an invalid request.
