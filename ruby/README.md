# Crawlora Reverb API client for Ruby (`crawlora-reverb`)

This Ruby gem calls Crawlora's hosted Reverb API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering musical instrument listings, categories, shops, and price guides; it does not call or scrape Reverb directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-ruby-pricing)

## Install

```ruby
gem "crawlora-reverb"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/reverb"

client = Crawlora::Reverb::Client.new
result = client.request("reverb-search", JSON.parse("{\"query\": \"Fender Stratocaster\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 8 API operations.

```ruby
client = Crawlora::Reverb::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Reverb API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-reverb/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/reverb/categories` | `reverb-categories` | List Reverb's category/product-type taxonomy |
| `GET` | `/reverb/listing` | `reverb-listing` | Get a Reverb listing |
| `GET` | `/reverb/makes` | `reverb-makes` | List Reverb's manufacturer/make list |
| `GET` | `/reverb/price-guide` | `reverb-price-guide` | Get a gear model's Reverb Price Guide detail |
| `GET` | `/reverb/price-guide-search` | `reverb-price-guide-search` | Search Reverb's Price Guide model catalog |
| `GET` | `/reverb/search` | `reverb-search` | Search or browse Reverb musical-instrument listings |
| `GET` | `/reverb/shop` | `reverb-shop` | Get a Reverb shop's profile and active listings |
| `GET` | `/reverb/shop-feedback` | `reverb-shop-feedback` | Get a Reverb shop's buyer feedback |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-reverb) for account setup, the API operation reference, and release history.
