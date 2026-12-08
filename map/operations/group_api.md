<!-- Generated file — do not edit; regenerated with the SDK. -->

# GroupApi — operations

Accessor: `client.group_api` · Source: `amazon_cloudwatch/apis/group_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.group_api.create_group

- **Route**: `POST /group`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_group(*, body: GroupRequest | GroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateGroupResponse`
- **Returns (raw)**: `ApiResult[CreateGroupResponse, CreateGroupErrorBody]`
- **Error**: `CreateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsServiceQuotaExceededException` [402] · `ConflictException` [409] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupRequest` | `amazon_cloudwatch/models/group_request.py` |
| `GroupRequestDict` | `amazon_cloudwatch/models/group_request.py` |
| `CreateGroupResponse` | `amazon_cloudwatch/models/create_group_response.py` |
| `CreateGroupErrorBody` | `amazon_cloudwatch/errors/create_group_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsServiceQuotaExceededException` | `amazon_cloudwatch/models/synthetics_service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.group_api.delete_group

- **Route**: `DELETE /group/{GroupIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_group(group_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_identifier`
- **Params**: `group_identifier` — path `GroupIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteGroupErrorBody]`
- **Error**: `DeleteGroupErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsResourceNotFoundException` [404] · `ConflictException` [409] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGroupErrorBody` | `amazon_cloudwatch/errors/delete_group_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.group_api.get_group

- **Route**: `GET /group/{GroupIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_group(group_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_identifier`
- **Params**: `group_identifier` — path `GroupIdentifier`
- **Returns (parsed)**: `GetGroupResponse`
- **Returns (raw)**: `ApiResult[GetGroupResponse, GetGroupErrorBody]`
- **Error**: `GetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsResourceNotFoundException` [404] · `ConflictException` [409] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGroupResponse` | `amazon_cloudwatch/models/get_group_response.py` |
| `GetGroupErrorBody` | `amazon_cloudwatch/errors/get_group_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.group_api.list_associated_groups

- **Route**: `POST /resource/{ResourceArn}/groups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_associated_groups(resource_arn: str, *, body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `ListAssociatedGroupsResponse`
- **Returns (raw)**: `ApiResult[ListAssociatedGroupsResponse, ListAssociatedGroupsErrorBody]`
- **Error**: `ListAssociatedGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsResourceNotFoundException` [404] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceGroupsRequest` | `amazon_cloudwatch/models/resource_groups_request.py` |
| `ResourceGroupsRequestDict` | `amazon_cloudwatch/models/resource_groups_request.py` |
| `ListAssociatedGroupsResponse` | `amazon_cloudwatch/models/list_associated_groups_response.py` |
| `ListAssociatedGroupsErrorBody` | `amazon_cloudwatch/errors/list_associated_groups_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.group_api.list_groups

- **Route**: `POST /groups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_groups(*, body: GroupsRequest | GroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListGroupsResponse`
- **Returns (raw)**: `ApiResult[ListGroupsResponse, ListGroupsErrorBody]`
- **Error**: `ListGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsRequest` | `amazon_cloudwatch/models/groups_request.py` |
| `GroupsRequestDict` | `amazon_cloudwatch/models/groups_request.py` |
| `ListGroupsResponse` | `amazon_cloudwatch/models/list_groups_response.py` |
| `ListGroupsErrorBody` | `amazon_cloudwatch/errors/list_groups_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

