# Crawlora Reverb Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| reverb | `reverb.categories` | `reverb-categories` | `GET /reverb/categories` | none | `ApiKeyAuth` | `ReverbCategoriesResponse` |  |
| reverb | `reverb.listing` | `reverb-listing` | `GET /reverb/listing` | `id` (query i64 required) | `ApiKeyAuth` | `ReverbListingResponse` |  |
| reverb | `reverb.makes` | `reverb-makes` | `GET /reverb/makes` | none | `ApiKeyAuth` | `ReverbMakesResponse` |  |
| reverb | `reverb.price_guide` | `reverb-price-guide` | `GET /reverb/price-guide` | `slug` (query String required)<br>`canonical_product_id` (query String)<br>`condition` (query String enum{mint, excellent, very-good, good, fair, poor})<br>`range` (query String enum{months_6, years_1, years_2})<br>`limit` (query i64) | `ApiKeyAuth` | `ReverbPriceGuideResponse` |  |
| reverb | `reverb.price_guide_search` | `reverb-price-guide-search` | `GET /reverb/price-guide-search` | `query` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `ReverbPriceGuideSearchResponse` |  |
| reverb | `reverb.search` | `reverb-search` | `GET /reverb/search` | `query` (query String)<br>`category` (query String)<br>`product_type` (query String enum{accessories, acoustic-guitars, amps, band-and-orchestra, bass-guitars, dj-and-lighting-gear, drums-and-percussion, effects-and-pedals, electric-guitars, folk-instruments, home-audio, keyboards-and-synths, parts, pro-audio})<br>`make` (query String)<br>`min_price` (query f64)<br>`max_price` (query f64)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `ReverbSearchResponse` |  |
| reverb | `reverb.shop` | `reverb-shop` | `GET /reverb/shop` | `slug` (query String required)<br>`query` (query String)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `ReverbShopResponse` |  |
| reverb | `reverb.shop_feedback` | `reverb-shop-feedback` | `GET /reverb/shop-feedback` | `slug` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `ReverbShopFeedbackResponse` |  |
