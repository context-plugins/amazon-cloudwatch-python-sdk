<!-- Generated file — do not edit; regenerated with the SDK. -->

# ImportTask — operations

Accessor: `client.import_task` · Source: `amazon_cloudwatch/apis/import_task.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.import_task.cancel_import_task

- **Route**: `POST /#CancelImportTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_import_task(x_amz_target: XAmzTargetAmazonCloudWatchImportTaskApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelImportTaskErrorBody]`
- **Error**: `CancelImportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchImportTaskApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_import_task_api.py` |
| `CancelImportTaskErrorBody` | `amazon_cloudwatch/errors/cancel_import_task_error.py` |

### client.import_task.create_import_task

- **Route**: `POST /#CreateImportTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_import_task(x_amz_target: XAmzTargetCreateImportTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateImportTaskErrorBody]`
- **Error**: `CreateImportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateImportTaskOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_create_import_task.py` |
| `CreateImportTaskErrorBody` | `amazon_cloudwatch/errors/create_import_task_error.py` |

### client.import_task.describe_import_tasks

- **Route**: `POST /#DescribeImportTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_import_tasks(x_amz_target: XAmzTargetDescribeImportTasksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeImportTasksErrorBody]`
- **Error**: `DescribeImportTasksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeImportTasksOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_import_tasks.py` |
| `DescribeImportTasksErrorBody` | `amazon_cloudwatch/errors/describe_import_tasks_error.py` |

