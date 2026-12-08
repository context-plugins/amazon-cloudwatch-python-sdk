<!-- Generated file — do not edit; regenerated with the SDK. -->

# DeliveryDestinationPolicy — operations

Accessor: `client.delivery_destination_policy` · Source: `amazon_cloudwatch/apis/delivery_destination_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.delivery_destination_policy.delete_delivery_destination_policy

- **Route**: `POST /#DeleteDeliveryDestinationPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_delivery_destination_policy(x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDeliveryDestinationPolicyErrorBody]`
- **Error**: `DeleteDeliveryDestinationPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_delivery_destination_policy_api.py` |
| `DeleteDeliveryDestinationPolicyErrorBody` | `amazon_cloudwatch/errors/delete_delivery_destination_policy_error.py` |

### client.delivery_destination_policy.get_delivery_destination_policy

- **Route**: `POST /#GetDeliveryDestinationPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_delivery_destination_policy(x_amz_target: XAmzTargetGetDeliveryDestinationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeliveryDestinationPolicyErrorBody]`
- **Error**: `GetDeliveryDestinationPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeliveryDestinationPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_delivery_destination_policy.py` |
| `GetDeliveryDestinationPolicyErrorBody` | `amazon_cloudwatch/errors/get_delivery_destination_policy_error.py` |

### client.delivery_destination_policy.put_delivery_destination_policy

- **Route**: `POST /#PutDeliveryDestinationPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_delivery_destination_policy(x_amz_target: XAmzTargetPutDeliveryDestinationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutDeliveryDestinationPolicyErrorBody]`
- **Error**: `PutDeliveryDestinationPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutDeliveryDestinationPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_delivery_destination_policy.py` |
| `PutDeliveryDestinationPolicyErrorBody` | `amazon_cloudwatch/errors/put_delivery_destination_policy_error.py` |

