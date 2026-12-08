<!-- Generated file — do not edit; regenerated with the SDK. -->

# LogGroupApi — operations

Accessor: `client.log_group_api` · Source: `amazon_cloudwatch/apis/log_group_api.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.log_group_api.create_log_group

- **Route**: `POST /#CreateLogGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_log_group(x_amz_target: XAmzTargetAmazonCloudWatchLogGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLogGroupErrorBody]`
- **Error**: `CreateLogGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchLogGroupApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_log_group_api.py` |
| `CreateLogGroupErrorBody` | `amazon_cloudwatch/errors/create_log_group_error.py` |

### client.log_group_api.delete_log_group

- **Route**: `POST /#DeleteLogGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_log_group(x_amz_target: XAmzTargetDeleteLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLogGroupErrorBody]`
- **Error**: `DeleteLogGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLogGroupOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_log_group.py` |
| `DeleteLogGroupErrorBody` | `amazon_cloudwatch/errors/delete_log_group_error.py` |

### client.log_group_api.describe_log_groups

- **Route**: `POST /#DescribeLogGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_log_groups(x_amz_target: XAmzTargetDescribeLogGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLogGroupsErrorBody]`
- **Error**: `DescribeLogGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLogGroupsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_log_groups.py` |
| `DescribeLogGroupsErrorBody` | `amazon_cloudwatch/errors/describe_log_groups_error.py` |

### client.log_group_api.list_log_groups

- **Route**: `POST /#ListLogGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_log_groups(x_amz_target: XAmzTargetListLogGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLogGroupsErrorBody]`
- **Error**: `ListLogGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLogGroupsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_log_groups.py` |
| `ListLogGroupsErrorBody` | `amazon_cloudwatch/errors/list_log_groups_error.py` |

### client.log_group_api.list_log_groups_for_query

- **Route**: `POST /#ListLogGroupsForQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_log_groups_for_query(x_amz_target: XAmzTargetListLogGroupsForQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLogGroupsForQueryErrorBody]`
- **Error**: `ListLogGroupsForQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLogGroupsForQueryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_log_groups_for_query.py` |
| `ListLogGroupsForQueryErrorBody` | `amazon_cloudwatch/errors/list_log_groups_for_query_error.py` |

### client.log_group_api.tag_log_group

- **Route**: `POST /#TagLogGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_log_group(x_amz_target: XAmzTargetTagLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagLogGroupErrorBody]`
- **Error**: `TagLogGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagLogGroupOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_tag_log_group.py` |
| `TagLogGroupErrorBody` | `amazon_cloudwatch/errors/tag_log_group_error.py` |

### client.log_group_api.untag_log_group

- **Route**: `POST /#UntagLogGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_log_group(x_amz_target: XAmzTargetUntagLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagLogGroupErrorBody]`
- **Error**: `UntagLogGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagLogGroupOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_untag_log_group.py` |
| `UntagLogGroupErrorBody` | `amazon_cloudwatch/errors/untag_log_group_error.py` |

