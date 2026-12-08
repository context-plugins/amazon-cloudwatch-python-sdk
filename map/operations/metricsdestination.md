<!-- Generated file — do not edit; regenerated with the SDK. -->

# Metricsdestination — operations

Accessor: `client.metricsdestination` · Source: `amazon_cloudwatch/apis/metricsdestination.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metricsdestination.delete_rum_metrics_destination

- **Route**: `DELETE /rummetrics/{AppMonitorName}/metricsdestination`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def delete_rum_metrics_destination(app_monitor_name: str, destination: str, *, destination_arn: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_monitor_name`, `destination`
- **Params**: `app_monitor_name` — path `AppMonitorName` · `destination` — query · `destination_arn` — query `destinationArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteRumMetricsDestinationErrorBody]`
- **Error**: `DeleteRumMetricsDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRumMetricsDestinationErrorBody` | `amazon_cloudwatch/errors/delete_rum_metrics_destination_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.metricsdestination.list_rum_metrics_destinations

- **Route**: `GET /rummetrics/{AppMonitorName}/metricsdestination`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def list_rum_metrics_destinations(app_monitor_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_monitor_name`
- **Params**: `app_monitor_name` — path `AppMonitorName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListRumMetricsDestinationsResponse`
- **Returns (raw)**: `ApiResult[ListRumMetricsDestinationsResponse, ListRumMetricsDestinationsErrorBody]`
- **Error**: `ListRumMetricsDestinationsErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRumMetricsDestinationsResponse` | `amazon_cloudwatch/models/list_rum_metrics_destinations_response.py` |
| `ListRumMetricsDestinationsErrorBody` | `amazon_cloudwatch/errors/list_rum_metrics_destinations_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.metricsdestination.put_rum_metrics_destination

- **Route**: `POST /rummetrics/{AppMonitorName}/metricsdestination`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def put_rum_metrics_destination(app_monitor_name: str, *, body: RummetricsMetricsdestinationRequest | RummetricsMetricsdestinationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_monitor_name`
- **Params**: `app_monitor_name` — path `AppMonitorName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutRumMetricsDestinationErrorBody]`
- **Error**: `PutRumMetricsDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RummetricsMetricsdestinationRequest` | `amazon_cloudwatch/models/rummetrics_metricsdestination_request.py` |
| `RummetricsMetricsdestinationRequestDict` | `amazon_cloudwatch/models/rummetrics_metricsdestination_request.py` |
| `PutRumMetricsDestinationErrorBody` | `amazon_cloudwatch/errors/put_rum_metrics_destination_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

