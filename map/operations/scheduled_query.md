<!-- Generated file — do not edit; regenerated with the SDK. -->

# ScheduledQuery — operations

Accessor: `client.scheduled_query` · Source: `amazon_cloudwatch/apis/scheduled_query.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.scheduled_query.create_scheduled_query

- **Route**: `POST /#CreateScheduledQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_scheduled_query(x_amz_target: XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateScheduledQueryErrorBody]`
- **Error**: `CreateScheduledQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_scheduled_query_api.py` |
| `CreateScheduledQueryErrorBody` | `amazon_cloudwatch/errors/create_scheduled_query_error.py` |

### client.scheduled_query.delete_scheduled_query

- **Route**: `POST /#DeleteScheduledQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_scheduled_query(x_amz_target: XAmzTargetDeleteScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteScheduledQueryErrorBody]`
- **Error**: `DeleteScheduledQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteScheduledQueryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_scheduled_query.py` |
| `DeleteScheduledQueryErrorBody` | `amazon_cloudwatch/errors/delete_scheduled_query_error.py` |

### client.scheduled_query.get_scheduled_query

- **Route**: `POST /#GetScheduledQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_scheduled_query(x_amz_target: XAmzTargetGetScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetScheduledQueryErrorBody]`
- **Error**: `GetScheduledQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetScheduledQueryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_scheduled_query.py` |
| `GetScheduledQueryErrorBody` | `amazon_cloudwatch/errors/get_scheduled_query_error.py` |

### client.scheduled_query.list_scheduled_queries

- **Route**: `POST /#ListScheduledQueries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_scheduled_queries(x_amz_target: XAmzTargetListScheduledQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListScheduledQueriesErrorBody]`
- **Error**: `ListScheduledQueriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListScheduledQueriesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_scheduled_queries.py` |
| `ListScheduledQueriesErrorBody` | `amazon_cloudwatch/errors/list_scheduled_queries_error.py` |

### client.scheduled_query.update_scheduled_query

- **Route**: `POST /#UpdateScheduledQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_scheduled_query(x_amz_target: XAmzTargetUpdateScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateScheduledQueryErrorBody]`
- **Error**: `UpdateScheduledQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateScheduledQueryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_scheduled_query.py` |
| `UpdateScheduledQueryErrorBody` | `amazon_cloudwatch/errors/update_scheduled_query_error.py` |

