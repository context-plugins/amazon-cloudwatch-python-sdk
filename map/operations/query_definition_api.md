<!-- Generated file — do not edit; regenerated with the SDK. -->

# QueryDefinitionApi — operations

Accessor: `client.query_definition_api` · Source: `amazon_cloudwatch/apis/query_definition_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.query_definition_api.delete_query_definition

- **Route**: `POST /#DeleteQueryDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_query_definition(x_amz_target: XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteQueryDefinitionErrorBody]`
- **Error**: `DeleteQueryDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_query_definition_api.py` |
| `DeleteQueryDefinitionErrorBody` | `amazon_cloudwatch/errors/delete_query_definition_error.py` |

### client.query_definition_api.describe_query_definitions

- **Route**: `POST /#DescribeQueryDefinitions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_query_definitions(x_amz_target: XAmzTargetDescribeQueryDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeQueryDefinitionsErrorBody]`
- **Error**: `DescribeQueryDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeQueryDefinitionsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_query_definitions.py` |
| `DescribeQueryDefinitionsErrorBody` | `amazon_cloudwatch/errors/describe_query_definitions_error.py` |

### client.query_definition_api.put_query_definition

- **Route**: `POST /#PutQueryDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_query_definition(x_amz_target: XAmzTargetPutQueryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutQueryDefinitionErrorBody]`
- **Error**: `PutQueryDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutQueryDefinitionOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_query_definition.py` |
| `PutQueryDefinitionErrorBody` | `amazon_cloudwatch/errors/put_query_definition_error.py` |

