<!-- Generated file — do not edit; regenerated with the SDK. -->

# InsightRuleApi — operations

Accessor: `client.insight_rule_api` · Source: `amazon_cloudwatch/apis/insight_rule_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.insight_rule_api.delete_insight_rules

- **Route**: `POST /#DeleteInsightRules`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def delete_insight_rules(x_amz_target: XAmzTargetAmazonCloudWatchInsightRuleApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInsightRulesErrorBody]`
- **Error**: `DeleteInsightRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchInsightRuleApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_insight_rule_api.py` |
| `DeleteInsightRulesErrorBody` | `amazon_cloudwatch/errors/delete_insight_rules_error.py` |

### client.insight_rule_api.describe_insight_rules

- **Route**: `POST /#DescribeInsightRules`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def describe_insight_rules(x_amz_target: XAmzTargetDescribeInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeInsightRulesErrorBody]`
- **Error**: `DescribeInsightRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeInsightRulesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_insight_rules.py` |
| `DescribeInsightRulesErrorBody` | `amazon_cloudwatch/errors/describe_insight_rules_error.py` |

### client.insight_rule_api.disable_insight_rules

- **Route**: `POST /#DisableInsightRules`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def disable_insight_rules(x_amz_target: XAmzTargetDisableInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableInsightRulesErrorBody]`
- **Error**: `DisableInsightRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableInsightRulesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_disable_insight_rules.py` |
| `DisableInsightRulesErrorBody` | `amazon_cloudwatch/errors/disable_insight_rules_error.py` |

### client.insight_rule_api.enable_insight_rules

- **Route**: `POST /#EnableInsightRules`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def enable_insight_rules(x_amz_target: XAmzTargetEnableInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableInsightRulesErrorBody]`
- **Error**: `EnableInsightRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableInsightRulesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_enable_insight_rules.py` |
| `EnableInsightRulesErrorBody` | `amazon_cloudwatch/errors/enable_insight_rules_error.py` |

### client.insight_rule_api.put_insight_rule

- **Route**: `POST /#PutInsightRule`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_insight_rule(x_amz_target: XAmzTargetPutInsightRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutInsightRuleErrorBody]`
- **Error**: `PutInsightRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutInsightRuleOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_insight_rule.py` |
| `PutInsightRuleErrorBody` | `amazon_cloudwatch/errors/put_insight_rule_error.py` |

