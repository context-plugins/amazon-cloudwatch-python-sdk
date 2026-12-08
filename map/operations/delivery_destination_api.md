<!-- Generated file — do not edit; regenerated with the SDK. -->

# DeliveryDestinationApi — operations

Accessor: `client.delivery_destination_api` · Source: `amazon_cloudwatch/apis/delivery_destination_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.delivery_destination_api.delete_delivery_destination

- **Route**: `POST /#DeleteDeliveryDestination`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_delivery_destination(x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDeliveryDestinationErrorBody]`
- **Error**: `DeleteDeliveryDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_delivery_destination_api.py` |
| `DeleteDeliveryDestinationErrorBody` | `amazon_cloudwatch/errors/delete_delivery_destination_error.py` |

### client.delivery_destination_api.describe_delivery_destinations

- **Route**: `POST /#DescribeDeliveryDestinations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_delivery_destinations(x_amz_target: XAmzTargetDescribeDeliveryDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDeliveryDestinationsErrorBody]`
- **Error**: `DescribeDeliveryDestinationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDeliveryDestinationsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_delivery_destinations.py` |
| `DescribeDeliveryDestinationsErrorBody` | `amazon_cloudwatch/errors/describe_delivery_destinations_error.py` |

### client.delivery_destination_api.get_delivery_destination

- **Route**: `POST /#GetDeliveryDestination`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_delivery_destination(x_amz_target: XAmzTargetGetDeliveryDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeliveryDestinationErrorBody]`
- **Error**: `GetDeliveryDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeliveryDestinationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_delivery_destination.py` |
| `GetDeliveryDestinationErrorBody` | `amazon_cloudwatch/errors/get_delivery_destination_error.py` |

### client.delivery_destination_api.put_delivery_destination

- **Route**: `POST /#PutDeliveryDestination`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_delivery_destination(x_amz_target: XAmzTargetPutDeliveryDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutDeliveryDestinationErrorBody]`
- **Error**: `PutDeliveryDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutDeliveryDestinationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_delivery_destination.py` |
| `PutDeliveryDestinationErrorBody` | `amazon_cloudwatch/errors/put_delivery_destination_error.py` |

