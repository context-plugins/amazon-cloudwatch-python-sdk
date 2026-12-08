<!-- Generated file — do not edit; regenerated with the SDK. -->

# Component — operations

Accessor: `client.component` · Source: `amazon_cloudwatch/apis/component.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.component.create_component

- **Route**: `POST /#CreateComponent`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def create_component(x_amz_target: XAmzTargetAmazonCloudWatchComponentApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateComponentErrorBody]`
- **Error**: `CreateComponentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchComponentApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_component_api.py` |
| `CreateComponentErrorBody` | `amazon_cloudwatch/errors/create_component_error.py` |

### client.component.delete_component

- **Route**: `POST /#DeleteComponent`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def delete_component(x_amz_target: XAmzTargetDeleteComponentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteComponentErrorBody]`
- **Error**: `DeleteComponentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteComponentOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_component.py` |
| `DeleteComponentErrorBody` | `amazon_cloudwatch/errors/delete_component_error.py` |

### client.component.describe_component

- **Route**: `POST /#DescribeComponent`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def describe_component(x_amz_target: XAmzTargetDescribeComponentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeComponentErrorBody]`
- **Error**: `DescribeComponentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeComponentOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_component.py` |
| `DescribeComponentErrorBody` | `amazon_cloudwatch/errors/describe_component_error.py` |

### client.component.list_components

- **Route**: `POST /#ListComponents`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def list_components(x_amz_target: XAmzTargetListComponentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListComponentsErrorBody]`
- **Error**: `ListComponentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListComponentsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_components.py` |
| `ListComponentsErrorBody` | `amazon_cloudwatch/errors/list_components_error.py` |

### client.component.update_component

- **Route**: `POST /#UpdateComponent`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def update_component(x_amz_target: XAmzTargetUpdateComponentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateComponentErrorBody]`
- **Error**: `UpdateComponentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateComponentOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_component.py` |
| `UpdateComponentErrorBody` | `amazon_cloudwatch/errors/update_component_error.py` |

