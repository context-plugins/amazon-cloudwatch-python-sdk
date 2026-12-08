<!-- Generated file — do not edit; regenerated with the SDK. -->

# ResourceMetricsConfigurationApi — operations

Accessor: `client.resource_metrics_configuration_api` · Source: `amazon_cloudwatch/apis/resource_metrics_configuration_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resource_metrics_configuration_api.create_resource_metrics_configuration

- **Route**: `POST /#CreateResourceMetricsConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def create_resource_metrics_configuration(x_amz_target: XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateResourceMetricsConfigurationErrorBody]`
- **Error**: `CreateResourceMetricsConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_resource_metrics_configuration_api.py` |
| `CreateResourceMetricsConfigurationErrorBody` | `amazon_cloudwatch/errors/create_resource_metrics_configuration_error.py` |

### client.resource_metrics_configuration_api.delete_resource_metrics_configuration

- **Route**: `POST /#DeleteResourceMetricsConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def delete_resource_metrics_configuration(x_amz_target: XAmzTargetDeleteResourceMetricsConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteResourceMetricsConfigurationErrorBody]`
- **Error**: `DeleteResourceMetricsConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteResourceMetricsConfigurationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_resource_metrics_configuration.py` |
| `DeleteResourceMetricsConfigurationErrorBody` | `amazon_cloudwatch/errors/delete_resource_metrics_configuration_error.py` |

### client.resource_metrics_configuration_api.get_resource_metrics_configuration

- **Route**: `POST /#GetResourceMetricsConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_resource_metrics_configuration(x_amz_target: XAmzTargetGetResourceMetricsConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetResourceMetricsConfigurationErrorBody]`
- **Error**: `GetResourceMetricsConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetResourceMetricsConfigurationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_resource_metrics_configuration.py` |
| `GetResourceMetricsConfigurationErrorBody` | `amazon_cloudwatch/errors/get_resource_metrics_configuration_error.py` |

### client.resource_metrics_configuration_api.update_resource_metrics_configuration

- **Route**: `POST /#UpdateResourceMetricsConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def update_resource_metrics_configuration(x_amz_target: XAmzTargetUpdateResourceMetricsConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateResourceMetricsConfigurationErrorBody]`
- **Error**: `UpdateResourceMetricsConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateResourceMetricsConfigurationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_resource_metrics_configuration.py` |
| `UpdateResourceMetricsConfigurationErrorBody` | `amazon_cloudwatch/errors/update_resource_metrics_configuration_error.py` |

