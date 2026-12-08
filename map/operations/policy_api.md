<!-- Generated file — do not edit; regenerated with the SDK. -->

# PolicyApi — operations

Accessor: `client.policy_api` · Source: `amazon_cloudwatch/apis/policy_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policy_api.delete_resource_policy

- **Route**: `DELETE /appmonitor/{Name}/policy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def delete_resource_policy(name: str, *, policy_revision_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `policy_revision_id` — query `policyRevisionId`
- **Returns (parsed)**: `DeleteResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[DeleteResourcePolicyResponse, DeleteResourcePolicyErrorBody]`
- **Error**: `DeleteResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidPolicyRevisionIdException` [400] · `RumAccessDeniedException` [403] · `PolicyNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteResourcePolicyResponse` | `amazon_cloudwatch/models/delete_resource_policy_response.py` |
| `DeleteResourcePolicyErrorBody` | `amazon_cloudwatch/errors/delete_resource_policy_error.py` |
| `InvalidPolicyRevisionIdException` | `amazon_cloudwatch/models/invalid_policy_revision_id_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `PolicyNotFoundException` | `amazon_cloudwatch/models/policy_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.policy_api.get_resource_policy

- **Route**: `GET /appmonitor/{Name}/policy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def get_resource_policy(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `GetResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]`
- **Error**: `GetResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `PolicyNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetResourcePolicyResponse` | `amazon_cloudwatch/models/get_resource_policy_response.py` |
| `GetResourcePolicyErrorBody` | `amazon_cloudwatch/errors/get_resource_policy_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `PolicyNotFoundException` | `amazon_cloudwatch/models/policy_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.policy_api.put_resource_policy

- **Route**: `PUT /appmonitor/{Name}/policy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def put_resource_policy(name: str, *, body: AppmonitorPolicyRequest | AppmonitorPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `RumPutResourcePolicyResponse`
- **Returns (raw)**: `ApiResult[RumPutResourcePolicyResponse, PutResourcePolicyErrorBody]`
- **Error**: `PutResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidPolicyRevisionIdException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppmonitorPolicyRequest` | `amazon_cloudwatch/models/appmonitor_policy_request.py` |
| `AppmonitorPolicyRequestDict` | `amazon_cloudwatch/models/appmonitor_policy_request.py` |
| `RumPutResourcePolicyResponse` | `amazon_cloudwatch/models/rum_put_resource_policy_response.py` |
| `PutResourcePolicyErrorBody` | `amazon_cloudwatch/errors/put_resource_policy_error.py` |
| `InvalidPolicyRevisionIdException` | `amazon_cloudwatch/models/invalid_policy_revision_id_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

