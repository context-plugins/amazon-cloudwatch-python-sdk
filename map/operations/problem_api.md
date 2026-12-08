<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProblemApi — operations

Accessor: `client.problem_api` · Source: `amazon_cloudwatch/apis/problem_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.problem_api.describe_problem

- **Route**: `POST /#DescribeProblem`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def describe_problem(x_amz_target: XAmzTargetAmazonCloudWatchProblemApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeProblemErrorBody]`
- **Error**: `DescribeProblemErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchProblemApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_problem_api.py` |
| `DescribeProblemErrorBody` | `amazon_cloudwatch/errors/describe_problem_error.py` |

### client.problem_api.list_problems

- **Route**: `POST /#ListProblems`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def list_problems(x_amz_target: XAmzTargetListProblemsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListProblemsErrorBody]`
- **Error**: `ListProblemsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListProblemsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_problems.py` |
| `ListProblemsErrorBody` | `amazon_cloudwatch/errors/list_problems_error.py` |

### client.problem_api.update_problem

- **Route**: `POST /#UpdateProblem`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def update_problem(x_amz_target: XAmzTargetUpdateProblemOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProblemErrorBody]`
- **Error**: `UpdateProblemErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProblemOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_problem.py` |
| `UpdateProblemErrorBody` | `amazon_cloudwatch/errors/update_problem_error.py` |

