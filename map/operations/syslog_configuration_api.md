<!-- Generated file — do not edit; regenerated with the SDK. -->

# SyslogConfigurationApi — operations

Accessor: `client.syslog_configuration_api` · Source: `amazon_cloudwatch/apis/syslog_configuration_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.syslog_configuration_api.delete_syslog_configuration

- **Route**: `POST /#DeleteSyslogConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_syslog_configuration(x_amz_target: XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSyslogConfigurationErrorBody]`
- **Error**: `DeleteSyslogConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_syslog_configuration_api.py` |
| `DeleteSyslogConfigurationErrorBody` | `amazon_cloudwatch/errors/delete_syslog_configuration_error.py` |

### client.syslog_configuration_api.list_syslog_configurations

- **Route**: `POST /#ListSyslogConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_syslog_configurations(x_amz_target: XAmzTargetListSyslogConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSyslogConfigurationsErrorBody]`
- **Error**: `ListSyslogConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSyslogConfigurationsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_syslog_configurations.py` |
| `ListSyslogConfigurationsErrorBody` | `amazon_cloudwatch/errors/list_syslog_configurations_error.py` |

### client.syslog_configuration_api.put_syslog_configuration

- **Route**: `POST /#PutSyslogConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_syslog_configuration(x_amz_target: XAmzTargetPutSyslogConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutSyslogConfigurationErrorBody]`
- **Error**: `PutSyslogConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutSyslogConfigurationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_syslog_configuration.py` |
| `PutSyslogConfigurationErrorBody` | `amazon_cloudwatch/errors/put_syslog_configuration_error.py` |

