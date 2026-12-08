<!-- Generated file — do not edit; regenerated with the SDK. -->

# Transformer — operations

Accessor: `client.transformer` · Source: `amazon_cloudwatch/apis/transformer.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transformer.delete_transformer

- **Route**: `POST /#DeleteTransformer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transformer(x_amz_target: XAmzTargetAmazonCloudWatchTransformerApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTransformerErrorBody]`
- **Error**: `DeleteTransformerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchTransformerApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_transformer_api.py` |
| `DeleteTransformerErrorBody` | `amazon_cloudwatch/errors/delete_transformer_error.py` |

### client.transformer.get_transformer

- **Route**: `POST /#GetTransformer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_transformer(x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTransformerErrorBody]`
- **Error**: `GetTransformerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTransformerOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_transformer.py` |
| `GetTransformerErrorBody` | `amazon_cloudwatch/errors/get_transformer_error.py` |

### client.transformer.put_transformer

- **Route**: `POST /#PutTransformer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_transformer(x_amz_target: XAmzTargetPutTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutTransformerErrorBody]`
- **Error**: `PutTransformerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutTransformerOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_transformer.py` |
| `PutTransformerErrorBody` | `amazon_cloudwatch/errors/put_transformer_error.py` |

### client.transformer.test_transformer

- **Route**: `POST /#TestTransformer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def test_transformer(x_amz_target: XAmzTargetTestTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestTransformerErrorBody]`
- **Error**: `TestTransformerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTestTransformerOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_test_transformer.py` |
| `TestTransformerErrorBody` | `amazon_cloudwatch/errors/test_transformer_error.py` |

