<!-- Generated file — do not edit; regenerated with the SDK. -->

# Query — operations

Accessor: `client.query` · Source: `amazon_cloudwatch/apis/query.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.query.describe_queries

- **Route**: `POST /#DescribeQueries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_queries(x_amz_target: XAmzTargetAmazonCloudWatchQueryApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeQueriesErrorBody]`
- **Error**: `DescribeQueriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchQueryApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_query_api.py` |
| `DescribeQueriesErrorBody` | `amazon_cloudwatch/errors/describe_queries_error.py` |

### client.query.start_query2

- **Route**: `POST /#StartQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_query2(x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartQuery2ErrorBody]`
- **Error**: `StartQuery2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartQueryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_start_query.py` |
| `StartQuery2ErrorBody` | `amazon_cloudwatch/errors/start_query2_error.py` |

### client.query.start_query_amazon_cloud_watch_query_api

- **Route**: `POST /v20210603/Monitors/{MonitorName}/Queries`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def start_query_amazon_cloud_watch_query_api(monitor_name: str, *, body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`
- **Params**: `monitor_name` — path `MonitorName` · `body` — JSON body
- **Returns (parsed)**: `StartQueryOutput`
- **Returns (raw)**: `ApiResult[StartQueryOutput, StartQueryAmazonCloudWatchQueryApiErrorBody]`
- **Error**: `StartQueryAmazonCloudWatchQueryApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V20210603MonitorsQueriesRequest` | `amazon_cloudwatch/models/v20210603_monitors_queries_request.py` |
| `V20210603MonitorsQueriesRequestDict` | `amazon_cloudwatch/models/v20210603_monitors_queries_request.py` |
| `StartQueryOutput` | `amazon_cloudwatch/models/start_query_output.py` |
| `StartQueryAmazonCloudWatchQueryApiErrorBody` | `amazon_cloudwatch/errors/start_query_amazon_cloud_watch_query_api_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.query.stop_query2

- **Route**: `POST /#StopQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_query2(x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopQuery2ErrorBody]`
- **Error**: `StopQuery2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopQueryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_stop_query.py` |
| `StopQuery2ErrorBody` | `amazon_cloudwatch/errors/stop_query2_error.py` |

### client.query.stop_query_amazon_cloud_watch_query_api

- **Route**: `DELETE /v20210603/Monitors/{MonitorName}/Queries/{QueryId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def stop_query_amazon_cloud_watch_query_api(monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`, `query_id`
- **Params**: `monitor_name` — path `MonitorName` · `query_id` — path `QueryId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopQueryAmazonCloudWatchQueryApiErrorBody]`
- **Error**: `StopQueryAmazonCloudWatchQueryApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopQueryAmazonCloudWatchQueryApiErrorBody` | `amazon_cloudwatch/errors/stop_query_amazon_cloud_watch_query_api_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

