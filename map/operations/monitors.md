<!-- Generated file — do not edit; regenerated with the SDK. -->

# Monitors — operations

Accessor: `client.monitors` · Source: `amazon_cloudwatch/apis/monitors.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.monitors.create_monitor

- **Route**: `POST /v20210603/Monitors`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def create_monitor(*, body: V20210603MonitorsRequest | V20210603MonitorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateMonitorOutput`
- **Returns (raw)**: `ApiResult[CreateMonitorOutput, CreateMonitorErrorBody]`
- **Error**: `CreateMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorConflictException` [409] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V20210603MonitorsRequest` | `amazon_cloudwatch/models/v20210603_monitors_request.py` |
| `V20210603MonitorsRequestDict` | `amazon_cloudwatch/models/v20210603_monitors_request.py` |
| `CreateMonitorOutput` | `amazon_cloudwatch/models/create_monitor_output.py` |
| `CreateMonitorErrorBody` | `amazon_cloudwatch/errors/create_monitor_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorConflictException` | `amazon_cloudwatch/models/internetmonitor_conflict_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.monitors.delete_monitor

- **Route**: `DELETE /v20210603/Monitors/{MonitorName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def delete_monitor(monitor_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`
- **Params**: `monitor_name` — path `MonitorName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMonitorErrorBody]`
- **Error**: `DeleteMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMonitorErrorBody` | `amazon_cloudwatch/errors/delete_monitor_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.monitors.get_monitor

- **Route**: `GET /v20210603/Monitors/{MonitorName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def get_monitor(monitor_name: str, *, linked_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`
- **Params**: `monitor_name` — path `MonitorName` · `linked_account_id` — query `LinkedAccountId`
- **Returns (parsed)**: `GetMonitorOutput`
- **Returns (raw)**: `ApiResult[GetMonitorOutput, GetMonitorErrorBody]`
- **Error**: `GetMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMonitorOutput` | `amazon_cloudwatch/models/get_monitor_output.py` |
| `GetMonitorErrorBody` | `amazon_cloudwatch/errors/get_monitor_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.monitors.list_monitors

- **Route**: `GET /v20210603/Monitors`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def list_monitors(*, next_token: str | None = None, max_results: int | None = None, monitor_status: str | None = None, include_linked_accounts: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `NextToken` · `max_results` — query `MaxResults` · `monitor_status` — query `MonitorStatus` · `include_linked_accounts` — query `IncludeLinkedAccounts`
- **Returns (parsed)**: `ListMonitorsOutput`
- **Returns (raw)**: `ApiResult[ListMonitorsOutput, ListMonitorsErrorBody]`
- **Error**: `ListMonitorsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMonitorsOutput` | `amazon_cloudwatch/models/list_monitors_output.py` |
| `ListMonitorsErrorBody` | `amazon_cloudwatch/errors/list_monitors_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.monitors.update_monitor

- **Route**: `PATCH /v20210603/Monitors/{MonitorName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def update_monitor(monitor_name: str, *, body: V20210603MonitorsRequestUpdateMonitor | V20210603MonitorsRequestUpdateMonitorDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`
- **Params**: `monitor_name` — path `MonitorName` · `body` — JSON body
- **Returns (parsed)**: `UpdateMonitorOutput`
- **Returns (raw)**: `ApiResult[UpdateMonitorOutput, UpdateMonitorErrorBody]`
- **Error**: `UpdateMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorResourceNotFoundException` [404] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V20210603MonitorsRequestUpdateMonitor` | `amazon_cloudwatch/models/v20210603_monitors_request_update_monitor.py` |
| `V20210603MonitorsRequestUpdateMonitorDict` | `amazon_cloudwatch/models/v20210603_monitors_request_update_monitor.py` |
| `UpdateMonitorOutput` | `amazon_cloudwatch/models/update_monitor_output.py` |
| `UpdateMonitorErrorBody` | `amazon_cloudwatch/errors/update_monitor_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorResourceNotFoundException` | `amazon_cloudwatch/models/internetmonitor_resource_not_found_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

