<!-- Generated file — do not edit; regenerated with the SDK. -->

# ExportTaskApi — operations

Accessor: `client.export_task_api` · Source: `amazon_cloudwatch/apis/export_task_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.export_task_api.cancel_export_task

- **Route**: `POST /#CancelExportTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_export_task(x_amz_target: XAmzTargetAmazonCloudWatchExportTaskApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelExportTaskErrorBody]`
- **Error**: `CancelExportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchExportTaskApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_export_task_api.py` |
| `CancelExportTaskErrorBody` | `amazon_cloudwatch/errors/cancel_export_task_error.py` |

### client.export_task_api.create_export_task

- **Route**: `POST /#CreateExportTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_export_task(x_amz_target: XAmzTargetCreateExportTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateExportTaskErrorBody]`
- **Error**: `CreateExportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateExportTaskOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_create_export_task.py` |
| `CreateExportTaskErrorBody` | `amazon_cloudwatch/errors/create_export_task_error.py` |

### client.export_task_api.describe_export_tasks

- **Route**: `POST /#DescribeExportTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_export_tasks(x_amz_target: XAmzTargetDescribeExportTasksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeExportTasksErrorBody]`
- **Error**: `DescribeExportTasksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeExportTasksOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_export_tasks.py` |
| `DescribeExportTasksErrorBody` | `amazon_cloudwatch/errors/describe_export_tasks_error.py` |

