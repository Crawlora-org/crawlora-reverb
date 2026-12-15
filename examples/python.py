import os

from crawlora_reverb import ReverbClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ReverbClient(api_key=api_key) as client:
    search = client.search(query='Fender Stratocaster', limit=3)
    print('search', search)
    categories = client.categories()
    print('categories', categories)
