<!-- Generated file — do not edit; regenerated with the SDK. -->

# Metrics — operations

Accessor: `client.metrics` · Source: `amazon_cloudwatch/apis/metrics.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metrics.batch_create_rum_metric_definitions

- **Route**: `POST /rummetrics/{AppMonitorName}/metrics`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def batch_create_rum_metric_definitions(app_monitor_name: str, *, body: RummetricsMetricsRequest | RummetricsMetricsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_monitor_name`
- **Params**: `app_monitor_name` — path `AppMonitorName` · `body` — JSON body
- **Returns (parsed)**: `BatchCreateRumMetricDefinitionsResponse`
- **Returns (raw)**: `ApiResult[BatchCreateRumMetricDefinitionsResponse, BatchCreateRumMetricDefinitionsErrorBody]`
- **Error**: `BatchCreateRumMetricDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumServiceQuotaExceededException` [402] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RummetricsMetricsRequest` | `amazon_cloudwatch/models/rummetrics_metrics_request.py` |
| `RummetricsMetricsRequestDict` | `amazon_cloudwatch/models/rummetrics_metrics_request.py` |
| `BatchCreateRumMetricDefinitionsResponse` | `amazon_cloudwatch/models/batch_create_rum_metric_definitions_response.py` |
| `BatchCreateRumMetricDefinitionsErrorBody` | `amazon_cloudwatch/errors/batch_create_rum_metric_definitions_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumServiceQuotaExceededException` | `amazon_cloudwatch/models/rum_service_quota_exceeded_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.metrics.batch_delete_rum_metric_definitions

- **Route**: `DELETE /rummetrics/{AppMonitorName}/metrics`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def batch_delete_rum_metric_definitions(app_monitor_name: str, destination: str, metric_definition_ids: list[str], *, destination_arn: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_monitor_name`, `destination`, `metric_definition_ids`
- **Params**: `app_monitor_name` — path `AppMonitorName` · `destination` — query · `metric_definition_ids` — query `metricDefinitionIds` · `destination_arn` — query `destinationArn`
- **Returns (parsed)**: `BatchDeleteRumMetricDefinitionsResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteRumMetricDefinitionsResponse, BatchDeleteRumMetricDefinitionsErrorBody]`
- **Error**: `BatchDeleteRumMetricDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchDeleteRumMetricDefinitionsResponse` | `amazon_cloudwatch/models/batch_delete_rum_metric_definitions_response.py` |
| `BatchDeleteRumMetricDefinitionsErrorBody` | `amazon_cloudwatch/errors/batch_delete_rum_metric_definitions_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.metrics.batch_get_rum_metric_definitions

- **Route**: `GET /rummetrics/{AppMonitorName}/metrics`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def batch_get_rum_metric_definitions(app_monitor_name: str, destination: str, *, destination_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_monitor_name`, `destination`
- **Params**: `app_monitor_name` — path `AppMonitorName` · `destination` — query · `destination_arn` — query `destinationArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `BatchGetRumMetricDefinitionsResponse`
- **Returns (raw)**: `ApiResult[BatchGetRumMetricDefinitionsResponse, BatchGetRumMetricDefinitionsErrorBody]`
- **Error**: `BatchGetRumMetricDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetRumMetricDefinitionsResponse` | `amazon_cloudwatch/models/batch_get_rum_metric_definitions_response.py` |
| `BatchGetRumMetricDefinitionsErrorBody` | `amazon_cloudwatch/errors/batch_get_rum_metric_definitions_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.metrics.get_metric_data2

- **Route**: `POST /#GetMetricData`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_metric_data2(x_amz_target: XAmzTargetGetMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetMetricData2ErrorBody]`
- **Error**: `GetMetricData2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetMetricDataOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_metric_data.py` |
| `GetMetricData2ErrorBody` | `amazon_cloudwatch/errors/get_metric_data2_error.py` |

### client.metrics.get_metric_statistics2

- **Route**: `POST /#GetMetricStatistics`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_metric_statistics2(x_amz_target: XAmzTargetGetMetricStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetMetricStatistics2ErrorBody]`
- **Error**: `GetMetricStatistics2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetMetricStatisticsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_metric_statistics.py` |
| `GetMetricStatistics2ErrorBody` | `amazon_cloudwatch/errors/get_metric_statistics2_error.py` |

### client.metrics.list_metrics

- **Route**: `POST /#ListMetrics`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def list_metrics(x_amz_target: XAmzTargetAmazonCloudWatchMetricsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListMetricsErrorBody]`
- **Error**: `ListMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchMetricsApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_metrics_api.py` |
| `ListMetricsErrorBody` | `amazon_cloudwatch/errors/list_metrics_error.py` |

### client.metrics.put_metric_data2

- **Route**: `POST /#PutMetricData`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_metric_data2(x_amz_target: XAmzTargetPutMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutMetricData2ErrorBody]`
- **Error**: `PutMetricData2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutMetricDataOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_metric_data.py` |
| `PutMetricData2ErrorBody` | `amazon_cloudwatch/errors/put_metric_data2_error.py` |

### client.metrics.update_rum_metric_definition

- **Route**: `PATCH /rummetrics/{AppMonitorName}/metrics`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def update_rum_metric_definition(app_monitor_name: str, *, body: RummetricsMetricsRequestUpdateRumMetricDefinition | RummetricsMetricsRequestUpdateRumMetricDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_monitor_name`
- **Params**: `app_monitor_name` — path `AppMonitorName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateRumMetricDefinitionErrorBody]`
- **Error**: `UpdateRumMetricDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumServiceQuotaExceededException` [402] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `RumConflictException` [409] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RummetricsMetricsRequestUpdateRumMetricDefinition` | `amazon_cloudwatch/models/rummetrics_metrics_request_update_rum_metric_definition.py` |
| `RummetricsMetricsRequestUpdateRumMetricDefinitionDict` | `amazon_cloudwatch/models/rummetrics_metrics_request_update_rum_metric_definition.py` |
| `UpdateRumMetricDefinitionErrorBody` | `amazon_cloudwatch/errors/update_rum_metric_definition_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumServiceQuotaExceededException` | `amazon_cloudwatch/models/rum_service_quota_exceeded_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `RumConflictException` | `amazon_cloudwatch/models/rum_conflict_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

