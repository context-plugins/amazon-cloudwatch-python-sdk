<!-- Generated file — do not edit; regenerated with the SDK. -->

# OTelEnrichment — operations

Accessor: `client.o_tel_enrichment` · Source: `amazon_cloudwatch/apis/o_tel_enrichment.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.o_tel_enrichment.get_o_tel_enrichment

- **Route**: `POST /#GetOTelEnrichment`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_o_tel_enrichment(x_amz_target: XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_o_tel_enrichment_api.py` |

### client.o_tel_enrichment.start_o_tel_enrichment

- **Route**: `POST /#StartOTelEnrichment`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def start_o_tel_enrichment(x_amz_target: XAmzTargetStartOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartOTelEnrichmentErrorBody]`
- **Error**: `StartOTelEnrichmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartOTelEnrichmentOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_start_o_tel_enrichment.py` |
| `StartOTelEnrichmentErrorBody` | `amazon_cloudwatch/errors/start_o_tel_enrichment_error.py` |

### client.o_tel_enrichment.stop_o_tel_enrichment

- **Route**: `POST /#StopOTelEnrichment`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def stop_o_tel_enrichment(x_amz_target: XAmzTargetStopOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetStopOTelEnrichmentOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_stop_o_tel_enrichment.py` |

### client.o_tel_enrichment.update_o_tel_enrichment

- **Route**: `POST /#UpdateOTelEnrichment`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def update_o_tel_enrichment(x_amz_target: XAmzTargetUpdateOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateOTelEnrichmentErrorBody]`
- **Error**: `UpdateOTelEnrichmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateOTelEnrichmentOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_o_tel_enrichment.py` |
| `UpdateOTelEnrichmentErrorBody` | `amazon_cloudwatch/errors/update_o_tel_enrichment_error.py` |

