<!-- Generated file — do not edit; regenerated with the SDK. -->

# LogPatternApi — operations

Accessor: `client.log_pattern_api` · Source: `amazon_cloudwatch/apis/log_pattern_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.log_pattern_api.create_log_pattern

- **Route**: `POST /#CreateLogPattern`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def create_log_pattern(x_amz_target: XAmzTargetAmazonCloudWatchLogPatternApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLogPatternErrorBody]`
- **Error**: `CreateLogPatternErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchLogPatternApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_log_pattern_api.py` |
| `CreateLogPatternErrorBody` | `amazon_cloudwatch/errors/create_log_pattern_error.py` |

### client.log_pattern_api.delete_log_pattern

- **Route**: `POST /#DeleteLogPattern`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def delete_log_pattern(x_amz_target: XAmzTargetDeleteLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLogPatternErrorBody]`
- **Error**: `DeleteLogPatternErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLogPatternOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_log_pattern.py` |
| `DeleteLogPatternErrorBody` | `amazon_cloudwatch/errors/delete_log_pattern_error.py` |

### client.log_pattern_api.describe_log_pattern

- **Route**: `POST /#DescribeLogPattern`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def describe_log_pattern(x_amz_target: XAmzTargetDescribeLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLogPatternErrorBody]`
- **Error**: `DescribeLogPatternErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLogPatternOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_log_pattern.py` |
| `DescribeLogPatternErrorBody` | `amazon_cloudwatch/errors/describe_log_pattern_error.py` |

### client.log_pattern_api.list_log_patterns

- **Route**: `POST /#ListLogPatterns`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def list_log_patterns(x_amz_target: XAmzTargetListLogPatternsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLogPatternsErrorBody]`
- **Error**: `ListLogPatternsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLogPatternsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_log_patterns.py` |
| `ListLogPatternsErrorBody` | `amazon_cloudwatch/errors/list_log_patterns_error.py` |

### client.log_pattern_api.update_log_pattern

- **Route**: `POST /#UpdateLogPattern`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def update_log_pattern(x_amz_target: XAmzTargetUpdateLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLogPatternErrorBody]`
- **Error**: `UpdateLogPatternErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLogPatternOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_log_pattern.py` |
| `UpdateLogPatternErrorBody` | `amazon_cloudwatch/errors/update_log_pattern_error.py` |

