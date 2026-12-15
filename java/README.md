# Crawlora Reverb API client for Java

The official Java client for Crawlora's hosted Reverb API. It exposes 8 endpoints covering musical instrument listings, categories, shops, and price guides. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-reverb</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-java-console) to get an API key.

```java
import net.crawlora.reverb.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("query", "Fender Stratocaster"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Reverb API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-reverb/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-reverb)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-java-api-docs)
