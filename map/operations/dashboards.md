<!-- Generated file — do not edit; regenerated with the SDK. -->

# Dashboards — operations

Accessor: `client.dashboards` · Source: `amazon_cloudwatch/apis/dashboards.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.dashboards.delete_dashboards

- **Route**: `POST /#DeleteDashboards`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def delete_dashboards(x_amz_target: XAmzTargetAmazonCloudWatchDashboardsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDashboardsErrorBody]`
- **Error**: `DeleteDashboardsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchDashboardsApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_dashboards_api.py` |
| `DeleteDashboardsErrorBody` | `amazon_cloudwatch/errors/delete_dashboards_error.py` |

### client.dashboards.get_dashboard

- **Route**: `POST /#GetDashboard`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_dashboard(x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDashboardErrorBody]`
- **Error**: `GetDashboardErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDashboardOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_dashboard.py` |
| `GetDashboardErrorBody` | `amazon_cloudwatch/errors/get_dashboard_error.py` |

### client.dashboards.list_dashboards

- **Route**: `POST /#ListDashboards`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def list_dashboards(x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDashboardsErrorBody]`
- **Error**: `ListDashboardsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDashboardsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_dashboards.py` |
| `ListDashboardsErrorBody` | `amazon_cloudwatch/errors/list_dashboards_error.py` |

### client.dashboards.put_dashboard

- **Route**: `POST /#PutDashboard`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_dashboard(x_amz_target: XAmzTargetPutDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutDashboardErrorBody]`
- **Error**: `PutDashboardErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutDashboardOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_dashboard.py` |
| `PutDashboardErrorBody` | `amazon_cloudwatch/errors/put_dashboard_error.py` |

