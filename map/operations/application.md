<!-- Generated file — do not edit; regenerated with the SDK. -->

# Application — operations

Accessor: `client.application` · Source: `amazon_cloudwatch/apis/application.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.application.create_application

- **Route**: `POST /#CreateApplication`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def create_application(x_amz_target: XAmzTargetAmazonCloudWatchApplicationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateApplicationErrorBody]`
- **Error**: `CreateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchApplicationApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_application_api.py` |
| `CreateApplicationErrorBody` | `amazon_cloudwatch/errors/create_application_error.py` |

### client.application.delete_application

- **Route**: `POST /#DeleteApplication`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def delete_application(x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApplicationErrorBody]`
- **Error**: `DeleteApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteApplicationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_application.py` |
| `DeleteApplicationErrorBody` | `amazon_cloudwatch/errors/delete_application_error.py` |

### client.application.describe_application

- **Route**: `POST /#DescribeApplication`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def describe_application(x_amz_target: XAmzTargetDescribeApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeApplicationErrorBody]`
- **Error**: `DescribeApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeApplicationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_application.py` |
| `DescribeApplicationErrorBody` | `amazon_cloudwatch/errors/describe_application_error.py` |

### client.application.list_applications

- **Route**: `POST /#ListApplications`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def list_applications(x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationsErrorBody]`
- **Error**: `ListApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_applications.py` |
| `ListApplicationsErrorBody` | `amazon_cloudwatch/errors/list_applications_error.py` |

### client.application.update_application

- **Route**: `POST /#UpdateApplication`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def update_application(x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateApplicationErrorBody]`
- **Error**: `UpdateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateApplicationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_application.py` |
| `UpdateApplicationErrorBody` | `amazon_cloudwatch/errors/update_application_error.py` |

