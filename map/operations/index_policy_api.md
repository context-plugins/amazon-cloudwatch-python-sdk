<!-- Generated file — do not edit; regenerated with the SDK. -->

# IndexPolicyApi — operations

Accessor: `client.index_policy_api` · Source: `amazon_cloudwatch/apis/index_policy_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.index_policy_api.delete_index_policy

- **Route**: `POST /#DeleteIndexPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_index_policy(x_amz_target: XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIndexPolicyErrorBody]`
- **Error**: `DeleteIndexPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_index_policy_api.py` |
| `DeleteIndexPolicyErrorBody` | `amazon_cloudwatch/errors/delete_index_policy_error.py` |

### client.index_policy_api.describe_index_policies

- **Route**: `POST /#DescribeIndexPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_index_policies(x_amz_target: XAmzTargetDescribeIndexPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeIndexPoliciesErrorBody]`
- **Error**: `DescribeIndexPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeIndexPoliciesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_index_policies.py` |
| `DescribeIndexPoliciesErrorBody` | `amazon_cloudwatch/errors/describe_index_policies_error.py` |

### client.index_policy_api.put_index_policy

- **Route**: `POST /#PutIndexPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_index_policy(x_amz_target: XAmzTargetPutIndexPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutIndexPolicyErrorBody]`
- **Error**: `PutIndexPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutIndexPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_index_policy.py` |
| `PutIndexPolicyErrorBody` | `amazon_cloudwatch/errors/put_index_policy_error.py` |

