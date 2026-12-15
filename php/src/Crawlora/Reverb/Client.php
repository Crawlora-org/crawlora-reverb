<?php

declare(strict_types=1);

namespace Crawlora\Reverb;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'reverb';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 8;
    public const OPERATION_IDS = ["reverb-categories", "reverb-listing", "reverb-makes", "reverb-price-guide", "reverb-price-guide-search", "reverb-search", "reverb-shop", "reverb-shop-feedback"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"reverb-categories": {"bodyParam": null, "bodyRequired": false, "id": "reverb-categories", "method": "GET", "params": [], "path": "/reverb/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "reverb-listing": {"bodyParam": null, "bodyRequired": false, "id": "reverb-listing", "method": "GET", "params": [{"description": "Listing id, from a search result's own listings[].id field", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 36356670}], "path": "/reverb/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "reverb-makes": {"bodyParam": null, "bodyRequired": false, "id": "reverb-makes", "method": "GET", "params": [], "path": "/reverb/makes", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "reverb-price-guide": {"bodyParam": null, "bodyRequired": false, "id": "reverb-price-guide", "method": "GET", "params": [{"description": "Model slug, from reverb-price-guide-search's own models[].slug field", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "fender-american-professional-ii-stratocaster"}, {"description": "Specific finish/year variant id, from this model's own canonical_products[].id field", "in": "query", "name": "canonical_product_id", "type": "string", "x-example": "320883"}, {"description": "Price Guide condition filter", "enum": ["mint", "excellent", "very-good", "good", "fair", "poor"], "in": "query", "name": "condition", "type": "string", "x-example": "excellent"}, {"description": "Date-range window, defaults to years_1", "enum": ["months_6", "years_1", "years_2"], "in": "query", "name": "range", "type": "string", "x-example": "years_1"}, {"description": "Recent sales to return, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/reverb/price-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "canonical_product_id", "type": "string"}, {"enum": ["mint", "excellent", "very-good", "good", "fair", "poor"], "in": "query", "name": "condition", "type": "string"}, {"enum": ["months_6", "years_1", "years_2"], "in": "query", "name": "range", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "reverb-price-guide-search": {"bodyParam": null, "bodyRequired": false, "id": "reverb-price-guide-search", "method": "GET", "params": [{"description": "Free-text brand/model search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "fender stratocaster"}, {"description": "Results to return, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/reverb/price-guide-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "reverb-search": {"bodyParam": null, "bodyRequired": false, "id": "reverb-search", "method": "GET", "params": [{"description": "Free-text search query", "in": "query", "name": "query", "type": "string", "x-example": "fender stratocaster"}, {"description": "Category facet filter, from reverb-categories' own categories[].slug field -- pass together with product_type from the same entry", "in": "query", "name": "category", "type": "string", "x-example": "amp-covers"}, {"description": "Product-type filter", "enum": ["accessories", "acoustic-guitars", "amps", "band-and-orchestra", "bass-guitars", "dj-and-lighting-gear", "drums-and-percussion", "effects-and-pedals", "electric-guitars", "folk-instruments", "home-audio", "keyboards-and-synths", "parts", "pro-audio"], "in": "query", "name": "product_type", "type": "string", "x-example": "accessories"}, {"description": "Manufacturer name filter, from reverb-makes' own makes[] field", "in": "query", "name": "make", "type": "string", "x-example": "Fender"}, {"description": "Minimum price (inclusive), in USD", "in": "query", "name": "min_price", "type": "number", "x-example": 50}, {"description": "Maximum price (inclusive), in USD", "in": "query", "name": "max_price", "type": "number", "x-example": 500}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, defaults to 24, maximum 50 (the upstream's own silent cap)", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/reverb/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"enum": ["accessories", "acoustic-guitars", "amps", "band-and-orchestra", "bass-guitars", "dj-and-lighting-gear", "drums-and-percussion", "effects-and-pedals", "electric-guitars", "folk-instruments", "home-audio", "keyboards-and-synths", "parts", "pro-audio"], "in": "query", "name": "product_type", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "reverb-shop": {"bodyParam": null, "bodyRequired": false, "id": "reverb-shop", "method": "GET", "params": [{"description": "Shop slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "mtsmusic"}, {"description": "Free-text filter scoping the shop's own listings sub-page", "in": "query", "name": "query", "type": "string", "x-example": "pickup"}, {"description": "One-based page number for the shop's listings, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Listings per page, defaults to 24, maximum 50", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/reverb/shop", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "reverb-shop-feedback": {"bodyParam": null, "bodyRequired": false, "id": "reverb-shop-feedback", "method": "GET", "params": [{"description": "Shop slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "mtsmusic"}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/reverb/shop-feedback", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-reverb-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("reverb-categories", $params, $responseType);
    }
    public function listing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("reverb-listing", $params, $responseType);
    }
    public function makes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("reverb-makes", $params, $responseType);
    }
    public function price_guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("reverb-price-guide", $params, $responseType);
    }
    public function price_guide_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("reverb-price-guide-search", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("reverb-search", $params, $responseType);
    }
    public function shop(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("reverb-shop", $params, $responseType);
    }
    public function shop_feedback(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("reverb-shop-feedback", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
