# Reverb API endpoint reference and client usage

This reference lists all 8 public Reverb API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/reverb`, `crawlora-reverb`, and `crawlora-reverb` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Reverb locally; Crawlora is independent from and not endorsed by Reverb or its owners.

The package tracks the public API contract revision `sha256:9be1979595d85da89acfe7588debeeba3d59b88d09ff6135ff7fab7dce9d3fd1` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `reverb`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `categories` | `categories` | `reverb.categories` | `GET /reverb/categories` | — | List Reverb's category/product-type taxonomy |
| `listing` | `listing` | `reverb.listing` | `GET /reverb/listing` | `id` (query, required) | Get a Reverb listing |
| `makes` | `makes` | `reverb.makes` | `GET /reverb/makes` | — | List Reverb's manufacturer/make list |
| `priceGuide` | `price_guide` | `reverb.price_guide` | `GET /reverb/price-guide` | `slug` (query, required), `canonical_product_id` (query, optional), `condition` (query, optional; values: `mint`, `excellent`, `very-good`, `good`, `fair`, `poor`), `range` (query, optional; values: `months_6`, `years_1`, `years_2`), `limit` (query, optional) | Get a gear model's Reverb Price Guide detail |
| `priceGuideSearch` | `price_guide_search` | `reverb.price_guide_search` | `GET /reverb/price-guide-search` | `query` (query, required), `limit` (query, optional) | Search Reverb's Price Guide model catalog |
| `search` | `search` | `reverb.search` | `GET /reverb/search` | `query` (query, optional), `category` (query, optional), `product_type` (query, optional; values: `accessories`, `acoustic-guitars`, `amps`, `band-and-orchestra`, `bass-guitars`, `dj-and-lighting-gear`, `drums-and-percussion`, `effects-and-pedals`, `electric-guitars`, `folk-instruments`, `home-audio`, `keyboards-and-synths`, `parts`, `pro-audio`), `make` (query, optional), `min_price` (query, optional), `max_price` (query, optional), `page` (query, optional), `limit` (query, optional) | Search or browse Reverb musical-instrument listings |
| `shop` | `shop` | `reverb.shop` | `GET /reverb/shop` | `slug` (query, required), `query` (query, optional), `page` (query, optional), `limit` (query, optional) | Get a Reverb shop's profile and active listings |
| `shopFeedback` | `shop_feedback` | `reverb.shop_feedback` | `GET /reverb/shop-feedback` | `slug` (query, required), `page` (query, optional) | Get a Reverb shop's buyer feedback |

## Client forms

- JavaScript: import `ReverbClient` (also exported as `Client`) from `@crawlora-org/reverb`; use `new ReverbClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ReverbClient` (also exported as `Client`) from `crawlora_reverb`; use `with ReverbClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncReverbClient`, used with `async with` and `await`.
- Rust: add `crawlora-reverb` with Cargo; import `Client` and the generated operation parameter struct, then call `client.reverb.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-reverb/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
