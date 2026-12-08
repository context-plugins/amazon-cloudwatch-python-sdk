<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataProtectionPolicy — operations

Accessor: `client.data_protection_policy` · Source: `amazon_cloudwatch/apis/data_protection_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_protection_policy.delete_data_protection_policy

- **Route**: `POST /#DeleteDataProtectionPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_data_protection_policy(x_amz_target: XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDataProtectionPolicyErrorBody]`
- **Error**: `DeleteDataProtectionPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_data_protection_policy_api.py` |
| `DeleteDataProtectionPolicyErrorBody` | `amazon_cloudwatch/errors/delete_data_protection_policy_error.py` |

### client.data_protection_policy.get_data_protection_policy

- **Route**: `POST /#GetDataProtectionPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_data_protection_policy(x_amz_target: XAmzTargetGetDataProtectionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDataProtectionPolicyErrorBody]`
- **Error**: `GetDataProtectionPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDataProtectionPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_data_protection_policy.py` |
| `GetDataProtectionPolicyErrorBody` | `amazon_cloudwatch/errors/get_data_protection_policy_error.py` |

### client.data_protection_policy.put_data_protection_policy

- **Route**: `POST /#PutDataProtectionPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_data_protection_policy(x_amz_target: XAmzTargetPutDataProtectionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutDataProtectionPolicyErrorBody]`
- **Error**: `PutDataProtectionPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutDataProtectionPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_data_protection_policy.py` |
| `PutDataProtectionPolicyErrorBody` | `amazon_cloudwatch/errors/put_data_protection_policy_error.py` |

