<!-- Generated file — do not edit; regenerated with the SDK. -->

# SourceApi — operations

Accessor: `client.source_api` · Source: `amazon_cloudwatch/apis/source_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.source_api.associate_source_to_s3_table_integration

- **Route**: `POST /#AssociateSourceToS3TableIntegration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_source_to_s3_table_integration(x_amz_target: XAmzTargetAmazonCloudWatchSourceApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateSourceToS3TableIntegrationErrorBody]`
- **Error**: `AssociateSourceToS3TableIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchSourceApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_source_api.py` |
| `AssociateSourceToS3TableIntegrationErrorBody` | `amazon_cloudwatch/errors/associate_source_to_s3_table_integration_error.py` |

### client.source_api.disassociate_source_from_s3_table_integration

- **Route**: `POST /#DisassociateSourceFromS3TableIntegration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_source_from_s3_table_integration(x_amz_target: XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateSourceFromS3TableIntegrationErrorBody]`
- **Error**: `DisassociateSourceFromS3TableIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_disassociate_source_from_s3_table_integration.py` |
| `DisassociateSourceFromS3TableIntegrationErrorBody` | `amazon_cloudwatch/errors/disassociate_source_from_s3_table_integration_error.py` |

### client.source_api.list_sources_for_s3_table_integration

- **Route**: `POST /#ListSourcesForS3TableIntegration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_sources_for_s3_table_integration(x_amz_target: XAmzTargetListSourcesForS3TableIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSourcesForS3TableIntegrationErrorBody]`
- **Error**: `ListSourcesForS3TableIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSourcesForS3TableIntegrationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_sources_for_s3_table_integration.py` |
| `ListSourcesForS3TableIntegrationErrorBody` | `amazon_cloudwatch/errors/list_sources_for_s3_table_integration_error.py` |

