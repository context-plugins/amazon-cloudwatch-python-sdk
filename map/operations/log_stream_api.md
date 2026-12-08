<!-- Generated file — do not edit; regenerated with the SDK. -->

# LogStreamApi — operations

Accessor: `client.log_stream_api` · Source: `amazon_cloudwatch/apis/log_stream_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.log_stream_api.create_log_stream

- **Route**: `POST /#CreateLogStream`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_log_stream(x_amz_target: XAmzTargetAmazonCloudWatchLogStreamApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLogStreamErrorBody]`
- **Error**: `CreateLogStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchLogStreamApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_log_stream_api.py` |
| `CreateLogStreamErrorBody` | `amazon_cloudwatch/errors/create_log_stream_error.py` |

### client.log_stream_api.delete_log_stream

- **Route**: `POST /#DeleteLogStream`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_log_stream(x_amz_target: XAmzTargetDeleteLogStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLogStreamErrorBody]`
- **Error**: `DeleteLogStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLogStreamOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_log_stream.py` |
| `DeleteLogStreamErrorBody` | `amazon_cloudwatch/errors/delete_log_stream_error.py` |

### client.log_stream_api.describe_log_streams

- **Route**: `POST /#DescribeLogStreams`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_log_streams(x_amz_target: XAmzTargetDescribeLogStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLogStreamsErrorBody]`
- **Error**: `DescribeLogStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLogStreamsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_log_streams.py` |
| `DescribeLogStreamsErrorBody` | `amazon_cloudwatch/errors/describe_log_streams_error.py` |

