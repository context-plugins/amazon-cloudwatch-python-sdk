<!-- Generated file — do not edit; regenerated with the SDK. -->

# MetricStream — operations

Accessor: `client.metric_stream` · Source: `amazon_cloudwatch/apis/metric_stream.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metric_stream.delete_metric_stream

- **Route**: `POST /#DeleteMetricStream`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def delete_metric_stream(x_amz_target: XAmzTargetAmazonCloudWatchMetricStreamApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteMetricStreamErrorBody]`
- **Error**: `DeleteMetricStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchMetricStreamApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_metric_stream_api.py` |
| `DeleteMetricStreamErrorBody` | `amazon_cloudwatch/errors/delete_metric_stream_error.py` |

### client.metric_stream.get_metric_stream

- **Route**: `POST /#GetMetricStream`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_metric_stream(x_amz_target: XAmzTargetGetMetricStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetMetricStreamErrorBody]`
- **Error**: `GetMetricStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetMetricStreamOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_metric_stream.py` |
| `GetMetricStreamErrorBody` | `amazon_cloudwatch/errors/get_metric_stream_error.py` |

### client.metric_stream.list_metric_streams

- **Route**: `POST /#ListMetricStreams`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def list_metric_streams(x_amz_target: XAmzTargetListMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListMetricStreamsErrorBody]`
- **Error**: `ListMetricStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListMetricStreamsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_metric_streams.py` |
| `ListMetricStreamsErrorBody` | `amazon_cloudwatch/errors/list_metric_streams_error.py` |

### client.metric_stream.put_metric_stream

- **Route**: `POST /#PutMetricStream`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_metric_stream(x_amz_target: XAmzTargetPutMetricStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutMetricStreamErrorBody]`
- **Error**: `PutMetricStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutMetricStreamOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_metric_stream.py` |
| `PutMetricStreamErrorBody` | `amazon_cloudwatch/errors/put_metric_stream_error.py` |

### client.metric_stream.start_metric_streams

- **Route**: `POST /#StartMetricStreams`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def start_metric_streams(x_amz_target: XAmzTargetStartMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartMetricStreamsErrorBody]`
- **Error**: `StartMetricStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartMetricStreamsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_start_metric_streams.py` |
| `StartMetricStreamsErrorBody` | `amazon_cloudwatch/errors/start_metric_streams_error.py` |

### client.metric_stream.stop_metric_streams

- **Route**: `POST /#StopMetricStreams`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def stop_metric_streams(x_amz_target: XAmzTargetStopMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopMetricStreamsErrorBody]`
- **Error**: `StopMetricStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopMetricStreamsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_stop_metric_streams.py` |
| `StopMetricStreamsErrorBody` | `amazon_cloudwatch/errors/stop_metric_streams_error.py` |

