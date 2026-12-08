<!-- Generated file — do not edit; regenerated with the SDK. -->

# MetricFilterApi — operations

Accessor: `client.metric_filter_api` · Source: `amazon_cloudwatch/apis/metric_filter_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metric_filter_api.delete_metric_filter

- **Route**: `POST /#DeleteMetricFilter`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_metric_filter(x_amz_target: XAmzTargetAmazonCloudWatchMetricFilterApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteMetricFilterErrorBody]`
- **Error**: `DeleteMetricFilterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchMetricFilterApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_metric_filter_api.py` |
| `DeleteMetricFilterErrorBody` | `amazon_cloudwatch/errors/delete_metric_filter_error.py` |

### client.metric_filter_api.describe_metric_filters

- **Route**: `POST /#DescribeMetricFilters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_metric_filters(x_amz_target: XAmzTargetDescribeMetricFiltersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMetricFiltersErrorBody]`
- **Error**: `DescribeMetricFiltersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMetricFiltersOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_metric_filters.py` |
| `DescribeMetricFiltersErrorBody` | `amazon_cloudwatch/errors/describe_metric_filters_error.py` |

### client.metric_filter_api.put_metric_filter

- **Route**: `POST /#PutMetricFilter`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_metric_filter(x_amz_target: XAmzTargetPutMetricFilterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutMetricFilterErrorBody]`
- **Error**: `PutMetricFilterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutMetricFilterOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_metric_filter.py` |
| `PutMetricFilterErrorBody` | `amazon_cloudwatch/errors/put_metric_filter_error.py` |

### client.metric_filter_api.test_metric_filter

- **Route**: `POST /#TestMetricFilter`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def test_metric_filter(x_amz_target: XAmzTargetTestMetricFilterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestMetricFilterErrorBody]`
- **Error**: `TestMetricFilterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTestMetricFilterOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_test_metric_filter.py` |
| `TestMetricFilterErrorBody` | `amazon_cloudwatch/errors/test_metric_filter_error.py` |

