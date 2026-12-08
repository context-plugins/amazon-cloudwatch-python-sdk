<!-- Generated file — do not edit; regenerated with the SDK. -->

# AlarmMuteRule — operations

Accessor: `client.alarm_mute_rule` · Source: `amazon_cloudwatch/apis/alarm_mute_rule.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.alarm_mute_rule.delete_alarm_mute_rule

- **Route**: `POST /#DeleteAlarmMuteRule`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def delete_alarm_mute_rule(x_amz_target: XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_alarm_mute_rule_api.py` |

### client.alarm_mute_rule.get_alarm_mute_rule

- **Route**: `POST /#GetAlarmMuteRule`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_alarm_mute_rule(x_amz_target: XAmzTargetGetAlarmMuteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAlarmMuteRuleErrorBody]`
- **Error**: `GetAlarmMuteRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAlarmMuteRuleOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_alarm_mute_rule.py` |
| `GetAlarmMuteRuleErrorBody` | `amazon_cloudwatch/errors/get_alarm_mute_rule_error.py` |

### client.alarm_mute_rule.list_alarm_mute_rules

- **Route**: `POST /#ListAlarmMuteRules`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def list_alarm_mute_rules(x_amz_target: XAmzTargetListAlarmMuteRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAlarmMuteRulesErrorBody]`
- **Error**: `ListAlarmMuteRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAlarmMuteRulesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_alarm_mute_rules.py` |
| `ListAlarmMuteRulesErrorBody` | `amazon_cloudwatch/errors/list_alarm_mute_rules_error.py` |

### client.alarm_mute_rule.put_alarm_mute_rule

- **Route**: `POST /#PutAlarmMuteRule`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_alarm_mute_rule(x_amz_target: XAmzTargetPutAlarmMuteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAlarmMuteRuleErrorBody]`
- **Error**: `PutAlarmMuteRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAlarmMuteRuleOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_alarm_mute_rule.py` |
| `PutAlarmMuteRuleErrorBody` | `amazon_cloudwatch/errors/put_alarm_mute_rule_error.py` |

