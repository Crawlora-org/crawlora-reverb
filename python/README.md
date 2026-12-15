# crawlora-reverb — Reverb API client for Python

Python client for Crawlora's hosted Reverb API. It exposes 8 API endpoints covering musical instrument listings, categories, shops, and price guides. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-python-homepage); the package does not run a browser or scrape
Reverb locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Reverb or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-python-pricing)

## Install

```sh
python -m pip install crawlora-reverb
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_reverb import ReverbClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ReverbClient(api_key=api_key) as client:
    result_1 = client.search(query='Fender Stratocaster', limit=3)
    print(result_1)
    result_2 = client.categories()
    print(result_2)
```

The package also exports `Client` as an alias for `ReverbClient`. Operation
methods are available directly in snake_case and through the `reverb`
group. The async package client is `AsyncReverbClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-reverb/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-reverb/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_reverb import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(query='Fender Stratocaster', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-reverb/blob/main/examples/python.py) for a complete usage example.

## Supported Reverb API endpoints

This package exposes every route below through direct snake_case methods and the `reverb` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-reverb/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
