<!-- Generated file — do not edit; regenerated with the SDK. -->

# DeliveryApi — operations

Accessor: `client.delivery_api` · Source: `amazon_cloudwatch/apis/delivery_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.delivery_api.create_delivery

- **Route**: `POST /#CreateDelivery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_delivery(x_amz_target: XAmzTargetAmazonCloudWatchDeliveryApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDeliveryErrorBody]`
- **Error**: `CreateDeliveryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchDeliveryApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_delivery_api.py` |
| `CreateDeliveryErrorBody` | `amazon_cloudwatch/errors/create_delivery_error.py` |

### client.delivery_api.delete_delivery

- **Route**: `POST /#DeleteDelivery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_delivery(x_amz_target: XAmzTargetDeleteDeliveryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDeliveryErrorBody]`
- **Error**: `DeleteDeliveryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDeliveryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_delivery.py` |
| `DeleteDeliveryErrorBody` | `amazon_cloudwatch/errors/delete_delivery_error.py` |

### client.delivery_api.describe_deliveries

- **Route**: `POST /#DescribeDeliveries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_deliveries(x_amz_target: XAmzTargetDescribeDeliveriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDeliveriesErrorBody]`
- **Error**: `DescribeDeliveriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDeliveriesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_deliveries.py` |
| `DescribeDeliveriesErrorBody` | `amazon_cloudwatch/errors/describe_deliveries_error.py` |

### client.delivery_api.get_delivery

- **Route**: `POST /#GetDelivery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_delivery(x_amz_target: XAmzTargetGetDeliveryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeliveryErrorBody]`
- **Error**: `GetDeliveryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeliveryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_delivery.py` |
| `GetDeliveryErrorBody` | `amazon_cloudwatch/errors/get_delivery_error.py` |

