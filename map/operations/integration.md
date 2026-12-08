<!-- Generated file — do not edit; regenerated with the SDK. -->

# Integration — operations

Accessor: `client.integration` · Source: `amazon_cloudwatch/apis/integration.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.integration.delete_integration

- **Route**: `POST /#DeleteIntegration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_integration(x_amz_target: XAmzTargetAmazonCloudWatchIntegrationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIntegrationErrorBody]`
- **Error**: `DeleteIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchIntegrationApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_integration_api.py` |
| `DeleteIntegrationErrorBody` | `amazon_cloudwatch/errors/delete_integration_error.py` |

### client.integration.get_integration

- **Route**: `POST /#GetIntegration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_integration(x_amz_target: XAmzTargetGetIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetIntegrationErrorBody]`
- **Error**: `GetIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetIntegrationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_integration.py` |
| `GetIntegrationErrorBody` | `amazon_cloudwatch/errors/get_integration_error.py` |

### client.integration.list_integrations

- **Route**: `POST /#ListIntegrations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_integrations(x_amz_target: XAmzTargetListIntegrationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListIntegrationsErrorBody]`
- **Error**: `ListIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListIntegrationsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_integrations.py` |
| `ListIntegrationsErrorBody` | `amazon_cloudwatch/errors/list_integrations_error.py` |

### client.integration.put_integration

- **Route**: `POST /#PutIntegration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_integration(x_amz_target: XAmzTargetPutIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutIntegrationErrorBody]`
- **Error**: `PutIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutIntegrationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_integration.py` |
| `PutIntegrationErrorBody` | `amazon_cloudwatch/errors/put_integration_error.py` |

