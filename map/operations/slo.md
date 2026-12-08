<!-- Generated file — do not edit; regenerated with the SDK. -->

# Slo — operations

Accessor: `client.slo` · Source: `amazon_cloudwatch/apis/slo.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.slo.create_service_level_objective

- **Route**: `POST /slo`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def create_service_level_objective(*, body: SloRequest | SloRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateServiceLevelObjectiveOutput`
- **Returns (raw)**: `ApiResult[CreateServiceLevelObjectiveOutput, CreateServiceLevelObjectiveErrorBody]`
- **Error**: `CreateServiceLevelObjectiveErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsServiceQuotaExceededException` [402] · `ApplicationSignalsAccessDeniedException` [403] · `ApplicationSignalsConflictException` [409] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SloRequest` | `amazon_cloudwatch/models/slo_request.py` |
| `SloRequestDict` | `amazon_cloudwatch/models/slo_request.py` |
| `CreateServiceLevelObjectiveOutput` | `amazon_cloudwatch/models/create_service_level_objective_output.py` |
| `CreateServiceLevelObjectiveErrorBody` | `amazon_cloudwatch/errors/create_service_level_objective_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsServiceQuotaExceededException` | `amazon_cloudwatch/models/application_signals_service_quota_exceeded_exception.py` |
| `ApplicationSignalsAccessDeniedException` | `amazon_cloudwatch/models/application_signals_access_denied_exception.py` |
| `ApplicationSignalsConflictException` | `amazon_cloudwatch/models/application_signals_conflict_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.slo.delete_service_level_objective

- **Route**: `DELETE /slo/{Id}`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def delete_service_level_objective(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteServiceLevelObjectiveErrorBody]`
- **Error**: `DeleteServiceLevelObjectiveErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteServiceLevelObjectiveErrorBody` | `amazon_cloudwatch/errors/delete_service_level_objective_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.slo.get_service_level_objective

- **Route**: `GET /slo/{Id}`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def get_service_level_objective(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetServiceLevelObjectiveOutput`
- **Returns (raw)**: `ApiResult[GetServiceLevelObjectiveOutput, GetServiceLevelObjectiveErrorBody]`
- **Error**: `GetServiceLevelObjectiveErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetServiceLevelObjectiveOutput` | `amazon_cloudwatch/models/get_service_level_objective_output.py` |
| `GetServiceLevelObjectiveErrorBody` | `amazon_cloudwatch/errors/get_service_level_objective_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.slo.list_service_level_objectives2

- **Route**: `POST /slos`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_service_level_objectives2(*, operation_name: str | None = None, max_results: int | None = None, next_token: str | None = None, include_linked_accounts: bool | None = None, slo_owner_aws_account_id: str | None = None, body: SlosRequest | SlosRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `operation_name` — query `OperationName` · `max_results` — query `MaxResults` · `next_token` — query `NextToken` · `include_linked_accounts` — query `IncludeLinkedAccounts` · `slo_owner_aws_account_id` — query `SloOwnerAwsAccountId` · `body` — JSON body
- **Returns (parsed)**: `ListServiceLevelObjectivesOutput`
- **Returns (raw)**: `ApiResult[ListServiceLevelObjectivesOutput, ListServiceLevelObjectives2ErrorBody]`
- **Error**: `ListServiceLevelObjectives2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SlosRequest` | `amazon_cloudwatch/models/slos_request.py` |
| `SlosRequestDict` | `amazon_cloudwatch/models/slos_request.py` |
| `ListServiceLevelObjectivesOutput` | `amazon_cloudwatch/models/list_service_level_objectives_output.py` |
| `ListServiceLevelObjectives2ErrorBody` | `amazon_cloudwatch/errors/list_service_level_objectives2_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.slo.update_service_level_objective

- **Route**: `PATCH /slo/{Id}`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def update_service_level_objective(id_: str, *, body: SloRequestUpdateServiceLevelObjective | SloRequestUpdateServiceLevelObjectiveDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `UpdateServiceLevelObjectiveOutput`
- **Returns (raw)**: `ApiResult[UpdateServiceLevelObjectiveOutput, UpdateServiceLevelObjectiveErrorBody]`
- **Error**: `UpdateServiceLevelObjectiveErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SloRequestUpdateServiceLevelObjective` | `amazon_cloudwatch/models/slo_request_update_service_level_objective.py` |
| `SloRequestUpdateServiceLevelObjectiveDict` | `amazon_cloudwatch/models/slo_request_update_service_level_objective.py` |
| `UpdateServiceLevelObjectiveOutput` | `amazon_cloudwatch/models/update_service_level_objective_output.py` |
| `UpdateServiceLevelObjectiveErrorBody` | `amazon_cloudwatch/errors/update_service_level_objective_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

