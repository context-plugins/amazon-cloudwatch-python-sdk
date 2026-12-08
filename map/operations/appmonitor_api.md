<!-- Generated file — do not edit; regenerated with the SDK. -->

# AppmonitorApi — operations

Accessor: `client.appmonitor_api` · Source: `amazon_cloudwatch/apis/appmonitor_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.appmonitor_api.create_app_monitor

- **Route**: `POST /appmonitor`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def create_app_monitor(*, body: AppmonitorRequest | AppmonitorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAppMonitorResponse`
- **Returns (raw)**: `ApiResult[CreateAppMonitorResponse, CreateAppMonitorErrorBody]`
- **Error**: `CreateAppMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumServiceQuotaExceededException` [402] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppmonitorRequest` | `amazon_cloudwatch/models/appmonitor_request.py` |
| `AppmonitorRequestDict` | `amazon_cloudwatch/models/appmonitor_request.py` |
| `CreateAppMonitorResponse` | `amazon_cloudwatch/models/create_app_monitor_response.py` |
| `CreateAppMonitorErrorBody` | `amazon_cloudwatch/errors/create_app_monitor_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumServiceQuotaExceededException` | `amazon_cloudwatch/models/rum_service_quota_exceeded_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.appmonitor_api.delete_app_monitor

- **Route**: `DELETE /appmonitor/{Name}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def delete_app_monitor(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAppMonitorErrorBody]`
- **Error**: `DeleteAppMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAppMonitorErrorBody` | `amazon_cloudwatch/errors/delete_app_monitor_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.appmonitor_api.get_app_monitor

- **Route**: `GET /appmonitor/{Name}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def get_app_monitor(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `GetAppMonitorResponse`
- **Returns (raw)**: `ApiResult[GetAppMonitorResponse, GetAppMonitorErrorBody]`
- **Error**: `GetAppMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAppMonitorResponse` | `amazon_cloudwatch/models/get_app_monitor_response.py` |
| `GetAppMonitorErrorBody` | `amazon_cloudwatch/errors/get_app_monitor_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.appmonitor_api.list_app_monitors

- **Route**: `POST /appmonitors`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def list_app_monitors(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAppMonitorsResponse`
- **Returns (raw)**: `ApiResult[ListAppMonitorsResponse, ListAppMonitorsErrorBody]`
- **Error**: `ListAppMonitorsErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAppMonitorsResponse` | `amazon_cloudwatch/models/list_app_monitors_response.py` |
| `ListAppMonitorsErrorBody` | `amazon_cloudwatch/errors/list_app_monitors_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.appmonitor_api.put_rum_events

- **Route**: `POST /appmonitors/{Id}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def put_rum_events(id_: str, *, body: AppmonitorsRequest | AppmonitorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutRumEventsErrorBody]`
- **Error**: `PutRumEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppmonitorsRequest` | `amazon_cloudwatch/models/appmonitors_request.py` |
| `AppmonitorsRequestDict` | `amazon_cloudwatch/models/appmonitors_request.py` |
| `PutRumEventsErrorBody` | `amazon_cloudwatch/errors/put_rum_events_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.appmonitor_api.update_app_monitor

- **Route**: `PATCH /appmonitor/{Name}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def update_app_monitor(name: str, *, body: AppmonitorRequestUpdateAppMonitor | AppmonitorRequestUpdateAppMonitorDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateAppMonitorErrorBody]`
- **Error**: `UpdateAppMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppmonitorRequestUpdateAppMonitor` | `amazon_cloudwatch/models/appmonitor_request_update_app_monitor.py` |
| `AppmonitorRequestUpdateAppMonitorDict` | `amazon_cloudwatch/models/appmonitor_request_update_app_monitor.py` |
| `UpdateAppMonitorErrorBody` | `amazon_cloudwatch/errors/update_app_monitor_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

