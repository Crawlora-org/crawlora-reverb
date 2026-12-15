# Crawlora Reverb API client for PHP (`crawlora/reverb`)

This PHP package calls Crawlora's hosted Reverb API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering musical instrument listings, categories, shops, and price guides. It does not call or scrape Reverb directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-php-pricing)

## Install

```sh
composer require crawlora/reverb
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Reverb\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("reverb-search", ['query' => 'Fender Stratocaster', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 8 API operations.

## Supported Reverb API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-reverb/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-reverb). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-reverb/blob/main/docs/usage.md).
