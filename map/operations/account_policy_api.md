<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccountPolicyApi — operations

Accessor: `client.account_policy_api` · Source: `amazon_cloudwatch/apis/account_policy_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.account_policy_api.delete_account_policy

- **Route**: `POST /#DeleteAccountPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_account_policy(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccountPolicyErrorBody]`
- **Error**: `DeleteAccountPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_cloudwatch/models/enums/x_amz_target.py` |
| `DeleteAccountPolicyErrorBody` | `amazon_cloudwatch/errors/delete_account_policy_error.py` |

### client.account_policy_api.describe_account_policies

- **Route**: `POST /#DescribeAccountPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_account_policies(x_amz_target: XAmzTargetDescribeAccountPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAccountPoliciesErrorBody]`
- **Error**: `DescribeAccountPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAccountPoliciesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_account_policies.py` |
| `DescribeAccountPoliciesErrorBody` | `amazon_cloudwatch/errors/describe_account_policies_error.py` |

### client.account_policy_api.put_account_policy

- **Route**: `POST /#PutAccountPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_account_policy(x_amz_target: XAmzTargetPutAccountPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAccountPolicyErrorBody]`
- **Error**: `PutAccountPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAccountPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_account_policy.py` |
| `PutAccountPolicyErrorBody` | `amazon_cloudwatch/errors/put_account_policy_error.py` |

