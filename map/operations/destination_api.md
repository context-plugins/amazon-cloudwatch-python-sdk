<!-- Generated file — do not edit; regenerated with the SDK. -->

# DestinationApi — operations

Accessor: `client.destination_api` · Source: `amazon_cloudwatch/apis/destination_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.destination_api.delete_destination

- **Route**: `POST /#DeleteDestination`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_destination(x_amz_target: XAmzTargetAmazonCloudWatchDestinationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDestinationErrorBody]`
- **Error**: `DeleteDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchDestinationApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_destination_api.py` |
| `DeleteDestinationErrorBody` | `amazon_cloudwatch/errors/delete_destination_error.py` |

### client.destination_api.describe_destinations

- **Route**: `POST /#DescribeDestinations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_destinations(x_amz_target: XAmzTargetDescribeDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDestinationsErrorBody]`
- **Error**: `DescribeDestinationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDestinationsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_destinations.py` |
| `DescribeDestinationsErrorBody` | `amazon_cloudwatch/errors/describe_destinations_error.py` |

### client.destination_api.put_destination

- **Route**: `POST /#PutDestination`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_destination(x_amz_target: XAmzTargetPutDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutDestinationErrorBody]`
- **Error**: `PutDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutDestinationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_destination.py` |
| `PutDestinationErrorBody` | `amazon_cloudwatch/errors/put_destination_error.py` |

