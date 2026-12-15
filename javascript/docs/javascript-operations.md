# Crawlora Reverb JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| reverb | `reverb.categories` | `reverb-categories` | `GET /reverb/categories` | none | `ApiKeyAuth` | `ReverbCategoriesResponse` |  |
| reverb | `reverb.listing` | `reverb-listing` | `GET /reverb/listing` | `id` (query number required) | `ApiKeyAuth` | `ReverbListingResponse` |  |
| reverb | `reverb.makes` | `reverb-makes` | `GET /reverb/makes` | none | `ApiKeyAuth` | `ReverbMakesResponse` |  |
| reverb | `reverb.priceGuide` | `reverb-price-guide` | `GET /reverb/price-guide` | `slug` (query string required)<br>`canonical_product_id` (query string)<br>`condition` (query "mint" \| "excellent" \| "very-good" \| "good" \| "fair" \| "poor")<br>`range` (query "months_6" \| "years_1" \| "years_2")<br>`limit` (query number) | `ApiKeyAuth` | `ReverbPriceGuideResponse` |  |
| reverb | `reverb.priceGuideSearch` | `reverb-price-guide-search` | `GET /reverb/price-guide-search` | `query` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `ReverbPriceGuideSearchResponse` |  |
| reverb | `reverb.search` | `reverb-search` | `GET /reverb/search` | `query` (query string)<br>`category` (query string)<br>`product_type` (query "accessories" \| "acoustic-guitars" \| "amps" \| "band-and-orchestra" \| "bass-guitars" \| "dj-and-lighting-gear" \| "drums-and-percussion" \| "effects-and-pedals" \| "electric-guitars" \| "folk-instruments" \| "home-audio" \| "keyboards-and-synths" \| "parts" \| "pro-audio")<br>`make` (query string)<br>`min_price` (query number)<br>`max_price` (query number)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `ReverbSearchResponse` |  |
| reverb | `reverb.shop` | `reverb-shop` | `GET /reverb/shop` | `slug` (query string required)<br>`query` (query string)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `ReverbShopResponse` |  |
| reverb | `reverb.shopFeedback` | `reverb-shop-feedback` | `GET /reverb/shop-feedback` | `slug` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `ReverbShopFeedbackResponse` |  |
