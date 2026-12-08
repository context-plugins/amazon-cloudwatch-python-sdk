<!-- Generated file — do not edit; regenerated with the SDK. -->

# ResourcePolicyApi — operations

Accessor: `client.resource_policy_api` · Source: `amazon_cloudwatch/apis/resource_policy_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resource_policy_api.delete_resource_policy2

- **Route**: `POST /#DeleteResourcePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_resource_policy2(x_amz_target: XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteResourcePolicy2ErrorBody]`
- **Error**: `DeleteResourcePolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_resource_policy_api.py` |
| `DeleteResourcePolicy2ErrorBody` | `amazon_cloudwatch/errors/delete_resource_policy2_error.py` |

### client.resource_policy_api.describe_resource_policies

- **Route**: `POST /#DescribeResourcePolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_resource_policies(x_amz_target: XAmzTargetDescribeResourcePoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeResourcePoliciesErrorBody]`
- **Error**: `DescribeResourcePoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeResourcePoliciesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_resource_policies.py` |
| `DescribeResourcePoliciesErrorBody` | `amazon_cloudwatch/errors/describe_resource_policies_error.py` |

### client.resource_policy_api.put_resource_policy2

- **Route**: `POST /#PutResourcePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_resource_policy2(x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutResourcePolicy2ErrorBody]`
- **Error**: `PutResourcePolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutResourcePolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_resource_policy.py` |
| `PutResourcePolicy2ErrorBody` | `amazon_cloudwatch/errors/put_resource_policy2_error.py` |

