# Output reference

Each Dataset row represents one unique rental property. Quick rows contain
search-card fields; Details rows add units and amenities and can include the
optional enrichment fields.

| Field | Type | Always present | Description |
| --- | --- | :---: | --- |
| `listingKey` | string | Yes | Stable seven-character Apartments.com listing identifier. |
| `name` | string | Yes | Property name. |
| `address` | string or null | No | One-line street address when the source provides it. |
| `rentRange` | string or null | No | Advertised rent range text. |
| `bedRange` | string or null | No | Bedroom range text. |
| `rentMin` | number or null | No | Minimum advertised rent from the search card. |
| `rentMax` | number or null | No | Maximum advertised rent from the search card. |
| `beds` | number or null | No | Bedroom count from the featured search-card unit. |
| `availability` | string or null | No | Availability text from the search card. |
| `units` | array or null | No | Available unit and floor-plan records in Details mode. |
| `amenities` | array or null | No | Amenity names or grouped amenity objects in Details mode. |
| `url` | string or null | No | Canonical Apartments.com URL when `includeUrl` is enabled. |
| `fees` | object or null | No | Property and unit fees when `includeFees` is enabled. |
| `reviews` | array or null | No | First page of public reviews when `includeReviews` is enabled. |
| `noise` | object or null | No | Sound score data when `includeNoise` is enabled. |
| `similar` | array or null | No | Related property summaries when `includeSimilar` is enabled. |

Nullable fields mean the source did not publish that value. They are not
converted to zero or false. Use `listingKey` as the stable identifier when
merging results from several runs.
