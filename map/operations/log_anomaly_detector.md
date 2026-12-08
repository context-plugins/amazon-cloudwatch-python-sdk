<!-- Generated file — do not edit; regenerated with the SDK. -->

# LogAnomalyDetector — operations

Accessor: `client.log_anomaly_detector` · Source: `amazon_cloudwatch/apis/log_anomaly_detector.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.log_anomaly_detector.create_log_anomaly_detector

- **Route**: `POST /#CreateLogAnomalyDetector`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_log_anomaly_detector(x_amz_target: XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLogAnomalyDetectorErrorBody]`
- **Error**: `CreateLogAnomalyDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_log_anomaly_detector_api.py` |
| `CreateLogAnomalyDetectorErrorBody` | `amazon_cloudwatch/errors/create_log_anomaly_detector_error.py` |

### client.log_anomaly_detector.delete_log_anomaly_detector

- **Route**: `POST /#DeleteLogAnomalyDetector`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_log_anomaly_detector(x_amz_target: XAmzTargetDeleteLogAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLogAnomalyDetectorErrorBody]`
- **Error**: `DeleteLogAnomalyDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLogAnomalyDetectorOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_log_anomaly_detector.py` |
| `DeleteLogAnomalyDetectorErrorBody` | `amazon_cloudwatch/errors/delete_log_anomaly_detector_error.py` |

### client.log_anomaly_detector.get_log_anomaly_detector

- **Route**: `POST /#GetLogAnomalyDetector`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_log_anomaly_detector(x_amz_target: XAmzTargetGetLogAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLogAnomalyDetectorErrorBody]`
- **Error**: `GetLogAnomalyDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLogAnomalyDetectorOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_log_anomaly_detector.py` |
| `GetLogAnomalyDetectorErrorBody` | `amazon_cloudwatch/errors/get_log_anomaly_detector_error.py` |

### client.log_anomaly_detector.list_log_anomaly_detectors

- **Route**: `POST /#ListLogAnomalyDetectors`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_log_anomaly_detectors(x_amz_target: XAmzTargetListLogAnomalyDetectorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLogAnomalyDetectorsErrorBody]`
- **Error**: `ListLogAnomalyDetectorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLogAnomalyDetectorsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_log_anomaly_detectors.py` |
| `ListLogAnomalyDetectorsErrorBody` | `amazon_cloudwatch/errors/list_log_anomaly_detectors_error.py` |

### client.log_anomaly_detector.update_log_anomaly_detector

- **Route**: `POST /#UpdateLogAnomalyDetector`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_log_anomaly_detector(x_amz_target: XAmzTargetUpdateLogAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLogAnomalyDetectorErrorBody]`
- **Error**: `UpdateLogAnomalyDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLogAnomalyDetectorOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_log_anomaly_detector.py` |
| `UpdateLogAnomalyDetectorErrorBody` | `amazon_cloudwatch/errors/update_log_anomaly_detector_error.py` |

