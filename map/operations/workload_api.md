<!-- Generated file — do not edit; regenerated with the SDK. -->

# WorkloadApi — operations

Accessor: `client.workload_api` · Source: `amazon_cloudwatch/apis/workload_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workload_api.add_workload

- **Route**: `POST /#AddWorkload`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def add_workload(x_amz_target: XAmzTargetAmazonCloudWatchWorkloadApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddWorkloadErrorBody]`
- **Error**: `AddWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchWorkloadApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_workload_api.py` |
| `AddWorkloadErrorBody` | `amazon_cloudwatch/errors/add_workload_error.py` |

### client.workload_api.describe_workload

- **Route**: `POST /#DescribeWorkload`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def describe_workload(x_amz_target: XAmzTargetDescribeWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeWorkloadErrorBody]`
- **Error**: `DescribeWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeWorkloadOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_workload.py` |
| `DescribeWorkloadErrorBody` | `amazon_cloudwatch/errors/describe_workload_error.py` |

### client.workload_api.list_workloads

- **Route**: `POST /#ListWorkloads`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def list_workloads(x_amz_target: XAmzTargetListWorkloadsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListWorkloadsErrorBody]`
- **Error**: `ListWorkloadsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListWorkloadsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_workloads.py` |
| `ListWorkloadsErrorBody` | `amazon_cloudwatch/errors/list_workloads_error.py` |

### client.workload_api.remove_workload

- **Route**: `POST /#RemoveWorkload`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def remove_workload(x_amz_target: XAmzTargetRemoveWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveWorkloadErrorBody]`
- **Error**: `RemoveWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveWorkloadOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_remove_workload.py` |
| `RemoveWorkloadErrorBody` | `amazon_cloudwatch/errors/remove_workload_error.py` |

### client.workload_api.update_workload

- **Route**: `POST /#UpdateWorkload`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def update_workload(x_amz_target: XAmzTargetUpdateWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateWorkloadErrorBody]`
- **Error**: `UpdateWorkloadErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateWorkloadOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_workload.py` |
| `UpdateWorkloadErrorBody` | `amazon_cloudwatch/errors/update_workload_error.py` |

