<!-- Generated file — do not edit; regenerated with the SDK. -->

# AnomalyDetectorApi — operations

Accessor: `client.anomaly_detector_api` · Source: `amazon_cloudwatch/apis/anomaly_detector_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.anomaly_detector_api.delete_anomaly_detector

- **Route**: `POST /#DeleteAnomalyDetector`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def delete_anomaly_detector(x_amz_target: XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAnomalyDetectorErrorBody]`
- **Error**: `DeleteAnomalyDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_anomaly_detector_api.py` |
| `DeleteAnomalyDetectorErrorBody` | `amazon_cloudwatch/errors/delete_anomaly_detector_error.py` |

### client.anomaly_detector_api.describe_anomaly_detectors

- **Route**: `POST /#DescribeAnomalyDetectors`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def describe_anomaly_detectors(x_amz_target: XAmzTargetDescribeAnomalyDetectorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAnomalyDetectorsErrorBody]`
- **Error**: `DescribeAnomalyDetectorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAnomalyDetectorsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_anomaly_detectors.py` |
| `DescribeAnomalyDetectorsErrorBody` | `amazon_cloudwatch/errors/describe_anomaly_detectors_error.py` |

### client.anomaly_detector_api.put_anomaly_detector

- **Route**: `POST /#PutAnomalyDetector`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_anomaly_detector(x_amz_target: XAmzTargetPutAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAnomalyDetectorErrorBody]`
- **Error**: `PutAnomalyDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAnomalyDetectorOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_anomaly_detector.py` |
| `PutAnomalyDetectorErrorBody` | `amazon_cloudwatch/errors/put_anomaly_detector_error.py` |

