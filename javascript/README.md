# @crawlora-org/reverb — Reverb API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Reverb API.
It exposes 8 API endpoints for musical instrument listings, categories, shops, and price guides through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-javascript-homepage). It does not run a browser or scrape Reverb locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Reverb or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-javascript-pricing)

## Install

```sh
npm install @crawlora-org/reverb
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { ReverbClient } from "@crawlora-org/reverb";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ReverbClient({ apiKey });
const result1 = await client.search({ query: "Fender Stratocaster", limit: 3 });
console.log(result1);
const result2 = await client.categories({});
console.log(result2);
```

The client also exports `Client` as an alias for `ReverbClient`. Operation
methods are available directly in camelCase and through the `reverb`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-reverb/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-reverb/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Reverb API endpoints

This package exposes each route below as a direct method and through the `reverb` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-reverb/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
