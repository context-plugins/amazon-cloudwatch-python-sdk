<!-- Generated file — do not edit; regenerated with the SDK. -->

# SubscriptionFilterApi — operations

Accessor: `client.subscription_filter_api` · Source: `amazon_cloudwatch/apis/subscription_filter_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subscription_filter_api.delete_subscription_filter

- **Route**: `POST /#DeleteSubscriptionFilter`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_subscription_filter(x_amz_target: XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSubscriptionFilterErrorBody]`
- **Error**: `DeleteSubscriptionFilterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_subscription_filter_api.py` |
| `DeleteSubscriptionFilterErrorBody` | `amazon_cloudwatch/errors/delete_subscription_filter_error.py` |

### client.subscription_filter_api.describe_subscription_filters

- **Route**: `POST /#DescribeSubscriptionFilters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_subscription_filters(x_amz_target: XAmzTargetDescribeSubscriptionFiltersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSubscriptionFiltersErrorBody]`
- **Error**: `DescribeSubscriptionFiltersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeSubscriptionFiltersOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_subscription_filters.py` |
| `DescribeSubscriptionFiltersErrorBody` | `amazon_cloudwatch/errors/describe_subscription_filters_error.py` |

### client.subscription_filter_api.put_subscription_filter

- **Route**: `POST /#PutSubscriptionFilter`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_subscription_filter(x_amz_target: XAmzTargetPutSubscriptionFilterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutSubscriptionFilterErrorBody]`
- **Error**: `PutSubscriptionFilterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutSubscriptionFilterOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_subscription_filter.py` |
| `PutSubscriptionFilterErrorBody` | `amazon_cloudwatch/errors/put_subscription_filter_error.py` |

