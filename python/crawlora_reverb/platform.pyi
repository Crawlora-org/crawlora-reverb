from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelReverbShopFeedbackResponseDoc = TypedDict('ModelReverbShopFeedbackResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelReverbShopFeedbackResponse],
    'msg': NotRequired[str],
}, total=False)

ModelReverbShopFeedbackResponse = TypedDict('ModelReverbShopFeedbackResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'feedback': NotRequired[list[ModelReverbShopFeedback]],
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelReverbShopFeedback = TypedDict('ModelReverbShopFeedback', {
    'author_name': NotRequired[str],
    'created_at': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'listing_url': NotRequired[str],
    'message': NotRequired[str],
    'order_title': NotRequired[str],
    'rating': NotRequired[int],
}, total=False)

ModelReverbShopResponseDoc = TypedDict('ModelReverbShopResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelReverbShopResponse],
    'msg': NotRequired[str],
}, total=False)

ModelReverbShopResponse = TypedDict('ModelReverbShopResponse', {
    'avatar_url': NotRequired[str],
    'banner_url': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'feedback_count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'listings': NotRequired[list[ModelReverbListing]],
    'listings_count': NotRequired[int],
    'listings_extras': NotRequired[dict[str, Any]],
    'listings_limit': NotRequired[int],
    'listings_page': NotRequired[int],
    'listings_total': NotRequired[int],
    'location': NotRequired[str],
    'name': NotRequired[str],
    'on_vacation': NotRequired[bool],
    'payment_policy': NotRequired[str],
    'preferred_seller': NotRequired[bool],
    'quick_responder': NotRequired[bool],
    'quick_shipper': NotRequired[bool],
    'rating_percentage': NotRequired[float],
    'return_policy': NotRequired[str],
    'shipping_policy': NotRequired[str],
    'shop_type': NotRequired[str],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'url': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

ModelReverbListing = TypedDict('ModelReverbListing', {
    'auction': NotRequired[bool],
    'category_uuids': NotRequired[list[str]],
    'condition': NotRequired[str],
    'condition_slug': NotRequired[str],
    'cover_photo_url': NotRequired[str],
    'created_at': NotRequired[str],
    'currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'finish': NotRequired[str],
    'has_inventory': NotRequired[bool],
    'id': NotRequired[int],
    'inventory': NotRequired[int],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'offers_enabled': NotRequired[bool],
    'photo_count': NotRequired[int],
    'price': NotRequired[float],
    'published_at': NotRequired[str],
    'shop_name': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelReverbSearchResponseDoc = TypedDict('ModelReverbSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelReverbSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelReverbSearchResponse = TypedDict('ModelReverbSearchResponse', {
    'category': NotRequired[str],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'listings': NotRequired[list[ModelReverbListing]],
    'make': NotRequired[str],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
    'page': NotRequired[int],
    'product_type': NotRequired[str],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'total_pages': NotRequired[int],
    'total_results': NotRequired[int],
}, total=False)

ModelReverbPriceGuideSearchResponseDoc = TypedDict('ModelReverbPriceGuideSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelReverbPriceGuideSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelReverbPriceGuideSearchResponse = TypedDict('ModelReverbPriceGuideSearchResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'models': NotRequired[list[ModelReverbPriceGuideCsp]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelReverbPriceGuideCsp = TypedDict('ModelReverbPriceGuideCsp', {
    'average_rating': NotRequired[float],
    'brand': NotRequired[str],
    'currency': NotRequired[str],
    'finishes': NotRequired[list[str]],
    'image_url': NotRequired[str],
    'new_listings': NotRequired[int],
    'new_low_price': NotRequired[float],
    'reviews_count': NotRequired[int],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'used_listings': NotRequired[int],
    'used_low_price': NotRequired[float],
}, total=False)

ModelReverbPriceGuideResponseDoc = TypedDict('ModelReverbPriceGuideResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelReverbPriceGuideResponse],
    'msg': NotRequired[str],
}, total=False)

ModelReverbPriceGuideResponse = TypedDict('ModelReverbPriceGuideResponse', {
    'brand': NotRequired[str],
    'canonical_product_id': NotRequired[str],
    'canonical_products': NotRequired[list[ModelReverbPriceGuideVariant]],
    'condition': NotRequired[str],
    'fetched_at': NotRequired[str],
    'image_url': NotRequired[str],
    'monthly_prices': NotRequired[list[ModelReverbPriceGuideMonthlyPrice]],
    'range': NotRequired[str],
    'recent_sales': NotRequired[list[ModelReverbPriceGuideSale]],
    'sales_count': NotRequired[int],
    'sales_limit': NotRequired[int],
    'sales_total': NotRequired[int],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelReverbPriceGuideSale = TypedDict('ModelReverbPriceGuideSale', {
    'condition': NotRequired[str],
    'listing_id': NotRequired[str],
    'price': NotRequired[str],
    'sold_at': NotRequired[str],
}, total=False)

ModelReverbPriceGuideMonthlyPrice = TypedDict('ModelReverbPriceGuideMonthlyPrice', {
    'average_price': NotRequired[float],
    'currency': NotRequired[str],
    'month': NotRequired[str],
    'sample_size': NotRequired[int],
}, total=False)

ModelReverbPriceGuideVariant = TypedDict('ModelReverbPriceGuideVariant', {
    'finish': NotRequired[str],
    'id': NotRequired[str],
    'model': NotRequired[str],
    'name': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelReverbMakesResponseDoc = TypedDict('ModelReverbMakesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelReverbMakesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelReverbMakesResponse = TypedDict('ModelReverbMakesResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'makes': NotRequired[list[str]],
}, total=False)

ModelReverbListingResponseDoc = TypedDict('ModelReverbListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelReverbListingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelReverbListingResponse = TypedDict('ModelReverbListingResponse', {
    'accepted_payment_methods': NotRequired[list[str]],
    'auction': NotRequired[bool],
    'category_uuids': NotRequired[list[str]],
    'condition': NotRequired[str],
    'condition_slug': NotRequired[str],
    'created_at': NotRequired[str],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'finish': NotRequired[str],
    'has_inventory': NotRequired[bool],
    'id': NotRequired[int],
    'inventory': NotRequired[int],
    'local_pickup_only': NotRequired[bool],
    'location': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'offers_enabled': NotRequired[bool],
    'payment_policy': NotRequired[str],
    'photos': NotRequired[list[ModelReverbListingPhoto]],
    'price': NotRequired[float],
    'product_type': NotRequired[str],
    'published_at': NotRequired[str],
    'return_policy': NotRequired[str],
    'shipping_policy': NotRequired[str],
    'shop_feedback_count': NotRequired[int],
    'shop_name': NotRequired[str],
    'shop_preferred_seller': NotRequired[bool],
    'shop_rating_percentage': NotRequired[float],
    'shop_url': NotRequired[str],
    'sku': NotRequired[str],
    'source_url': NotRequired[str],
    'state_description': NotRequired[str],
    'state_slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'views': NotRequired[int],
    'watches': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelReverbListingPhoto = TypedDict('ModelReverbListingPhoto', {
    'full_url': NotRequired[str],
    'thumbnail_url': NotRequired[str],
}, total=False)

ModelReverbCategoriesResponseDoc = TypedDict('ModelReverbCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelReverbCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelReverbCategoriesResponse = TypedDict('ModelReverbCategoriesResponse', {
    'categories': NotRequired[list[ModelReverbCategoryItem]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'product_types': NotRequired[list[ModelReverbProductType]],
}, total=False)

ModelReverbProductType = TypedDict('ModelReverbProductType', {
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelReverbCategoryItem = TypedDict('ModelReverbCategoryItem', {
    'extras': NotRequired[dict[str, Any]],
    'full_name': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'product_type': NotRequired[str],
    'slug': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

ReverbCategoriesResponse = ModelReverbCategoriesResponseDoc
ReverbCategoriesParams = TypedDict('ReverbCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

ReverbListingResponse = ModelReverbListingResponseDoc
ReverbListingParams = TypedDict('ReverbListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

ReverbMakesResponse = ModelReverbMakesResponseDoc
ReverbMakesParams = TypedDict('ReverbMakesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

ReverbPriceGuideResponse = ModelReverbPriceGuideResponseDoc
ReverbPriceGuideParams = TypedDict('ReverbPriceGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'canonical_product_id': NotRequired[str],
    'condition': NotRequired[Literal['mint', 'excellent', 'very-good', 'good', 'fair', 'poor']],
    'range': NotRequired[Literal['months_6', 'years_1', 'years_2']],
    'limit': NotRequired[int],
}, total=False)

ReverbPriceGuideSearchResponse = ModelReverbPriceGuideSearchResponseDoc
ReverbPriceGuideSearchParams = TypedDict('ReverbPriceGuideSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

ReverbSearchResponse = ModelReverbSearchResponseDoc
ReverbSearchParams = TypedDict('ReverbSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': NotRequired[str],
    'category': NotRequired[str],
    'product_type': NotRequired[Literal['accessories', 'acoustic-guitars', 'amps', 'band-and-orchestra', 'bass-guitars', 'dj-and-lighting-gear', 'drums-and-percussion', 'effects-and-pedals', 'electric-guitars', 'folk-instruments', 'home-audio', 'keyboards-and-synths', 'parts', 'pro-audio']],
    'make': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ReverbShopResponse = ModelReverbShopResponseDoc
ReverbShopParams = TypedDict('ReverbShopParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ReverbShopFeedbackResponse = ModelReverbShopFeedbackResponseDoc
ReverbShopFeedbackParams = TypedDict('ReverbShopFeedbackParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

class ReverbGroup:
    @overload
    def categories(self, **params: Unpack[ReverbCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ReverbCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ReverbCategoriesDefaultParams]) -> ReverbCategoriesResponse: ...
    @overload
    def listing(self, **params: Unpack[ReverbListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[ReverbListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[ReverbListingDefaultParams]) -> ReverbListingResponse: ...
    @overload
    def makes(self, **params: Unpack[ReverbMakesStreamParams]) -> BinaryIO: ...
    @overload
    def makes(self, **params: Unpack[ReverbMakesTextResponseParams]) -> str: ...
    @overload
    def makes(self, **params: Unpack[ReverbMakesDefaultParams]) -> ReverbMakesResponse: ...
    @overload
    def price_guide(self, **params: Unpack[ReverbPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide(self, **params: Unpack[ReverbPriceGuideTextResponseParams]) -> str: ...
    @overload
    def price_guide(self, **params: Unpack[ReverbPriceGuideDefaultParams]) -> ReverbPriceGuideResponse: ...
    @overload
    def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchTextResponseParams]) -> str: ...
    @overload
    def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchDefaultParams]) -> ReverbPriceGuideSearchResponse: ...
    @overload
    def search(self, **params: Unpack[ReverbSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ReverbSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ReverbSearchDefaultParams]) -> ReverbSearchResponse: ...
    @overload
    def shop(self, **params: Unpack[ReverbShopStreamParams]) -> BinaryIO: ...
    @overload
    def shop(self, **params: Unpack[ReverbShopTextResponseParams]) -> str: ...
    @overload
    def shop(self, **params: Unpack[ReverbShopDefaultParams]) -> ReverbShopResponse: ...
    @overload
    def shop_feedback(self, **params: Unpack[ReverbShopFeedbackStreamParams]) -> BinaryIO: ...
    @overload
    def shop_feedback(self, **params: Unpack[ReverbShopFeedbackTextResponseParams]) -> str: ...
    @overload
    def shop_feedback(self, **params: Unpack[ReverbShopFeedbackDefaultParams]) -> ReverbShopFeedbackResponse: ...

OperationId = Literal[
    'reverb-categories',
    'reverb-listing',
    'reverb-makes',
    'reverb-price-guide',
    'reverb-price-guide-search',
    'reverb-search',
    'reverb-shop',
    'reverb-shop-feedback',
]

class CrawloraClient:
    reverb: ReverbGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['reverb-categories'],
        params: ReverbCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['reverb-listing'],
        params: ReverbListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['reverb-makes'],
        params: ReverbMakesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbMakesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['reverb-price-guide'],
        params: ReverbPriceGuideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbPriceGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['reverb-price-guide-search'],
        params: ReverbPriceGuideSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbPriceGuideSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['reverb-search'],
        params: ReverbSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['reverb-shop'],
        params: ReverbShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbShopResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['reverb-shop-feedback'],
        params: ReverbShopFeedbackParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbShopFeedbackResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['reverb-categories'],
        params: ReverbCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['reverb-listing'],
        params: ReverbListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['reverb-makes'],
        params: ReverbMakesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbMakesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['reverb-price-guide'],
        params: ReverbPriceGuideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbPriceGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['reverb-price-guide-search'],
        params: ReverbPriceGuideSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbPriceGuideSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['reverb-search'],
        params: ReverbSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['reverb-shop'],
        params: ReverbShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbShopResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['reverb-shop-feedback'],
        params: ReverbShopFeedbackParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ReverbShopFeedbackResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ReverbClient(CrawloraClient):
    def __enter__(self) -> ReverbClient: ...
    @overload
    def categories(self, **params: Unpack[ReverbCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ReverbCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ReverbCategoriesDefaultParams]) -> ReverbCategoriesResponse: ...
    @overload
    def listing(self, **params: Unpack[ReverbListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[ReverbListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[ReverbListingDefaultParams]) -> ReverbListingResponse: ...
    @overload
    def makes(self, **params: Unpack[ReverbMakesStreamParams]) -> BinaryIO: ...
    @overload
    def makes(self, **params: Unpack[ReverbMakesTextResponseParams]) -> str: ...
    @overload
    def makes(self, **params: Unpack[ReverbMakesDefaultParams]) -> ReverbMakesResponse: ...
    @overload
    def price_guide(self, **params: Unpack[ReverbPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide(self, **params: Unpack[ReverbPriceGuideTextResponseParams]) -> str: ...
    @overload
    def price_guide(self, **params: Unpack[ReverbPriceGuideDefaultParams]) -> ReverbPriceGuideResponse: ...
    @overload
    def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchTextResponseParams]) -> str: ...
    @overload
    def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchDefaultParams]) -> ReverbPriceGuideSearchResponse: ...
    @overload
    def search(self, **params: Unpack[ReverbSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ReverbSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ReverbSearchDefaultParams]) -> ReverbSearchResponse: ...
    @overload
    def shop(self, **params: Unpack[ReverbShopStreamParams]) -> BinaryIO: ...
    @overload
    def shop(self, **params: Unpack[ReverbShopTextResponseParams]) -> str: ...
    @overload
    def shop(self, **params: Unpack[ReverbShopDefaultParams]) -> ReverbShopResponse: ...
    @overload
    def shop_feedback(self, **params: Unpack[ReverbShopFeedbackStreamParams]) -> BinaryIO: ...
    @overload
    def shop_feedback(self, **params: Unpack[ReverbShopFeedbackTextResponseParams]) -> str: ...
    @overload
    def shop_feedback(self, **params: Unpack[ReverbShopFeedbackDefaultParams]) -> ReverbShopFeedbackResponse: ...

class AsyncReverbClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncReverbClient: ...
    reverb: _AsyncReverbGroup
    @overload
    async def categories(self, **params: Unpack[ReverbCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ReverbCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ReverbCategoriesDefaultParams]) -> ReverbCategoriesResponse: ...
    @overload
    async def listing(self, **params: Unpack[ReverbListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[ReverbListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[ReverbListingDefaultParams]) -> ReverbListingResponse: ...
    @overload
    async def makes(self, **params: Unpack[ReverbMakesStreamParams]) -> BinaryIO: ...
    @overload
    async def makes(self, **params: Unpack[ReverbMakesTextResponseParams]) -> str: ...
    @overload
    async def makes(self, **params: Unpack[ReverbMakesDefaultParams]) -> ReverbMakesResponse: ...
    @overload
    async def price_guide(self, **params: Unpack[ReverbPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide(self, **params: Unpack[ReverbPriceGuideTextResponseParams]) -> str: ...
    @overload
    async def price_guide(self, **params: Unpack[ReverbPriceGuideDefaultParams]) -> ReverbPriceGuideResponse: ...
    @overload
    async def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchTextResponseParams]) -> str: ...
    @overload
    async def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchDefaultParams]) -> ReverbPriceGuideSearchResponse: ...
    @overload
    async def search(self, **params: Unpack[ReverbSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ReverbSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ReverbSearchDefaultParams]) -> ReverbSearchResponse: ...
    @overload
    async def shop(self, **params: Unpack[ReverbShopStreamParams]) -> BinaryIO: ...
    @overload
    async def shop(self, **params: Unpack[ReverbShopTextResponseParams]) -> str: ...
    @overload
    async def shop(self, **params: Unpack[ReverbShopDefaultParams]) -> ReverbShopResponse: ...
    @overload
    async def shop_feedback(self, **params: Unpack[ReverbShopFeedbackStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_feedback(self, **params: Unpack[ReverbShopFeedbackTextResponseParams]) -> str: ...
    @overload
    async def shop_feedback(self, **params: Unpack[ReverbShopFeedbackDefaultParams]) -> ReverbShopFeedbackResponse: ...

class _AsyncReverbGroup:
    @overload
    async def categories(self, **params: Unpack[ReverbCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ReverbCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ReverbCategoriesDefaultParams]) -> ReverbCategoriesResponse: ...
    @overload
    async def listing(self, **params: Unpack[ReverbListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[ReverbListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[ReverbListingDefaultParams]) -> ReverbListingResponse: ...
    @overload
    async def makes(self, **params: Unpack[ReverbMakesStreamParams]) -> BinaryIO: ...
    @overload
    async def makes(self, **params: Unpack[ReverbMakesTextResponseParams]) -> str: ...
    @overload
    async def makes(self, **params: Unpack[ReverbMakesDefaultParams]) -> ReverbMakesResponse: ...
    @overload
    async def price_guide(self, **params: Unpack[ReverbPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide(self, **params: Unpack[ReverbPriceGuideTextResponseParams]) -> str: ...
    @overload
    async def price_guide(self, **params: Unpack[ReverbPriceGuideDefaultParams]) -> ReverbPriceGuideResponse: ...
    @overload
    async def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchTextResponseParams]) -> str: ...
    @overload
    async def price_guide_search(self, **params: Unpack[ReverbPriceGuideSearchDefaultParams]) -> ReverbPriceGuideSearchResponse: ...
    @overload
    async def search(self, **params: Unpack[ReverbSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ReverbSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ReverbSearchDefaultParams]) -> ReverbSearchResponse: ...
    @overload
    async def shop(self, **params: Unpack[ReverbShopStreamParams]) -> BinaryIO: ...
    @overload
    async def shop(self, **params: Unpack[ReverbShopTextResponseParams]) -> str: ...
    @overload
    async def shop(self, **params: Unpack[ReverbShopDefaultParams]) -> ReverbShopResponse: ...
    @overload
    async def shop_feedback(self, **params: Unpack[ReverbShopFeedbackStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_feedback(self, **params: Unpack[ReverbShopFeedbackTextResponseParams]) -> str: ...
    @overload
    async def shop_feedback(self, **params: Unpack[ReverbShopFeedbackDefaultParams]) -> ReverbShopFeedbackResponse: ...

ReverbCategoriesDefaultParams = TypedDict('ReverbCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

ReverbCategoriesTextResponseParams = TypedDict('ReverbCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

ReverbCategoriesStreamParams = TypedDict('ReverbCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

ReverbListingDefaultParams = TypedDict('ReverbListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

ReverbListingTextResponseParams = TypedDict('ReverbListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

ReverbListingStreamParams = TypedDict('ReverbListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

ReverbMakesDefaultParams = TypedDict('ReverbMakesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

ReverbMakesTextResponseParams = TypedDict('ReverbMakesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

ReverbMakesStreamParams = TypedDict('ReverbMakesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

ReverbPriceGuideDefaultParams = TypedDict('ReverbPriceGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'canonical_product_id': NotRequired[str],
    'condition': NotRequired[Literal['mint', 'excellent', 'very-good', 'good', 'fair', 'poor']],
    'range': NotRequired[Literal['months_6', 'years_1', 'years_2']],
    'limit': NotRequired[int],
}, total=False)

ReverbPriceGuideTextResponseParams = TypedDict('ReverbPriceGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'canonical_product_id': NotRequired[str],
    'condition': NotRequired[Literal['mint', 'excellent', 'very-good', 'good', 'fair', 'poor']],
    'range': NotRequired[Literal['months_6', 'years_1', 'years_2']],
    'limit': NotRequired[int],
}, total=False)

ReverbPriceGuideStreamParams = TypedDict('ReverbPriceGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'canonical_product_id': NotRequired[str],
    'condition': NotRequired[Literal['mint', 'excellent', 'very-good', 'good', 'fair', 'poor']],
    'range': NotRequired[Literal['months_6', 'years_1', 'years_2']],
    'limit': NotRequired[int],
}, total=False)

ReverbPriceGuideSearchDefaultParams = TypedDict('ReverbPriceGuideSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

ReverbPriceGuideSearchTextResponseParams = TypedDict('ReverbPriceGuideSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

ReverbPriceGuideSearchStreamParams = TypedDict('ReverbPriceGuideSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

ReverbSearchDefaultParams = TypedDict('ReverbSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': NotRequired[str],
    'category': NotRequired[str],
    'product_type': NotRequired[Literal['accessories', 'acoustic-guitars', 'amps', 'band-and-orchestra', 'bass-guitars', 'dj-and-lighting-gear', 'drums-and-percussion', 'effects-and-pedals', 'electric-guitars', 'folk-instruments', 'home-audio', 'keyboards-and-synths', 'parts', 'pro-audio']],
    'make': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ReverbSearchTextResponseParams = TypedDict('ReverbSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': NotRequired[str],
    'category': NotRequired[str],
    'product_type': NotRequired[Literal['accessories', 'acoustic-guitars', 'amps', 'band-and-orchestra', 'bass-guitars', 'dj-and-lighting-gear', 'drums-and-percussion', 'effects-and-pedals', 'electric-guitars', 'folk-instruments', 'home-audio', 'keyboards-and-synths', 'parts', 'pro-audio']],
    'make': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ReverbSearchStreamParams = TypedDict('ReverbSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': NotRequired[str],
    'category': NotRequired[str],
    'product_type': NotRequired[Literal['accessories', 'acoustic-guitars', 'amps', 'band-and-orchestra', 'bass-guitars', 'dj-and-lighting-gear', 'drums-and-percussion', 'effects-and-pedals', 'electric-guitars', 'folk-instruments', 'home-audio', 'keyboards-and-synths', 'parts', 'pro-audio']],
    'make': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ReverbShopDefaultParams = TypedDict('ReverbShopDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ReverbShopTextResponseParams = TypedDict('ReverbShopTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ReverbShopStreamParams = TypedDict('ReverbShopStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'query': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

ReverbShopFeedbackDefaultParams = TypedDict('ReverbShopFeedbackDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

ReverbShopFeedbackTextResponseParams = TypedDict('ReverbShopFeedbackTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

ReverbShopFeedbackStreamParams = TypedDict('ReverbShopFeedbackStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)
