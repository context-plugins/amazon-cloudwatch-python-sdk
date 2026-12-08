<!-- Generated file — do not edit; regenerated with the SDK. -->

# DeliverySourceApi — operations

Accessor: `client.delivery_source_api` · Source: `amazon_cloudwatch/apis/delivery_source_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.delivery_source_api.delete_delivery_source

- **Route**: `POST /#DeleteDeliverySource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_delivery_source(x_amz_target: XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDeliverySourceErrorBody]`
- **Error**: `DeleteDeliverySourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_delivery_source_api.py` |
| `DeleteDeliverySourceErrorBody` | `amazon_cloudwatch/errors/delete_delivery_source_error.py` |

### client.delivery_source_api.describe_delivery_sources

- **Route**: `POST /#DescribeDeliverySources`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_delivery_sources(x_amz_target: XAmzTargetDescribeDeliverySourcesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDeliverySourcesErrorBody]`
- **Error**: `DescribeDeliverySourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDeliverySourcesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_delivery_sources.py` |
| `DescribeDeliverySourcesErrorBody` | `amazon_cloudwatch/errors/describe_delivery_sources_error.py` |

### client.delivery_source_api.get_delivery_source

- **Route**: `POST /#GetDeliverySource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_delivery_source(x_amz_target: XAmzTargetGetDeliverySourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeliverySourceErrorBody]`
- **Error**: `GetDeliverySourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeliverySourceOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_delivery_source.py` |
| `GetDeliverySourceErrorBody` | `amazon_cloudwatch/errors/get_delivery_source_error.py` |

### client.delivery_source_api.put_delivery_source

- **Route**: `POST /#PutDeliverySource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_delivery_source(x_amz_target: XAmzTargetPutDeliverySourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutDeliverySourceErrorBody]`
- **Error**: `PutDeliverySourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutDeliverySourceOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_delivery_source.py` |
| `PutDeliverySourceErrorBody` | `amazon_cloudwatch/errors/put_delivery_source_error.py` |

