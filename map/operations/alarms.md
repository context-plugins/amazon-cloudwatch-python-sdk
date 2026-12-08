<!-- Generated file — do not edit; regenerated with the SDK. -->

# Alarms — operations

Accessor: `client.alarms` · Source: `amazon_cloudwatch/apis/alarms.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.alarms.delete_alarms

- **Route**: `POST /#DeleteAlarms`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def delete_alarms(x_amz_target: XAmzTargetAmazonCloudWatchAlarmsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAlarmsErrorBody]`
- **Error**: `DeleteAlarmsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchAlarmsApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_alarms_api.py` |
| `DeleteAlarmsErrorBody` | `amazon_cloudwatch/errors/delete_alarms_error.py` |

### client.alarms.describe_alarms

- **Route**: `POST /#DescribeAlarms`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def describe_alarms(x_amz_target: XAmzTargetDescribeAlarmsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAlarmsErrorBody]`
- **Error**: `DescribeAlarmsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAlarmsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_alarms.py` |
| `DescribeAlarmsErrorBody` | `amazon_cloudwatch/errors/describe_alarms_error.py` |

### client.alarms.describe_alarms_for_metric

- **Route**: `POST /#DescribeAlarmsForMetric`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def describe_alarms_for_metric(x_amz_target: XAmzTargetDescribeAlarmsForMetricOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAlarmsForMetricOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_alarms_for_metric.py` |

### client.alarms.put_metric_alarm

- **Route**: `POST /#PutMetricAlarm`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_metric_alarm(x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutMetricAlarmErrorBody]`
- **Error**: `PutMetricAlarmErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutMetricAlarmOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_metric_alarm.py` |
| `PutMetricAlarmErrorBody` | `amazon_cloudwatch/errors/put_metric_alarm_error.py` |

