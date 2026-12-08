<!-- Generated file — do not edit; regenerated with the SDK. -->

# LookupTableApi — operations

Accessor: `client.lookup_table_api` · Source: `amazon_cloudwatch/apis/lookup_table_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lookup_table_api.create_lookup_table

- **Route**: `POST /#CreateLookupTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_lookup_table(x_amz_target: XAmzTargetAmazonCloudWatchLookupTableApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLookupTableErrorBody]`
- **Error**: `CreateLookupTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchLookupTableApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_lookup_table_api.py` |
| `CreateLookupTableErrorBody` | `amazon_cloudwatch/errors/create_lookup_table_error.py` |

### client.lookup_table_api.delete_lookup_table

- **Route**: `POST /#DeleteLookupTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_lookup_table(x_amz_target: XAmzTargetDeleteLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLookupTableErrorBody]`
- **Error**: `DeleteLookupTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLookupTableOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_lookup_table.py` |
| `DeleteLookupTableErrorBody` | `amazon_cloudwatch/errors/delete_lookup_table_error.py` |

### client.lookup_table_api.describe_lookup_tables

- **Route**: `POST /#DescribeLookupTables`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_lookup_tables(x_amz_target: XAmzTargetDescribeLookupTablesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLookupTablesErrorBody]`
- **Error**: `DescribeLookupTablesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLookupTablesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_lookup_tables.py` |
| `DescribeLookupTablesErrorBody` | `amazon_cloudwatch/errors/describe_lookup_tables_error.py` |

### client.lookup_table_api.get_lookup_table

- **Route**: `POST /#GetLookupTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_lookup_table(x_amz_target: XAmzTargetGetLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLookupTableErrorBody]`
- **Error**: `GetLookupTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLookupTableOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_lookup_table.py` |
| `GetLookupTableErrorBody` | `amazon_cloudwatch/errors/get_lookup_table_error.py` |

### client.lookup_table_api.update_lookup_table

- **Route**: `POST /#UpdateLookupTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_lookup_table(x_amz_target: XAmzTargetUpdateLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLookupTableErrorBody]`
- **Error**: `UpdateLookupTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLookupTableOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_lookup_table.py` |
| `UpdateLookupTableErrorBody` | `amazon_cloudwatch/errors/update_lookup_table_error.py` |

