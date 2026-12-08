<!-- Generated file — do not edit; regenerated with the SDK. -->

# CanaryApi — operations

Accessor: `client.canary_api` · Source: `amazon_cloudwatch/apis/canary_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.canary_api.create_canary

- **Route**: `POST /canary`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_canary(*, body: CanaryRequest | CanaryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCanaryResponse`
- **Returns (raw)**: `ApiResult[CreateCanaryResponse, CreateCanaryErrorBody]`
- **Error**: `CreateCanaryErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `RequestEntityTooLargeException` [413] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CanaryRequest` | `amazon_cloudwatch/models/canary_request.py` |
| `CanaryRequestDict` | `amazon_cloudwatch/models/canary_request.py` |
| `CreateCanaryResponse` | `amazon_cloudwatch/models/create_canary_response.py` |
| `CreateCanaryErrorBody` | `amazon_cloudwatch/errors/create_canary_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `RequestEntityTooLargeException` | `amazon_cloudwatch/models/request_entity_too_large_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.canary_api.delete_canary

- **Route**: `DELETE /canary/{Name}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_canary(name: str, *, delete_lambda: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `delete_lambda` — query `deleteLambda`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCanaryErrorBody]`
- **Error**: `DeleteCanaryErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsResourceNotFoundException` [404] · `ConflictException` [409] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCanaryErrorBody` | `amazon_cloudwatch/errors/delete_canary_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.canary_api.describe_canaries

- **Route**: `POST /canaries`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_canaries(*, body: CanariesRequest | CanariesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeCanariesResponse`
- **Returns (raw)**: `ApiResult[DescribeCanariesResponse, DescribeCanariesErrorBody]`
- **Error**: `DescribeCanariesErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CanariesRequest` | `amazon_cloudwatch/models/canaries_request.py` |
| `CanariesRequestDict` | `amazon_cloudwatch/models/canaries_request.py` |
| `DescribeCanariesResponse` | `amazon_cloudwatch/models/describe_canaries_response.py` |
| `DescribeCanariesErrorBody` | `amazon_cloudwatch/errors/describe_canaries_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.canary_api.describe_canaries_last_run

- **Route**: `POST /canaries/last-run`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_canaries_last_run(*, body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeCanariesLastRunResponse`
- **Returns (raw)**: `ApiResult[DescribeCanariesLastRunResponse, DescribeCanariesLastRunErrorBody]`
- **Error**: `DescribeCanariesLastRunErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CanariesLastRunRequest` | `amazon_cloudwatch/models/canaries_last_run_request.py` |
| `CanariesLastRunRequestDict` | `amazon_cloudwatch/models/canaries_last_run_request.py` |
| `DescribeCanariesLastRunResponse` | `amazon_cloudwatch/models/describe_canaries_last_run_response.py` |
| `DescribeCanariesLastRunErrorBody` | `amazon_cloudwatch/errors/describe_canaries_last_run_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.canary_api.get_canary

- **Route**: `GET /canary/{Name}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_canary(name: str, *, dry_run_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `dry_run_id` — query `dryRunId`
- **Returns (parsed)**: `GetCanaryResponse`
- **Returns (raw)**: `ApiResult[GetCanaryResponse, GetCanaryErrorBody]`
- **Error**: `GetCanaryErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCanaryResponse` | `amazon_cloudwatch/models/get_canary_response.py` |
| `GetCanaryErrorBody` | `amazon_cloudwatch/errors/get_canary_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.canary_api.update_canary

- **Route**: `PATCH /canary/{Name}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_canary(name: str, *, body: CanaryRequestUpdateCanary | CanaryRequestUpdateCanaryDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateCanaryErrorBody]`
- **Error**: `UpdateCanaryErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsAccessDeniedException` [403] · `SyntheticsResourceNotFoundException` [404] · `ConflictException` [409] · `RequestEntityTooLargeException` [413] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CanaryRequestUpdateCanary` | `amazon_cloudwatch/models/canary_request_update_canary.py` |
| `CanaryRequestUpdateCanaryDict` | `amazon_cloudwatch/models/canary_request_update_canary.py` |
| `UpdateCanaryErrorBody` | `amazon_cloudwatch/errors/update_canary_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsAccessDeniedException` | `amazon_cloudwatch/models/synthetics_access_denied_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `RequestEntityTooLargeException` | `amazon_cloudwatch/models/request_entity_too_large_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

