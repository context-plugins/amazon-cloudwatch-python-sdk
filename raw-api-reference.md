# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCloudwatchClient](amazon_cloudwatch/client.py)

## AccountPolicyApi

> Source: [AccountPolicyApi](amazon_cloudwatch/apis/account_policy_api.py)

<details>
<summary><code>def delete_account_policy(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccountPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a CloudWatch Logs account policy. This stops the account-wide policy from applying to log groups or data sources in the account. If you delete a data protection policy or subscription filter policy, any log-group level policies of those types remain in effect. If you delete a retention policy, the log groups that it applied to use their own retention setting, unless another retention policy applies to them. Deleting a retention policy does not restore log events that CloudWatch Logs has already deleted. This operation supports deletion of data source-based field index policies, including facet configurations, in addition to log group-based policies. To use this operation, you must be signed on with the correct permissions depending on the type of policy that you are deleting. To delete a data protection policy, you must have the logs:DeleteDataProtectionPolicy and logs:DeleteAccountPolicy permissions. To delete a subscription filter policy, you must have the logs:DeleteSubscriptionFilter and logs:DeleteAccountPolicy permissions. To delete a transformer policy, you must have the logs:DeleteTransformer and logs:DeleteAccountPolicy permissions. To delete a field index policy,

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_policy_api.with_raw_response.delete_account_policy(
    XAmzTarget.LOGS_20140328_DELETE_ACCOUNT_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountPolicyErrorBody
```

**Async**

```python
result = await async_client.account_policy_api.with_raw_response.delete_account_policy(
    XAmzTarget.LOGS_20140328_DELETE_ACCOUNT_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_cloudwatch/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteAccountPolicyErrorBody](amazon_cloudwatch/errors/delete_account_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccountPolicyErrorBody](amazon_cloudwatch/errors/delete_account_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_account_policies(x_amz_target: XAmzTargetDescribeAccountPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAccountPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all CloudWatch Logs account policies in the account. To use this operation, you must be signed on with the correct permissions depending on the type of policy that you are retrieving information for. To see data protection policies, you must have the logs:GetDataProtectionPolicy and logs:DescribeAccountPolicies permissions. To see subscription filter policies, you must have the logs:DescribeSubscriptionFilters and logs:DescribeAccountPolicies permissions. To see transformer policies, you must have the logs:GetTransformer and logs:DescribeAccountPolicies permissions. To see field index policies, you must have the logs:DescribeIndexPolicies and logs:DescribeAccountPolicies permissions. To see retention policies, you must have the logs:DescribeAccountPolicies permission.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_policy_api.with_raw_response.describe_account_policies(
    XAmzTargetDescribeAccountPolicies.LOGS_20140328_DESCRIBE_ACCOUNT_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccountPoliciesErrorBody
```

**Async**

```python
result = await async_client.account_policy_api.with_raw_response.describe_account_policies(
    XAmzTargetDescribeAccountPolicies.LOGS_20140328_DESCRIBE_ACCOUNT_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccountPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAccountPoliciesOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_account_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeAccountPoliciesErrorBody](amazon_cloudwatch/errors/describe_account_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAccountPoliciesErrorBody](amazon_cloudwatch/errors/describe_account_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_account_policy(x_amz_target: XAmzTargetPutAccountPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAccountPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an account-level data protection policy, subscription filter policy, field index policy, transformer policy, metric extraction policy, or retention policy that applies to all log groups, a subset of log groups, or a data source name and type combination in the account. Account-level policies are Region-specific: a policy applies only to log groups in the Region where you create it. To apply a policy across multiple Regions, create the policy separately in each Region. PutAccountPolicy is an account-wide administrative operation intended for CloudWatch Logs administrators. Because it affects all log groups (or a broad subset) in the account, you should grant logs:PutAccountPolicy permissions only to administrators who manage logging configuration across the account, not to application teams or individual log group owners. Conflict resolution between account-level and log-group-level policies When both an account-level policy and a log-group-level policy of the same type apply to a log group, the resolution depends on the policy type: Data protection — The two policies are cumulative. Any sensitive term specified in either the account-level or the log-group-level policy is ma

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_policy_api.with_raw_response.put_account_policy(
    XAmzTargetPutAccountPolicy.LOGS_20140328_PUT_ACCOUNT_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountPolicyErrorBody
```

**Async**

```python
result = await async_client.account_policy_api.with_raw_response.put_account_policy(
    XAmzTargetPutAccountPolicy.LOGS_20140328_PUT_ACCOUNT_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAccountPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_account_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutAccountPolicyErrorBody](amazon_cloudwatch/errors/put_account_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAccountPolicyErrorBody](amazon_cloudwatch/errors/put_account_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AlarmMuteRule

> Source: [AlarmMuteRule](amazon_cloudwatch/apis/alarm_mute_rule.py)

<details>
<summary><code>def delete_alarm_mute_rule(x_amz_target: XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific alarm mute rule. When you delete a mute rule, any alarms that are currently being muted by that rule are immediately unmuted. If those alarms are in an ALARM state, their configured actions will trigger. This operation is idempotent. If you delete a mute rule that does not exist, the operation succeeds without returning an error. Permissions To delete a mute rule, you need the cloudwatch:DeleteAlarmMuteRule permission on the alarm mute rule resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarm_mute_rule.with_raw_response.delete_alarm_mute_rule(
    XAmzTargetAmazonCloudWatchAlarmMuteRuleApi.GRANITE_SERVICE_VERSION20100801_DELETE_ALARM_MUTE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.alarm_mute_rule.with_raw_response.delete_alarm_mute_rule(
    XAmzTargetAmazonCloudWatchAlarmMuteRuleApi.GRANITE_SERVICE_VERSION20100801_DELETE_ALARM_MUTE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_alarm_mute_rule_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [RawError](amazon_cloudwatch/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudwatch/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_alarm_mute_rule(x_amz_target: XAmzTargetGetAlarmMuteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAlarmMuteRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details for a specific alarm mute rule. This operation returns complete information about the mute rule, including its configuration, status, targeted alarms, and metadata. The returned status indicates the current state of the mute rule: SCHEDULED: The mute rule is configured and will become active in the future ACTIVE: The mute rule is currently muting alarm actions EXPIRED: The mute rule has passed its expiration date and will no longer become active Permissions To retrieve details for a mute rule, you need the cloudwatch:GetAlarmMuteRule permission on the alarm mute rule resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarm_mute_rule.with_raw_response.get_alarm_mute_rule(
    XAmzTargetGetAlarmMuteRule.GRANITE_SERVICE_VERSION20100801_GET_ALARM_MUTE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAlarmMuteRuleErrorBody
```

**Async**

```python
result = await async_client.alarm_mute_rule.with_raw_response.get_alarm_mute_rule(
    XAmzTargetGetAlarmMuteRule.GRANITE_SERVICE_VERSION20100801_GET_ALARM_MUTE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAlarmMuteRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAlarmMuteRuleOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_alarm_mute_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetAlarmMuteRuleErrorBody](amazon_cloudwatch/errors/get_alarm_mute_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAlarmMuteRuleErrorBody](amazon_cloudwatch/errors/get_alarm_mute_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_alarm_mute_rules(x_amz_target: XAmzTargetListAlarmMuteRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAlarmMuteRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists alarm mute rules in your Amazon Web Services account and region. You can filter the results by alarm name to find all mute rules targeting a specific alarm, or by status to find rules that are scheduled, active, or expired. This operation supports pagination for accounts with many mute rules. Use the MaxRecords and NextToken parameters to retrieve results in multiple calls. Permissions To list mute rules, you need the cloudwatch:ListAlarmMuteRules permission.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarm_mute_rule.with_raw_response.list_alarm_mute_rules(
    XAmzTargetListAlarmMuteRules.GRANITE_SERVICE_VERSION20100801_LIST_ALARM_MUTE_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAlarmMuteRulesErrorBody
```

**Async**

```python
result = await async_client.alarm_mute_rule.with_raw_response.list_alarm_mute_rules(
    XAmzTargetListAlarmMuteRules.GRANITE_SERVICE_VERSION20100801_LIST_ALARM_MUTE_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAlarmMuteRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAlarmMuteRulesOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_alarm_mute_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListAlarmMuteRulesErrorBody](amazon_cloudwatch/errors/list_alarm_mute_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAlarmMuteRulesErrorBody](amazon_cloudwatch/errors/list_alarm_mute_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_alarm_mute_rule(x_amz_target: XAmzTargetPutAlarmMuteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAlarmMuteRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an alarm mute rule. Alarm mute rules automatically mute alarm actions during predefined time windows. When a mute rule is active, targeted alarms continue to evaluate metrics and transition between states, but their configured actions (such as Amazon SNS notifications or Auto Scaling actions) are muted. You can create mute rules with recurring schedules using cron expressions or one-time mute windows using at expressions. Each mute rule can target up to 100 specific alarms by name. If you specify a rule name that already exists, this operation updates the existing rule with the new configuration. Permissions To create or update a mute rule, you must have the cloudwatch:PutAlarmMuteRule permission on two types of resources: the alarm mute rule resource itself, and each alarm that the rule targets. For example, If you want to allow a user to create mute rules that target only specific alarms named "WebServerCPUAlarm" and "DatabaseConnectionAlarm", you would create an IAM policy with one statement granting cloudwatch:PutAlarmMuteRule on the alarm mute rule resource (arn:aws:cloudwatch:[REGION]:123456789012:alarm-mute-rule:*), and another statement granting cloudwatc

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarm_mute_rule.with_raw_response.put_alarm_mute_rule(
    XAmzTargetPutAlarmMuteRule.GRANITE_SERVICE_VERSION20100801_PUT_ALARM_MUTE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAlarmMuteRuleErrorBody
```

**Async**

```python
result = await async_client.alarm_mute_rule.with_raw_response.put_alarm_mute_rule(
    XAmzTargetPutAlarmMuteRule.GRANITE_SERVICE_VERSION20100801_PUT_ALARM_MUTE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAlarmMuteRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAlarmMuteRuleOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_alarm_mute_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutAlarmMuteRuleErrorBody](amazon_cloudwatch/errors/put_alarm_mute_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAlarmMuteRuleErrorBody](amazon_cloudwatch/errors/put_alarm_mute_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Alarms

> Source: [Alarms](amazon_cloudwatch/apis/alarms.py)

<details>
<summary><code>def delete_alarms(x_amz_target: XAmzTargetAmazonCloudWatchAlarmsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAlarmsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified alarms. You can delete up to 100 alarms in one operation. However, this total can include no more than one composite alarm. For example, you could delete 99 metric alarms and one composite alarms with one operation, but you can't delete two composite alarms with one operation. Log alarms cannot be batch deleted. If you specify any incorrect alarm names, the alarms you specify with correct names are still deleted. Other syntax errors might result in no alarms being deleted. To confirm that alarms were deleted successfully, you can use the DescribeAlarms operation after using DeleteAlarms. It is possible to create a loop or cycle of composite alarms, where composite alarm A depends on composite alarm B, and composite alarm B also depends on composite alarm A. In this scenario, you can't delete any composite alarm that is part of the cycle because there is always still a composite alarm that depends on that alarm that you want to delete. To get out of such a situation, you must break the cycle by changing the rule of one of the composite alarms in the cycle to remove a dependency that creates the cycle. The simplest change to make to break a cycle is to change th

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarms.with_raw_response.delete_alarms(
    XAmzTargetAmazonCloudWatchAlarmsApi.GRANITE_SERVICE_VERSION20100801_DELETE_ALARMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAlarmsErrorBody
```

**Async**

```python
result = await async_client.alarms.with_raw_response.delete_alarms(
    XAmzTargetAmazonCloudWatchAlarmsApi.GRANITE_SERVICE_VERSION20100801_DELETE_ALARMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAlarmsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchAlarmsApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_alarms_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteAlarmsErrorBody](amazon_cloudwatch/errors/delete_alarms_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAlarmsErrorBody](amazon_cloudwatch/errors/delete_alarms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_alarms(x_amz_target: XAmzTargetDescribeAlarmsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAlarmsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the specified alarms. You can filter the results by specifying a prefix for the alarm name, the alarm state, or a prefix for any action. To use this operation and return information about composite alarms, you must be signed on with the cloudwatch:DescribeAlarms permission that is scoped to *. You can't return information about composite alarms if your cloudwatch:DescribeAlarms permission has a narrower scope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarms.with_raw_response.describe_alarms(
    XAmzTargetDescribeAlarms.GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAlarmsErrorBody
```

**Async**

```python
result = await async_client.alarms.with_raw_response.describe_alarms(
    XAmzTargetDescribeAlarms.GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAlarmsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAlarmsOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_alarms.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeAlarmsErrorBody](amazon_cloudwatch/errors/describe_alarms_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAlarmsErrorBody](amazon_cloudwatch/errors/describe_alarms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_alarms_for_metric(x_amz_target: XAmzTargetDescribeAlarmsForMetricOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the alarms for the specified metric. To filter the results, specify a statistic, period, or unit. This operation retrieves only standard alarms that are based on the specified metric. It does not return alarms based on math expressions that use the specified metric, or composite alarms that use the specified metric.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarms.with_raw_response.describe_alarms_for_metric(
    XAmzTargetDescribeAlarmsForMetric.GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARMS_FOR_METRIC
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.alarms.with_raw_response.describe_alarms_for_metric(
    XAmzTargetDescribeAlarmsForMetric.GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARMS_FOR_METRIC
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAlarmsForMetricOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_alarms_for_metric.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [RawError](amazon_cloudwatch/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudwatch/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_metric_alarm(x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutMetricAlarmErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights query for an alarm, see Create alarms on Metrics Insights queries. Alarms based on anomaly detection models cannot have Auto Scaling actions. When this operation creates an alarm, the alarm state is immediately set to INSUFFICIENT_DATA. For PromQL alarms, the alarm state is instead immediately set to OK. The alarm is then evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous configuration of the alarm. If you are an IAM user, you must have Amazon EC2 permissions for some alarm operations: The iam:CreateServiceLinkedRole permission for all alarms with EC2 actions The iam:CreateServiceLinkedRole permissions to create an alarm with Systems Manager OpsItem or response plan actions. The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using the PutMetricAlarm API, Clou

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alarms.with_raw_response.put_metric_alarm(
    XAmzTargetPutMetricAlarm.GRANITE_SERVICE_VERSION20100801_PUT_METRIC_ALARM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricAlarmErrorBody
```

**Async**

```python
result = await async_client.alarms.with_raw_response.put_metric_alarm(
    XAmzTargetPutMetricAlarm.GRANITE_SERVICE_VERSION20100801_PUT_METRIC_ALARM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricAlarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutMetricAlarmOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_metric_alarm.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutMetricAlarmErrorBody](amazon_cloudwatch/errors/put_metric_alarm_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutMetricAlarmErrorBody](amazon_cloudwatch/errors/put_metric_alarm_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AmazonCloudwatchApi

> Source: [AmazonCloudwatchApi](amazon_cloudwatch/apis/amazon_cloudwatch_api.py)

<details>
<summary><code>def associate_dataset_kms_key(x_amz_target: XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateDatasetKmsKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates an Amazon Web Services Key Management Service (Amazon Web Services KMS) customer managed key with the specified dataset. After this operation completes, all data published to the dataset is encrypted at rest using the specified KMS key. Callers must have kms:Decrypt permission on the key to read the encrypted data. Only the default dataset is supported. The default dataset is implicit for every account in every Region — you do not need to create it before calling this operation. You can call AssociateDatasetKmsKey on a dataset that is already associated with a KMS key to replace the existing key with a different one. The caller must have kms:Decrypt permission on both the current key and the new key. If the currently associated key has been deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon CloudWatch does not require kms:Decrypt permission on the current key and the rotation proceeds. If the key was only disabled, consider re-enabling it instead of rotating, because re-enabling allows Amazon CloudWatch to resume decrypting your existing metric data encrypted with that key. The KMS key that you specify must meet all of the

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.associate_dataset_kms_key(
    XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApi.GRANITE_SERVICE_VERSION20100801_ASSOCIATE_DATASET_KMS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateDatasetKmsKeyErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.associate_dataset_kms_key(
    XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApi.GRANITE_SERVICE_VERSION20100801_ASSOCIATE_DATASET_KMS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateDatasetKmsKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_amazon_cloudwatch_api_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [AssociateDatasetKmsKeyErrorBody](amazon_cloudwatch/errors/associate_dataset_kms_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateDatasetKmsKeyErrorBody](amazon_cloudwatch/errors/associate_dataset_kms_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_alarm_contributors(x_amz_target: XAmzTargetDescribeAlarmContributorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAlarmContributorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the information of the current alarm contributors that are in ALARM state. This operation returns details about the individual time series that contribute to the alarm's state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.describe_alarm_contributors(
    XAmzTargetDescribeAlarmContributors.GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARM_CONTRIBUTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAlarmContributorsErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.describe_alarm_contributors(
    XAmzTargetDescribeAlarmContributors.GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARM_CONTRIBUTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAlarmContributorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAlarmContributorsOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_alarm_contributors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeAlarmContributorsErrorBody](amazon_cloudwatch/errors/describe_alarm_contributors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAlarmContributorsErrorBody](amazon_cloudwatch/errors/describe_alarm_contributors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_alarm_history(x_amz_target: XAmzTargetDescribeAlarmHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAlarmHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the history for the specified alarm. You can filter the results by date range or item type. If an alarm name is not specified, the histories for either all metric alarms or all composite alarms are returned. CloudWatch retains the history of an alarm even if you delete the alarm. To use this operation and return information about a composite alarm, you must be signed on with the cloudwatch:DescribeAlarmHistory permission that is scoped to *. You can't return information about composite alarms if your cloudwatch:DescribeAlarmHistory permission has a narrower scope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.describe_alarm_history(
    XAmzTargetDescribeAlarmHistory.GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARM_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAlarmHistoryErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.describe_alarm_history(
    XAmzTargetDescribeAlarmHistory.GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARM_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAlarmHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAlarmHistoryOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_alarm_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeAlarmHistoryErrorBody](amazon_cloudwatch/errors/describe_alarm_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAlarmHistoryErrorBody](amazon_cloudwatch/errors/describe_alarm_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_alarm_actions(x_amz_target: XAmzTargetDisableAlarmActionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the actions for the specified alarms. When an alarm's actions are disabled, the alarm actions do not execute when the alarm state changes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.disable_alarm_actions(
    XAmzTargetDisableAlarmActions.GRANITE_SERVICE_VERSION20100801_DISABLE_ALARM_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.disable_alarm_actions(
    XAmzTargetDisableAlarmActions.GRANITE_SERVICE_VERSION20100801_DISABLE_ALARM_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableAlarmActionsOrStr](amazon_cloudwatch/models/enums/x_amz_target_disable_alarm_actions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [RawError](amazon_cloudwatch/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudwatch/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_dataset_kms_key(x_amz_target: XAmzTargetDisassociateDatasetKmsKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateDatasetKmsKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key association from the specified dataset. After this operation completes, data that you publish to the dataset is encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch. Only the default dataset is supported. To call this operation, the dataset must currently have a customer managed KMS key associated with it. If the dataset has no associated KMS key, the operation fails with ResourceNotFoundException. Amazon CloudWatch performs a dry-run kms:Decrypt call on the currently associated key as part of this operation. The caller must have kms:Decrypt permission on the currently associated key. If the key is accessible but the caller lacks kms:Decrypt permission, the operation fails with AccessDeniedException. If the currently associated key has been deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon CloudWatch does not require kms:Decrypt permission on that key and the disassociation proceeds. If the key was only disabled, consider re-enabling it instead of disassociating, because re-enabling allows Amazon Clo

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.disassociate_dataset_kms_key(
    XAmzTargetDisassociateDatasetKmsKey.GRANITE_SERVICE_VERSION20100801_DISASSOCIATE_DATASET_KMS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateDatasetKmsKeyErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.disassociate_dataset_kms_key(
    XAmzTargetDisassociateDatasetKmsKey.GRANITE_SERVICE_VERSION20100801_DISASSOCIATE_DATASET_KMS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateDatasetKmsKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateDatasetKmsKeyOrStr](amazon_cloudwatch/models/enums/x_amz_target_disassociate_dataset_kms_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DisassociateDatasetKmsKeyErrorBody](amazon_cloudwatch/errors/disassociate_dataset_kms_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateDatasetKmsKeyErrorBody](amazon_cloudwatch/errors/disassociate_dataset_kms_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_alarm_actions(x_amz_target: XAmzTargetEnableAlarmActionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the actions for the specified alarms.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.enable_alarm_actions(
    XAmzTargetEnableAlarmActions.GRANITE_SERVICE_VERSION20100801_ENABLE_ALARM_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.enable_alarm_actions(
    XAmzTargetEnableAlarmActions.GRANITE_SERVICE_VERSION20100801_ENABLE_ALARM_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableAlarmActionsOrStr](amazon_cloudwatch/models/enums/x_amz_target_enable_alarm_actions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [RawError](amazon_cloudwatch/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudwatch/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_dataset(x_amz_target: XAmzTargetGetDatasetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the specified dataset. This includes its identifier, Amazon Resource Name (ARN), and any customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that is currently associated with it. Only the default dataset is supported. The default dataset is implicit for every account in every Region — you can call GetDataset for it without first creating it. If no customer managed KMS key has been associated with the dataset, the response omits the KmsKeyArn field, indicating that data is encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch. To associate a customer managed KMS key with a dataset, use AssociateDatasetKmsKey. To remove the association, use DisassociateDatasetKmsKey.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.get_dataset(
    XAmzTargetGetDataset.GRANITE_SERVICE_VERSION20100801_GET_DATASET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDatasetErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.get_dataset(
    XAmzTargetGetDataset.GRANITE_SERVICE_VERSION20100801_GET_DATASET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDatasetOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_dataset.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetDatasetErrorBody](amazon_cloudwatch/errors/get_dataset_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDatasetErrorBody](amazon_cloudwatch/errors/get_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_insight_rule_report(x_amz_target: XAmzTargetGetInsightRuleReportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInsightRuleReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns the time series data collected by a Contributor Insights rule. The data includes the identity and number of contributors to the log group. You can also optionally return one or more statistics about each data point in the time series. These statistics can include the following: UniqueContributors -- the number of unique contributors for each data point. MaxContributorValue -- the value of the top contributor for each data point. The identity of the contributor might change for each data point in the graph. If this rule aggregates by COUNT, the top contributor for each data point is the contributor with the most occurrences in that period. If the rule aggregates by SUM, the top contributor is the contributor with the highest sum in the log field specified by the rule's Value, during that period. SampleCount -- the number of data points matched by the rule. Sum -- the sum of the values from all contributors during the time period represented by that data point. Minimum -- the minimum value from a single observation during the time period represented by that data point. Maximum -- the maximum value from a single observation during the time period represented by

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.get_insight_rule_report(
    XAmzTargetGetInsightRuleReport.GRANITE_SERVICE_VERSION20100801_GET_INSIGHT_RULE_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInsightRuleReportErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.get_insight_rule_report(
    XAmzTargetGetInsightRuleReport.GRANITE_SERVICE_VERSION20100801_GET_INSIGHT_RULE_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInsightRuleReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInsightRuleReportOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_insight_rule_report.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetInsightRuleReportErrorBody](amazon_cloudwatch/errors/get_insight_rule_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInsightRuleReportErrorBody](amazon_cloudwatch/errors/get_insight_rule_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_metric_data(x_amz_target: XAmzTargetGetMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetMetricDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can use the GetMetricData API to retrieve CloudWatch metric values. The operation can also include a CloudWatch Metrics Insights query, and one or more metric math functions. A GetMetricData operation that does not include a query can retrieve as many as 500 different metrics in a single request, with a total of as many as 100,800 data points. You can also optionally perform metric math expressions on the values of the returned statistics, to create new time series that represent new insights into your data. For example, using Lambda metrics, you could divide the Errors metric by the Invocations metric to get an error rate time series. For more information about metric math expressions, see Metric Math Syntax and Functions in the Amazon CloudWatch User Guide. If you include a Metrics Insights query, each GetMetricData operation can include only one query. But the same GetMetricData operation can also retrieve other metrics. Metrics Insights queries can query the most recent two weeks of metric data. For alarm condition evaluations, Metrics Insights queries can query only the most recent three hours of metric data. For more information about Metrics Insights, see Query your metr

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.get_metric_data(
    XAmzTargetGetMetricData.GRANITE_SERVICE_VERSION20100801_GET_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetricDataErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.get_metric_data(
    XAmzTargetGetMetricData.GRANITE_SERVICE_VERSION20100801_GET_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetricDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetMetricDataOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetMetricDataErrorBody](amazon_cloudwatch/errors/get_metric_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetMetricDataErrorBody](amazon_cloudwatch/errors/get_metric_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_metric_statistics(x_amz_target: XAmzTargetGetMetricStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetMetricStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets statistics for the specified metric. The maximum number of data points returned from a single call is 1,440. If you request more than 1,440 data points, CloudWatch returns an error. To reduce the number of data points, you can narrow the specified time range and make multiple requests across adjacent time ranges, or you can increase the specified period. Data points are not returned in chronological order. CloudWatch aggregates data points based on the length of the period that you specify. For example, if you request statistics with a one-hour period, CloudWatch aggregates all data points with time stamps that fall within each one-hour period. Therefore, the number of values aggregated by CloudWatch is larger than the number of data points returned. CloudWatch needs raw data points to calculate percentile statistics. If you publish data using a statistic set instead, you can only retrieve percentile statistics for this data if one of the following conditions is true: The SampleCount value of the statistic set is 1. The Min and the Max values of the statistic set are equal. Percentile statistics are not available for metrics when any of the metric values are negative numbers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.get_metric_statistics(
    XAmzTargetGetMetricStatistics.GRANITE_SERVICE_VERSION20100801_GET_METRIC_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetricStatisticsErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.get_metric_statistics(
    XAmzTargetGetMetricStatistics.GRANITE_SERVICE_VERSION20100801_GET_METRIC_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetricStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetMetricStatisticsOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_metric_statistics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetMetricStatisticsErrorBody](amazon_cloudwatch/errors/get_metric_statistics_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetMetricStatisticsErrorBody](amazon_cloudwatch/errors/get_metric_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_metric_widget_image(x_amz_target: XAmzTargetGetMetricWidgetImageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can use the GetMetricWidgetImage API to retrieve a snapshot graph of one or more Amazon CloudWatch metrics as a bitmap image. You can then embed this image into your services and products, such as wiki pages, reports, and documents. You could also retrieve images regularly, such as every minute, and create your own custom live dashboard. GetMetricWidgetImage is not available in the Amazon Web Services GovCloud (US) Regions. In those Regions, calls to this operation fail. For the list of Amazon CloudWatch features that are not available in Amazon Web Services GovCloud (US), see Amazon CloudWatch in Amazon Web Services GovCloud (US). The graph you retrieve can include all CloudWatch metric graph features, including metric math and horizontal and vertical annotations. There is a limit of 20 transactions per second for this API. Each GetMetricWidgetImage action has the following limits: As many as 100 metrics in the graph. Up to 100 KB uncompressed payload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.get_metric_widget_image(
    XAmzTargetGetMetricWidgetImage.GRANITE_SERVICE_VERSION20100801_GET_METRIC_WIDGET_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.get_metric_widget_image(
    XAmzTargetGetMetricWidgetImage.GRANITE_SERVICE_VERSION20100801_GET_METRIC_WIDGET_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetMetricWidgetImageOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_metric_widget_image.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [RawError](amazon_cloudwatch/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudwatch/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_managed_insight_rules(x_amz_target: XAmzTargetListManagedInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListManagedInsightRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list that contains the number of managed Contributor Insights rules in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.list_managed_insight_rules(
    XAmzTargetListManagedInsightRules.GRANITE_SERVICE_VERSION20100801_LIST_MANAGED_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListManagedInsightRulesErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.list_managed_insight_rules(
    XAmzTargetListManagedInsightRules.GRANITE_SERVICE_VERSION20100801_LIST_MANAGED_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListManagedInsightRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListManagedInsightRulesOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_managed_insight_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListManagedInsightRulesErrorBody](amazon_cloudwatch/errors/list_managed_insight_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListManagedInsightRulesErrorBody](amazon_cloudwatch/errors/list_managed_insight_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays the tags associated with a CloudWatch resource. Currently, alarms, dashboards, metric streams and Contributor Insights rules support tagging.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.GRANITE_SERVICE_VERSION20100801_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.GRANITE_SERVICE_VERSION20100801_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_cloudwatch/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_cloudwatch/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource1(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApplicationSignalsListTagsForResourceResponse, ListTagsForResource1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays the tags associated with a CloudWatch resource. Tags can be assigned to service level objectives.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.list_tags_for_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApplicationSignalsListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource1ErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.list_tags_for_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApplicationSignalsListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the CloudWatch resource that you want to view tags for. The ARN format of an Application Signals SLO is arn:aws:cloudwatch:Region:account-id:slo:slo-name For more information about ARN format, see Resource Types Defined by Amazon CloudWatch in the Amazon Web Services General Reference. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ApplicationSignalsListTagsForResourceResponse](amazon_cloudwatch/models/application_signals_list_tags_for_resource_response.py), [ListTagsForResource1ErrorBody](amazon_cloudwatch/errors/list_tags_for_resource1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApplicationSignalsListTagsForResourceResponse](amazon_cloudwatch/models/application_signals_list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResource1ErrorBody](amazon_cloudwatch/errors/list_tags_for_resource1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SyntheticsListTagsForResourceResponse, ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays the tags associated with a canary or group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SyntheticsListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SyntheticsListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the canary or group that you want to view tags for. The ARN format of a canary is arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is arn:aws:synthetics:Region:account-id:group:group-name |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[SyntheticsListTagsForResourceResponse](amazon_cloudwatch/models/synthetics_list_tags_for_resource_response.py), [ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody](amazon_cloudwatch/errors/list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SyntheticsListTagsForResourceResponse](amazon_cloudwatch/models/synthetics_list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody](amazon_cloudwatch/errors/list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_cloudwatch/models/bad_request_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_cloudwatch/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_cloudwatch/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_cloudwatch/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_composite_alarm(x_amz_target: XAmzTargetPutCompositeAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutCompositeAlarmErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a composite alarm. When you create a composite alarm, you specify a rule expression for the alarm that takes into account the alarm states of other alarms that you have created. The composite alarm goes into ALARM state only if all conditions of the rule are met. The alarms specified in a composite alarm's rule expression can include metric alarms and other composite alarms. The rule expression of a composite alarm can include as many as 100 underlying alarms. Any single alarm can be included in the rule expressions of as many as 150 composite alarms. Using composite alarms can reduce alarm noise. You can create multiple metric alarms, and also create a composite alarm and set up alerts only for the composite alarm. For example, you could create a composite alarm that goes into ALARM state only when more than one of the underlying metric alarms are in ALARM state. Composite alarms can take the following actions: Notify Amazon SNS topics. Invoke Lambda functions. Create OpsItems in Systems Manager Ops Center. Create incidents in Systems Manager Incident Manager. It is possible to create a loop or cycle of composite alarms, where composite alarm A depends on compos

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.put_composite_alarm(
    XAmzTargetPutCompositeAlarm.GRANITE_SERVICE_VERSION20100801_PUT_COMPOSITE_ALARM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCompositeAlarmErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.put_composite_alarm(
    XAmzTargetPutCompositeAlarm.GRANITE_SERVICE_VERSION20100801_PUT_COMPOSITE_ALARM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutCompositeAlarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutCompositeAlarmOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_composite_alarm.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutCompositeAlarmErrorBody](amazon_cloudwatch/errors/put_composite_alarm_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutCompositeAlarmErrorBody](amazon_cloudwatch/errors/put_composite_alarm_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_log_alarm(x_amz_target: XAmzTargetPutLogAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutLogAlarmErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a log alarm. A log alarm evaluates the results of a CloudWatch Logs scheduled query against the configured threshold and comparison operator to determine its state. When you create a log alarm, the operation creates a service-managed CloudWatch Logs scheduled query that runs the query string you provide on the schedule you configure. Each scheduled query execution returns one or more aggregated values determined by the AggregationExpression, and each aggregated value is compared against the alarm Threshold to determine the alarm state. The alarm uses M-out-of-N evaluation: if QueryResultsToAlarm out of the most recent QueryResultsToEvaluate query results breach the threshold, the alarm transitions to ALARM. Log alarms support the alarm states (OK, ALARM, INSUFFICIENT_DATA). Configure transition actions using OKActions, AlarmActions, and InsufficientDataActions. If you call this operation with the name of an existing log alarm, the operation replaces the previous configuration of that alarm. Permissions To create or update a log alarm, you must have the cloudwatch:PutLogAlarm permission. The IAM role specified in ScheduledQueryRoleARN must grant the CloudWatch Ala

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.put_log_alarm(
    XAmzTargetPutLogAlarm.GRANITE_SERVICE_VERSION20100801_PUT_LOG_ALARM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLogAlarmErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.put_log_alarm(
    XAmzTargetPutLogAlarm.GRANITE_SERVICE_VERSION20100801_PUT_LOG_ALARM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLogAlarmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutLogAlarmOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_log_alarm.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutLogAlarmErrorBody](amazon_cloudwatch/errors/put_log_alarm_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutLogAlarmErrorBody](amazon_cloudwatch/errors/put_log_alarm_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_managed_insight_rules(x_amz_target: XAmzTargetPutManagedInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutManagedInsightRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a managed Contributor Insights rule for a specified Amazon Web Services resource. When you enable a managed rule, you create a Contributor Insights rule that collects data from Amazon Web Services services. You cannot edit these rules with PutInsightRule. The rules can be enabled, disabled, and deleted using EnableInsightRules, DisableInsightRules, and DeleteInsightRules. If a previously created managed rule is currently disabled, a subsequent call to this API will re-enable it. Use ListManagedInsightRules to describe all available rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.put_managed_insight_rules(
    XAmzTargetPutManagedInsightRules.GRANITE_SERVICE_VERSION20100801_PUT_MANAGED_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutManagedInsightRulesErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.put_managed_insight_rules(
    XAmzTargetPutManagedInsightRules.GRANITE_SERVICE_VERSION20100801_PUT_MANAGED_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutManagedInsightRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutManagedInsightRulesOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_managed_insight_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutManagedInsightRulesErrorBody](amazon_cloudwatch/errors/put_managed_insight_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutManagedInsightRulesErrorBody](amazon_cloudwatch/errors/put_managed_insight_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_metric_alarm2(x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutMetricAlarm2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights query for an alarm, see Create alarms on Metrics Insights queries. Alarms based on anomaly detection models cannot have Auto Scaling actions. When this operation creates an alarm, the alarm state is immediately set to INSUFFICIENT_DATA. For PromQL alarms, the alarm state is instead immediately set to OK. The alarm is then evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous configuration of the alarm. If you are an IAM user, you must have Amazon EC2 permissions for some alarm operations: The iam:CreateServiceLinkedRole permission for all alarms with EC2 actions The iam:CreateServiceLinkedRole permissions to create an alarm with Systems Manager OpsItem or response plan actions. The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using the PutMetricAlarm API, Clou

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.put_metric_alarm2(
    XAmzTargetPutMetricAlarm.GRANITE_SERVICE_VERSION20100801_PUT_METRIC_ALARM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricAlarm2ErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.put_metric_alarm2(
    XAmzTargetPutMetricAlarm.GRANITE_SERVICE_VERSION20100801_PUT_METRIC_ALARM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricAlarm2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutMetricAlarmOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_metric_alarm.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutMetricAlarm2ErrorBody](amazon_cloudwatch/errors/put_metric_alarm2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutMetricAlarm2ErrorBody](amazon_cloudwatch/errors/put_metric_alarm2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_metric_data(x_amz_target: XAmzTargetPutMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutMetricDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Publishes metric data to Amazon CloudWatch. CloudWatch associates the data with the specified metric. If the specified metric does not exist, CloudWatch creates the metric. When CloudWatch creates a metric, it can take up to fifteen minutes for the metric to appear in calls to ListMetrics. You can publish metrics with associated entity data (so that related telemetry can be found and viewed together), or publish metric data by itself. To send entity data with your metrics, use the EntityMetricData parameter. To send metrics without entity data, use the MetricData parameter. The EntityMetricData structure includes MetricData structures for the metric data. You can publish either individual values in the Value field, or arrays of values and the number of times each value occurred during the period by using the Values and Counts fields in the MetricData structure. Using the Values and Counts method enables you to publish up to 150 values per metric with one PutMetricData request, and supports retrieving percentile statistics on this data. Each PutMetricData request is limited to 1 MB in size for HTTP POST requests. You can send a payload compressed by gzip. Each request is also limite

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.put_metric_data(
    XAmzTargetPutMetricData.GRANITE_SERVICE_VERSION20100801_PUT_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricDataErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.put_metric_data(
    XAmzTargetPutMetricData.GRANITE_SERVICE_VERSION20100801_PUT_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutMetricDataOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutMetricDataErrorBody](amazon_cloudwatch/errors/put_metric_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutMetricDataErrorBody](amazon_cloudwatch/errors/put_metric_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_alarm_state(x_amz_target: XAmzTargetSetAlarmStateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetAlarmStateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Temporarily sets the state of an alarm for testing purposes. When the updated state differs from the previous value, the action configured for the appropriate state is invoked. For example, if your alarm is configured to send an Amazon SNS message when an alarm is triggered, temporarily changing the alarm state to ALARM sends an SNS message. Metric alarms returns to their actual state quickly, often within seconds. Because the metric alarm state change happens quickly, it is typically only visible in the alarm's History tab in the Amazon CloudWatch console or through DescribeAlarmHistory. If you use SetAlarmState on a composite alarm, the composite alarm is not guaranteed to return to its actual state. It returns to its actual state only once any of its children alarms change state. It is also reevaluated if you update its configuration. If an alarm triggers EC2 Auto Scaling policies or application Auto Scaling policies, you must include information in the StateReasonData parameter to enable the policy to take the correct action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.set_alarm_state(
    XAmzTargetSetAlarmState.GRANITE_SERVICE_VERSION20100801_SET_ALARM_STATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetAlarmStateErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.set_alarm_state(
    XAmzTargetSetAlarmState.GRANITE_SERVICE_VERSION20100801_SET_ALARM_STATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetAlarmStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetAlarmStateOrStr](amazon_cloudwatch/models/enums/x_amz_target_set_alarm_state.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [SetAlarmStateErrorBody](amazon_cloudwatch/errors/set_alarm_state_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetAlarmStateErrorBody](amazon_cloudwatch/errors/set_alarm_state_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns one or more tags (key-value pairs) to the specified CloudWatch resource. Currently, the only CloudWatch resources that can be tagged are alarms, dashboards, metric streams and Contributor Insights rules. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the TagResource action with an alarm that already has tags. If you specify a new tag key for the alarm, this tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate as many as 50 tags with a CloudWatch resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.tag_resource(
    XAmzTargetTagResource.GRANITE_SERVICE_VERSION20100801_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.tag_resource(
    XAmzTargetTagResource.GRANITE_SERVICE_VERSION20100801_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_cloudwatch/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [TagResourceErrorBody](amazon_cloudwatch/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_cloudwatch/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 429, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource1(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResource1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns one or more tags (key-value pairs) to the specified resource. Both sinks and links can be tagged. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the TagResource action with a resource that already has tags. If you specify a new tag key for the alarm, this tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate as many as 50 tags with a resource. Unlike tagging permissions in other Amazon Web Services services, to tag or untag links and sinks you must have the oam:ResourceTag permission. The iam:ResourceTag permission does not allow you to tag and untag links and sinks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.tag_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource1ErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.tag_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource that you're adding tags to. The ARN format of a sink is arn:aws:oam:Region:account-id:sink/sink-id The ARN format of a link is arn:aws:oam:Region:account-id:link/link-id For more information about ARN format, see CloudWatch Logs resources and operations. |
| <code>body</code> | <code>[TagsRequest](amazon_cloudwatch/models/tags_request.py) \| [TagsRequestDict](amazon_cloudwatch/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResource1ErrorBody](amazon_cloudwatch/errors/tag_resource1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResource1ErrorBody](amazon_cloudwatch/errors/tag_resource1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TooManyTagsException](amazon_cloudwatch/models/too_many_tags_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns one or more tags (key-value pairs) to the specified canary or group. Tags can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a user permission to access or change only resources with certain tag values. Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the TagResource action with a resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag. You can associate as many as 50 tags with a canary or group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the canary or group that you're adding tags to. The ARN format of a canary is arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is arn:aws:synthetics:Region:account-id:group:group-name |
| <code>body</code> | <code>[TagsRequest](amazon_cloudwatch/models/tags_request.py) \| [TagsRequestDict](amazon_cloudwatch/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody](amazon_cloudwatch/errors/tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody](amazon_cloudwatch/errors/tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_cloudwatch/models/bad_request_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_cloudwatch/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_cloudwatch/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_cloudwatch/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs(*, body: TagResourceRequest | TagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns one or more tags (key-value pairs) to the specified CloudWatch resource, such as a service level objective. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the TagResource action with an alarm that already has tags. If you specify a new tag key for the alarm, this tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate as many as 50 tags with a CloudWatch resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TagResourceRequest](amazon_cloudwatch/models/tag_resource_request.py) \| [TagResourceRequestDict](amazon_cloudwatch/models/tag_resource_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody](amazon_cloudwatch/errors/tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody](amazon_cloudwatch/errors/tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[ApplicationSignalsServiceQuotaExceededException](amazon_cloudwatch/models/application_signals_service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified resource. Currently, alarms, dashboards, metric streams and Contributor Insights rules support tagging.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.untag_resource(
    XAmzTargetUntagResource.GRANITE_SERVICE_VERSION20100801_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.untag_resource(
    XAmzTargetUntagResource.GRANITE_SERVICE_VERSION20100801_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_cloudwatch/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_cloudwatch/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_cloudwatch/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 429, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
    "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
    "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the canary or group that you're removing tags from. The ARN format of a canary is arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is arn:aws:synthetics:Region:account-id:group:group-name |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The list of tag keys to remove from the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody](amazon_cloudwatch/errors/untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody](amazon_cloudwatch/errors/untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_cloudwatch/models/bad_request_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_cloudwatch/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_cloudwatch/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_cloudwatch/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post(*, body: UntagResourceRequest | UntagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cloudwatch_api.with_raw_response.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody
```

**Async**

```python
result = await async_client.amazon_cloudwatch_api.with_raw_response.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UntagResourceRequest](amazon_cloudwatch/models/untag_resource_request.py) \| [UntagResourceRequestDict](amazon_cloudwatch/models/untag_resource_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody](amazon_cloudwatch/errors/untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody](amazon_cloudwatch/errors/untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AnomalyDetectorApi

> Source: [AnomalyDetectorApi](amazon_cloudwatch/apis/anomaly_detector_api.py)

<details>
<summary><code>def delete_anomaly_detector(x_amz_target: XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAnomalyDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified anomaly detection model from your account. For more information about how to delete an anomaly detection model, see Deleting an anomaly detection model in the CloudWatch User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_detector_api.with_raw_response.delete_anomaly_detector(
    XAmzTargetAmazonCloudWatchAnomalyDetectorApi.GRANITE_SERVICE_VERSION20100801_DELETE_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnomalyDetectorErrorBody
```

**Async**

```python
result = await async_client.anomaly_detector_api.with_raw_response.delete_anomaly_detector(
    XAmzTargetAmazonCloudWatchAnomalyDetectorApi.GRANITE_SERVICE_VERSION20100801_DELETE_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnomalyDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_anomaly_detector_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteAnomalyDetectorErrorBody](amazon_cloudwatch/errors/delete_anomaly_detector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAnomalyDetectorErrorBody](amazon_cloudwatch/errors/delete_anomaly_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_anomaly_detectors(x_amz_target: XAmzTargetDescribeAnomalyDetectorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAnomalyDetectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the anomaly detection models that you have created in your account. For single metric anomaly detectors, you can list all of the models in your account or filter the results to only the models that are related to a certain namespace, metric name, or metric dimension. For metric math anomaly detectors, you can list them by adding METRIC_MATH to the AnomalyDetectorTypes array. This will return all metric math anomaly detectors in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_detector_api.with_raw_response.describe_anomaly_detectors(
    XAmzTargetDescribeAnomalyDetectors.GRANITE_SERVICE_VERSION20100801_DESCRIBE_ANOMALY_DETECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAnomalyDetectorsErrorBody
```

**Async**

```python
result = await async_client.anomaly_detector_api.with_raw_response.describe_anomaly_detectors(
    XAmzTargetDescribeAnomalyDetectors.GRANITE_SERVICE_VERSION20100801_DESCRIBE_ANOMALY_DETECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAnomalyDetectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAnomalyDetectorsOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_anomaly_detectors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeAnomalyDetectorsErrorBody](amazon_cloudwatch/errors/describe_anomaly_detectors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAnomalyDetectorsErrorBody](amazon_cloudwatch/errors/describe_anomaly_detectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_anomaly_detector(x_amz_target: XAmzTargetPutAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAnomalyDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an anomaly detection model for a CloudWatch metric. You can use the model to display a band of expected normal values when the metric is graphed. If you have enabled unified cross-account observability, and this account is a monitoring account, the metric can be in the same account or a source account. You can specify the account ID in the object you specify in the SingleMetricAnomalyDetector parameter. For more information, see CloudWatch Anomaly Detection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_detector_api.with_raw_response.put_anomaly_detector(
    XAmzTargetPutAnomalyDetector.GRANITE_SERVICE_VERSION20100801_PUT_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAnomalyDetectorErrorBody
```

**Async**

```python
result = await async_client.anomaly_detector_api.with_raw_response.put_anomaly_detector(
    XAmzTargetPutAnomalyDetector.GRANITE_SERVICE_VERSION20100801_PUT_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAnomalyDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAnomalyDetectorOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_anomaly_detector.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutAnomalyDetectorErrorBody](amazon_cloudwatch/errors/put_anomaly_detector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAnomalyDetectorErrorBody](amazon_cloudwatch/errors/put_anomaly_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Application

> Source: [Application](amazon_cloudwatch/apis/application.py)

<details>
<summary><code>def create_application(x_amz_target: XAmzTargetAmazonCloudWatchApplicationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an application that is created from a resource group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.application.with_raw_response.create_application(
    XAmzTargetAmazonCloudWatchApplicationApi.EC2_WINDOWS_BARLEY_SERVICE_CREATE_APPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApplicationErrorBody
```

**Async**

```python
result = await async_client.application.with_raw_response.create_application(
    XAmzTargetAmazonCloudWatchApplicationApi.EC2_WINDOWS_BARLEY_SERVICE_CREATE_APPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchApplicationApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_application_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateApplicationErrorBody](amazon_cloudwatch/errors/create_application_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateApplicationErrorBody](amazon_cloudwatch/errors/create_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application(x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified application from monitoring. Does not delete the application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.application.with_raw_response.delete_application(
    XAmzTargetDeleteApplication.EC2_WINDOWS_BARLEY_SERVICE_DELETE_APPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationErrorBody
```

**Async**

```python
result = await async_client.application.with_raw_response.delete_application(
    XAmzTargetDeleteApplication.EC2_WINDOWS_BARLEY_SERVICE_DELETE_APPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteApplicationOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteApplicationErrorBody](amazon_cloudwatch/errors/delete_application_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteApplicationErrorBody](amazon_cloudwatch/errors/delete_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_application(x_amz_target: XAmzTargetDescribeApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.application.with_raw_response.describe_application(
    XAmzTargetDescribeApplication.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_APPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeApplicationErrorBody
```

**Async**

```python
result = await async_client.application.with_raw_response.describe_application(
    XAmzTargetDescribeApplication.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_APPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeApplicationOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeApplicationErrorBody](amazon_cloudwatch/errors/describe_application_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeApplicationErrorBody](amazon_cloudwatch/errors/describe_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_applications(x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListApplicationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the IDs of the applications that you are monitoring.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.application.with_raw_response.list_applications(
    XAmzTargetListApplications.EC2_WINDOWS_BARLEY_SERVICE_LIST_APPLICATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationsErrorBody
```

**Async**

```python
result = await async_client.application.with_raw_response.list_applications(
    XAmzTargetListApplications.EC2_WINDOWS_BARLEY_SERVICE_LIST_APPLICATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_applications.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListApplicationsErrorBody](amazon_cloudwatch/errors/list_applications_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListApplicationsErrorBody](amazon_cloudwatch/errors/list_applications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_application(x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.application.with_raw_response.update_application(
    XAmzTargetUpdateApplication.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_APPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApplicationErrorBody
```

**Async**

```python
result = await async_client.application.with_raw_response.update_application(
    XAmzTargetUpdateApplication.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_APPLICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateApplicationOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateApplicationErrorBody](amazon_cloudwatch/errors/update_application_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateApplicationErrorBody](amazon_cloudwatch/errors/update_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AppmonitorApi

> Source: [AppmonitorApi](amazon_cloudwatch/apis/appmonitor_api.py)

<details>
<summary><code>def create_app_monitor(*, body: AppmonitorRequest | AppmonitorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAppMonitorResponse, CreateAppMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Amazon CloudWatch RUM app monitor, which collects telemetry data from your application and sends that data to RUM. The data includes performance and reliability information such as page load time, client-side errors, and user behavior. You use this operation only to create a new app monitor. To update an existing app monitor, use UpdateAppMonitor instead. After you create an app monitor, sign in to the CloudWatch RUM console to get the JavaScript code snippet to add to your web application. For more information, see How do I find a code snippet that I've already generated?

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.appmonitor_api.with_raw_response.create_app_monitor()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAppMonitorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAppMonitorErrorBody
```

**Async**

```python
result = await async_client.appmonitor_api.with_raw_response.create_app_monitor()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAppMonitorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAppMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AppmonitorRequest](amazon_cloudwatch/models/appmonitor_request.py) \| [AppmonitorRequestDict](amazon_cloudwatch/models/appmonitor_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[CreateAppMonitorResponse](amazon_cloudwatch/models/create_app_monitor_response.py), [CreateAppMonitorErrorBody](amazon_cloudwatch/errors/create_app_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAppMonitorResponse](amazon_cloudwatch/models/create_app_monitor_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAppMonitorErrorBody](amazon_cloudwatch/errors/create_app_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 402 | <code>[RumServiceQuotaExceededException](amazon_cloudwatch/models/rum_service_quota_exceeded_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_app_monitor(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAppMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing app monitor. This immediately stops the collection of data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.appmonitor_api.with_raw_response.delete_app_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAppMonitorErrorBody
```

**Async**

```python
result = await async_client.appmonitor_api.with_raw_response.delete_app_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAppMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the app monitor to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAppMonitorErrorBody](amazon_cloudwatch/errors/delete_app_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAppMonitorErrorBody](amazon_cloudwatch/errors/delete_app_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_app_monitor(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAppMonitorResponse, GetAppMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the complete configuration information for one app monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.appmonitor_api.with_raw_response.get_app_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAppMonitorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAppMonitorErrorBody
```

**Async**

```python
result = await async_client.appmonitor_api.with_raw_response.get_app_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAppMonitorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAppMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The app monitor to retrieve information for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetAppMonitorResponse](amazon_cloudwatch/models/get_app_monitor_response.py), [GetAppMonitorErrorBody](amazon_cloudwatch/errors/get_app_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAppMonitorResponse](amazon_cloudwatch/models/get_app_monitor_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAppMonitorErrorBody](amazon_cloudwatch/errors/get_app_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_app_monitors(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAppMonitorsResponse, ListAppMonitorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the Amazon CloudWatch RUM app monitors in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.appmonitor_api.with_raw_response.list_app_monitors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAppMonitorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAppMonitorsErrorBody
```

**Async**

```python
result = await async_client.appmonitor_api.with_raw_response.list_app_monitors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAppMonitorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAppMonitorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. The default is 50. The maximum that you can specify is 100.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Use the token returned by the previous operation to request the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListAppMonitorsResponse](amazon_cloudwatch/models/list_app_monitors_response.py), [ListAppMonitorsErrorBody](amazon_cloudwatch/errors/list_app_monitors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAppMonitorsResponse](amazon_cloudwatch/models/list_app_monitors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAppMonitorsErrorBody](amazon_cloudwatch/errors/list_app_monitors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_rum_events(id_: str, *, body: AppmonitorsRequest | AppmonitorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PutRumEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code snippet that RUM generates for you to add to your application includes PutRumEvents operations to send this data to RUM. Each PutRumEvents operation can send a batch of events from one user session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.appmonitor_api.with_raw_response.put_rum_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRumEventsErrorBody
```

**Async**

```python
result = await async_client.appmonitor_api.with_raw_response.put_rum_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRumEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the app monitor that is sending this data. |
| <code>body</code> | <code>[AppmonitorsRequest](amazon_cloudwatch/models/appmonitors_request.py) \| [AppmonitorsRequestDict](amazon_cloudwatch/models/appmonitors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [PutRumEventsErrorBody](amazon_cloudwatch/errors/put_rum_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PutRumEventsErrorBody](amazon_cloudwatch/errors/put_rum_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_app_monitor(name: str, *, body: AppmonitorRequestUpdateAppMonitor | AppmonitorRequestUpdateAppMonitorDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateAppMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration of an existing app monitor. When you use this operation, only the parts of the app monitor configuration that you specify in this operation are changed. For any parameters that you omit, the existing values are kept. You can't use this operation to change the tags of an existing app monitor. To change the tags of an existing app monitor, use TagResource. To create a new app monitor, use CreateAppMonitor. After you update an app monitor, sign in to the CloudWatch RUM console to get the updated JavaScript code snippet to add to your web application. For more information, see How do I find a code snippet that I've already generated?

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.appmonitor_api.with_raw_response.update_app_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAppMonitorErrorBody
```

**Async**

```python
result = await async_client.appmonitor_api.with_raw_response.update_app_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAppMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the app monitor to update. |
| <code>body</code> | <code>[AppmonitorRequestUpdateAppMonitor](amazon_cloudwatch/models/appmonitor_request_update_app_monitor.py) \| [AppmonitorRequestUpdateAppMonitorDict](amazon_cloudwatch/models/appmonitor_request_update_app_monitor.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateAppMonitorErrorBody](amazon_cloudwatch/errors/update_app_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAppMonitorErrorBody](amazon_cloudwatch/errors/update_app_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CanaryApi

> Source: [CanaryApi](amazon_cloudwatch/apis/canary_api.py)

<details>
<summary><code>def create_canary(*, body: CanaryRequest | CanaryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCanaryResponse, CreateCanaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a canary. Canaries are scripts that monitor your endpoints and APIs from the outside-in. Canaries help you check the availability and latency of your web services and troubleshoot anomalies by investigating load time data, screenshots of the UI, logs, and metrics. You can set up a canary to run continuously or just once. Do not use CreateCanary to modify an existing canary. Use UpdateCanary instead. To create canaries, you must have the CloudWatchSyntheticsFullAccess policy. If you are creating a new IAM role for the canary, you also need the iam:CreateRole, iam:CreatePolicy and iam:AttachRolePolicy permissions. For more information, see Necessary Roles and Permissions. Do not include secrets or proprietary information in your canary names. The canary name makes up part of the Amazon Resource Name (ARN) for the canary, and the ARN is included in outbound calls over the internet. For more information, see Security Considerations for Synthetics Canaries.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.canary_api.with_raw_response.create_canary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCanaryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCanaryErrorBody
```

**Async**

```python
result = await async_client.canary_api.with_raw_response.create_canary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCanaryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCanaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CanaryRequest](amazon_cloudwatch/models/canary_request.py) \| [CanaryRequestDict](amazon_cloudwatch/models/canary_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[CreateCanaryResponse](amazon_cloudwatch/models/create_canary_response.py), [CreateCanaryErrorBody](amazon_cloudwatch/errors/create_canary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCanaryResponse](amazon_cloudwatch/models/create_canary_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCanaryErrorBody](amazon_cloudwatch/errors/create_canary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 413 | <code>[RequestEntityTooLargeException](amazon_cloudwatch/models/request_entity_too_large_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_canary(name: str, *, delete_lambda: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteCanaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes the specified canary. If the canary's ProvisionedResourceCleanup field is set to AUTOMATIC or you specify DeleteLambda in this operation as true, CloudWatch Synthetics also deletes the Lambda functions and layers that are used by the canary. Other resources used and created by the canary are not automatically deleted. After you delete a canary, you should also delete the following: The CloudWatch alarms created for this canary. These alarms have a name of Synthetics-Alarm-first-198-characters-of-canary-name-canaryId-alarm number Amazon S3 objects and buckets, such as the canary's artifact location. IAM roles created for the canary. If they were created in the console, these roles have the name role/service-role/CloudWatchSyntheticsRole-First-21-Characters-of-CanaryName CloudWatch Logs log groups created for the canary. These logs groups have the name /aws/lambda/cwsyn-First-21-Characters-of-CanaryName Before you delete a canary, you might want to use GetCanary to display the information about this canary. Make note of the information returned by this operation so that you can delete these resources after you delete the canary.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.canary_api.with_raw_response.delete_canary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCanaryErrorBody
```

**Async**

```python
result = await async_client.canary_api.with_raw_response.delete_canary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCanaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the canary that you want to delete. To find the names of your canaries, use DescribeCanaries. |
| <code>delete_lambda</code> | <code>bool \| None</code> | Specifies whether to also delete the Lambda functions and layers used by this canary. The default is false. Your setting for this parameter is used only if the canary doesn't have AUTOMATIC for its ProvisionedResourceCleanup field. If that field is set to AUTOMATIC, then the Lambda functions and layers will be deleted when this canary is deleted. Type: Boolean<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteCanaryErrorBody](amazon_cloudwatch/errors/delete_canary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCanaryErrorBody](amazon_cloudwatch/errors/delete_canary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_canaries(*, body: CanariesRequest | CanariesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeCanariesResponse, DescribeCanariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns a list of the canaries in your account, along with full details about each canary. This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the Names parameter, the operation is successful only if you have authorization to view all the canaries that you specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to viewing specific canaries.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.canary_api.with_raw_response.describe_canaries()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCanariesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCanariesErrorBody
```

**Async**

```python
result = await async_client.canary_api.with_raw_response.describe_canaries()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCanariesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCanariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CanariesRequest](amazon_cloudwatch/models/canaries_request.py) \| [CanariesRequestDict](amazon_cloudwatch/models/canaries_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[DescribeCanariesResponse](amazon_cloudwatch/models/describe_canaries_response.py), [DescribeCanariesErrorBody](amazon_cloudwatch/errors/describe_canaries_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeCanariesResponse](amazon_cloudwatch/models/describe_canaries_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeCanariesErrorBody](amazon_cloudwatch/errors/describe_canaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_canaries_last_run(*, body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeCanariesLastRunResponse, DescribeCanariesLastRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to see information from the most recent run of each canary that you have created. This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the Names parameter, the operation is successful only if you have authorization to view all the canaries that you specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to viewing specific canaries.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.canary_api.with_raw_response.describe_canaries_last_run()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCanariesLastRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCanariesLastRunErrorBody
```

**Async**

```python
result = await async_client.canary_api.with_raw_response.describe_canaries_last_run()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCanariesLastRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCanariesLastRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CanariesLastRunRequest](amazon_cloudwatch/models/canaries_last_run_request.py) \| [CanariesLastRunRequestDict](amazon_cloudwatch/models/canaries_last_run_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[DescribeCanariesLastRunResponse](amazon_cloudwatch/models/describe_canaries_last_run_response.py), [DescribeCanariesLastRunErrorBody](amazon_cloudwatch/errors/describe_canaries_last_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeCanariesLastRunResponse](amazon_cloudwatch/models/describe_canaries_last_run_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeCanariesLastRunErrorBody](amazon_cloudwatch/errors/describe_canaries_last_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_canary(name: str, *, dry_run_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCanaryResponse, GetCanaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves complete information about one canary. You must specify the name of the canary that you want. To get a list of canaries and their names, use DescribeCanaries.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.canary_api.with_raw_response.get_canary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCanaryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCanaryErrorBody
```

**Async**

```python
result = await async_client.canary_api.with_raw_response.get_canary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCanaryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCanaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the canary that you want details for. |
| <code>dry_run_id</code> | <code>str \| None</code> | The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve information about the dry run.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetCanaryResponse](amazon_cloudwatch/models/get_canary_response.py), [GetCanaryErrorBody](amazon_cloudwatch/errors/get_canary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCanaryResponse](amazon_cloudwatch/models/get_canary_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCanaryErrorBody](amazon_cloudwatch/errors/get_canary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_canary(name: str, *, body: CanaryRequestUpdateCanary | CanaryRequestUpdateCanaryDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateCanaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration of a canary that has already been created. For multibrowser canaries, you can add or remove browsers by updating the browserConfig list in the update call. For example: To add Firefox to a canary that currently uses Chrome, specify browserConfigs as [CHROME, FIREFOX] To remove Firefox and keep only Chrome, specify browserConfigs as [CHROME] You can't use this operation to update the tags of an existing canary. To change the tags of an existing canary, use TagResource. When you use the dryRunId field when updating a canary, the only other field you can provide is the Schedule. Adding any other field will thrown an exception.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.canary_api.with_raw_response.update_canary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCanaryErrorBody
```

**Async**

```python
result = await async_client.canary_api.with_raw_response.update_canary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCanaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the canary that you want to update. To find the names of your canaries, use DescribeCanaries. You cannot change the name of a canary that has already been created. |
| <code>body</code> | <code>[CanaryRequestUpdateCanary](amazon_cloudwatch/models/canary_request_update_canary.py) \| [CanaryRequestUpdateCanaryDict](amazon_cloudwatch/models/canary_request_update_canary.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateCanaryErrorBody](amazon_cloudwatch/errors/update_canary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCanaryErrorBody](amazon_cloudwatch/errors/update_canary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 403 | <code>[SyntheticsAccessDeniedException](amazon_cloudwatch/models/synthetics_access_denied_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 413 | <code>[RequestEntityTooLargeException](amazon_cloudwatch/models/request_entity_too_large_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Component

> Source: [Component](amazon_cloudwatch/apis/component.py)

<details>
<summary><code>def create_component(x_amz_target: XAmzTargetAmazonCloudWatchComponentApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateComponentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a custom component by grouping similar standalone instances to monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.component.with_raw_response.create_component(
    XAmzTargetAmazonCloudWatchComponentApi.EC2_WINDOWS_BARLEY_SERVICE_CREATE_COMPONENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateComponentErrorBody
```

**Async**

```python
result = await async_client.component.with_raw_response.create_component(
    XAmzTargetAmazonCloudWatchComponentApi.EC2_WINDOWS_BARLEY_SERVICE_CREATE_COMPONENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchComponentApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_component_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateComponentErrorBody](amazon_cloudwatch/errors/create_component_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateComponentErrorBody](amazon_cloudwatch/errors/create_component_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_component(x_amz_target: XAmzTargetDeleteComponentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteComponentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Ungroups a custom component. When you ungroup custom components, all applicable monitors that are set up for the component are removed and the instances revert to their standalone status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.component.with_raw_response.delete_component(
    XAmzTargetDeleteComponent.EC2_WINDOWS_BARLEY_SERVICE_DELETE_COMPONENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteComponentErrorBody
```

**Async**

```python
result = await async_client.component.with_raw_response.delete_component(
    XAmzTargetDeleteComponent.EC2_WINDOWS_BARLEY_SERVICE_DELETE_COMPONENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteComponentOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_component.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteComponentErrorBody](amazon_cloudwatch/errors/delete_component_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteComponentErrorBody](amazon_cloudwatch/errors/delete_component_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_component(x_amz_target: XAmzTargetDescribeComponentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeComponentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a component and lists the resources that are grouped together in a component.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.component.with_raw_response.describe_component(
    XAmzTargetDescribeComponent.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_COMPONENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComponentErrorBody
```

**Async**

```python
result = await async_client.component.with_raw_response.describe_component(
    XAmzTargetDescribeComponent.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_COMPONENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeComponentOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_component.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeComponentErrorBody](amazon_cloudwatch/errors/describe_component_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeComponentErrorBody](amazon_cloudwatch/errors/describe_component_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_components(x_amz_target: XAmzTargetListComponentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListComponentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the auto-grouped, standalone, and custom components of the application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.component.with_raw_response.list_components(
    XAmzTargetListComponents.EC2_WINDOWS_BARLEY_SERVICE_LIST_COMPONENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentsErrorBody
```

**Async**

```python
result = await async_client.component.with_raw_response.list_components(
    XAmzTargetListComponents.EC2_WINDOWS_BARLEY_SERVICE_LIST_COMPONENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListComponentsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_components.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListComponentsErrorBody](amazon_cloudwatch/errors/list_components_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListComponentsErrorBody](amazon_cloudwatch/errors/list_components_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_component(x_amz_target: XAmzTargetUpdateComponentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateComponentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the custom component name and/or the list of resources that make up the component.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.component.with_raw_response.update_component(
    XAmzTargetUpdateComponent.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_COMPONENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateComponentErrorBody
```

**Async**

```python
result = await async_client.component.with_raw_response.update_component(
    XAmzTargetUpdateComponent.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_COMPONENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateComponentOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_component.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateComponentErrorBody](amazon_cloudwatch/errors/update_component_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateComponentErrorBody](amazon_cloudwatch/errors/update_component_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Dashboards

> Source: [Dashboards](amazon_cloudwatch/apis/dashboards.py)

<details>
<summary><code>def delete_dashboards(x_amz_target: XAmzTargetAmazonCloudWatchDashboardsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDashboardsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes all dashboards that you specify. You can specify up to 100 dashboards to delete. If there is an error during this call, the operation attempts to delete as many dashboards as possible.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboards.with_raw_response.delete_dashboards(
    XAmzTargetAmazonCloudWatchDashboardsApi.GRANITE_SERVICE_VERSION20100801_DELETE_DASHBOARDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDashboardsErrorBody
```

**Async**

```python
result = await async_client.dashboards.with_raw_response.delete_dashboards(
    XAmzTargetAmazonCloudWatchDashboardsApi.GRANITE_SERVICE_VERSION20100801_DELETE_DASHBOARDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDashboardsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchDashboardsApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_dashboards_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteDashboardsErrorBody](amazon_cloudwatch/errors/delete_dashboards_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDashboardsErrorBody](amazon_cloudwatch/errors/delete_dashboards_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_dashboard(x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays the details of the dashboard that you specify. To copy an existing dashboard, use GetDashboard, and then use the data returned within DashboardBody as the template for the new dashboard when you call PutDashboard to create the copy. You might have recently enabled an opt-in Region (Region that is disabled by default) for your account. In that Region, GetDashboard can return an access denied error for up to 24 hours after you enable the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your permissions. Because dashboards are global, you can call GetDashboard in any other enabled Region, or retry after propagation completes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboards.with_raw_response.get_dashboard(
    XAmzTargetGetDashboard.GRANITE_SERVICE_VERSION20100801_GET_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDashboardErrorBody
```

**Async**

```python
result = await async_client.dashboards.with_raw_response.get_dashboard(
    XAmzTargetGetDashboard.GRANITE_SERVICE_VERSION20100801_GET_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDashboardOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_dashboard.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetDashboardErrorBody](amazon_cloudwatch/errors/get_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDashboardErrorBody](amazon_cloudwatch/errors/get_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_dashboards(x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDashboardsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the dashboards for your account. If you include DashboardNamePrefix, only those dashboards with names starting with the prefix are listed. Otherwise, all dashboards in your account are listed. ListDashboards returns up to 1000 results on one page. If there are more than 1000 dashboards, you can call ListDashboards again and include the value you received for NextToken in the first call, to receive the next 1000 results. You might have recently enabled an opt-in Region (Region that is disabled by default) for your account. In that Region, ListDashboards can return an access denied error for up to 24 hours after you enable the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your permissions. Because dashboards are global, you can call ListDashboards in any other enabled Region, or retry after propagation completes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboards.with_raw_response.list_dashboards(
    XAmzTargetListDashboards.GRANITE_SERVICE_VERSION20100801_LIST_DASHBOARDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDashboardsErrorBody
```

**Async**

```python
result = await async_client.dashboards.with_raw_response.list_dashboards(
    XAmzTargetListDashboards.GRANITE_SERVICE_VERSION20100801_LIST_DASHBOARDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDashboardsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDashboardsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_dashboards.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListDashboardsErrorBody](amazon_cloudwatch/errors/list_dashboards_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDashboardsErrorBody](amazon_cloudwatch/errors/list_dashboards_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_dashboard(x_amz_target: XAmzTargetPutDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a dashboard if it does not already exist, or updates an existing dashboard. If you update a dashboard, the entire contents are replaced with what you specify here. All dashboards in your account are global, not region-specific. A simple way to create a dashboard using PutDashboard is to copy an existing dashboard. To copy an existing dashboard using the console, you can load the dashboard and then use the View/edit source command in the Actions menu to display the JSON block for that dashboard. Another way to copy a dashboard is to use GetDashboard, and then use the data returned within DashboardBody as the template for the new dashboard when you call PutDashboard. When you create a dashboard with PutDashboard, a good practice is to add a text widget at the top of the dashboard with a message that the dashboard was created by script and should not be changed in the console. This message could also point console users to the location of the DashboardBody script or the CloudFormation template used to create the dashboard.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboards.with_raw_response.put_dashboard(
    XAmzTargetPutDashboard.GRANITE_SERVICE_VERSION20100801_PUT_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDashboardErrorBody
```

**Async**

```python
result = await async_client.dashboards.with_raw_response.put_dashboard(
    XAmzTargetPutDashboard.GRANITE_SERVICE_VERSION20100801_PUT_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutDashboardOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_dashboard.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutDashboardErrorBody](amazon_cloudwatch/errors/put_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutDashboardErrorBody](amazon_cloudwatch/errors/put_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataProtectionPolicy

> Source: [DataProtectionPolicy](amazon_cloudwatch/apis/data_protection_policy.py)

<details>
<summary><code>def delete_data_protection_policy(x_amz_target: XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDataProtectionPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the data protection policy from the specified log group. For more information about data protection policies, see PutDataProtectionPolicy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_protection_policy.with_raw_response.delete_data_protection_policy(
    XAmzTargetAmazonCloudWatchDataProtectionPolicyApi.LOGS_20140328_DELETE_DATA_PROTECTION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataProtectionPolicyErrorBody
```

**Async**

```python
result = await async_client.data_protection_policy.with_raw_response.delete_data_protection_policy(
    XAmzTargetAmazonCloudWatchDataProtectionPolicyApi.LOGS_20140328_DELETE_DATA_PROTECTION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataProtectionPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_data_protection_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteDataProtectionPolicyErrorBody](amazon_cloudwatch/errors/delete_data_protection_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDataProtectionPolicyErrorBody](amazon_cloudwatch/errors/delete_data_protection_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_protection_policy(x_amz_target: XAmzTargetGetDataProtectionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDataProtectionPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a log group data protection policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_protection_policy.with_raw_response.get_data_protection_policy(
    XAmzTargetGetDataProtectionPolicy.LOGS_20140328_GET_DATA_PROTECTION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataProtectionPolicyErrorBody
```

**Async**

```python
result = await async_client.data_protection_policy.with_raw_response.get_data_protection_policy(
    XAmzTargetGetDataProtectionPolicy.LOGS_20140328_GET_DATA_PROTECTION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataProtectionPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDataProtectionPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_data_protection_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetDataProtectionPolicyErrorBody](amazon_cloudwatch/errors/get_data_protection_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDataProtectionPolicyErrorBody](amazon_cloudwatch/errors/get_data_protection_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_data_protection_policy(x_amz_target: XAmzTargetPutDataProtectionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutDataProtectionPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a data protection policy for the specified log group. A data protection policy can help safeguard sensitive data that's ingested by the log group by auditing and masking the sensitive log data. Sensitive data is detected and masked when it is ingested into the log group. When you set a data protection policy, log events ingested into the log group before that time are not masked. By default, when a user views a log event that includes masked data, the sensitive data is replaced by asterisks. A user who has the logs:Unmask permission can use a GetLogEvents or FilterLogEvents operation with the unmask parameter set to true to view the unmasked log events. Users with the logs:Unmask can also view unmasked data in the CloudWatch Logs console by running a CloudWatch Logs Insights query with the unmask query command. For more information, including a list of types of data that can be audited and masked, see Protect sensitive log data with masking. The PutDataProtectionPolicy operation applies to only the specified log group. You can also use PutAccountPolicy to create an account-level data protection policy that applies to all log groups in the account, including both existing lo

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_protection_policy.with_raw_response.put_data_protection_policy(
    XAmzTargetPutDataProtectionPolicy.LOGS_20140328_PUT_DATA_PROTECTION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDataProtectionPolicyErrorBody
```

**Async**

```python
result = await async_client.data_protection_policy.with_raw_response.put_data_protection_policy(
    XAmzTargetPutDataProtectionPolicy.LOGS_20140328_PUT_DATA_PROTECTION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDataProtectionPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutDataProtectionPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_data_protection_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutDataProtectionPolicyErrorBody](amazon_cloudwatch/errors/put_data_protection_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutDataProtectionPolicyErrorBody](amazon_cloudwatch/errors/put_data_protection_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DeliveryApi

> Source: [DeliveryApi](amazon_cloudwatch/apis/delivery_api.py)

<details>
<summary><code>def create_delivery(x_amz_target: XAmzTargetAmazonCloudWatchDeliveryApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDeliveryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a delivery. A delivery is a connection between a logical delivery source and a logical delivery destination that you have already created. Only some Amazon Web Services services support being configured as a delivery source using this operation. These services are listed as Supported [V2 Permissions] in the table at Enabling logging from Amazon Web Services services. A delivery destination can represent a log group in CloudWatch Logs, an Amazon S3 bucket, a delivery stream in Firehose, or X-Ray. To configure logs delivery between a supported Amazon Web Services service and a destination, you must do the following: Create a delivery source, which is a logical object that represents the resource that is actually sending the logs. For more information, see PutDeliverySource. Create a delivery destination, which is a logical object that represents the actual delivery destination. For more information, see PutDeliveryDestination. If you are delivering logs cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by pairin

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_api.with_raw_response.create_delivery(
    XAmzTargetAmazonCloudWatchDeliveryApi.LOGS_20140328_CREATE_DELIVERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeliveryErrorBody
```

**Async**

```python
result = await async_client.delivery_api.with_raw_response.create_delivery(
    XAmzTargetAmazonCloudWatchDeliveryApi.LOGS_20140328_CREATE_DELIVERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeliveryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchDeliveryApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_delivery_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateDeliveryErrorBody](amazon_cloudwatch/errors/create_delivery_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDeliveryErrorBody](amazon_cloudwatch/errors/create_delivery_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_delivery(x_amz_target: XAmzTargetDeleteDeliveryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDeliveryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a delivery. A delivery is a connection between a logical delivery source and a logical delivery destination. Deleting a delivery only deletes the connection between the delivery source and delivery destination. It does not delete the delivery destination or the delivery source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_api.with_raw_response.delete_delivery(XAmzTargetDeleteDelivery.LOGS_20140328_DELETE_DELIVERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliveryErrorBody
```

**Async**

```python
result = await async_client.delivery_api.with_raw_response.delete_delivery(
    XAmzTargetDeleteDelivery.LOGS_20140328_DELETE_DELIVERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliveryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDeliveryOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_delivery.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteDeliveryErrorBody](amazon_cloudwatch/errors/delete_delivery_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDeliveryErrorBody](amazon_cloudwatch/errors/delete_delivery_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_deliveries(x_amz_target: XAmzTargetDescribeDeliveriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDeliveriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of the deliveries that have been created in the account. A delivery is a connection between a delivery source and a delivery destination . A delivery source represents an Amazon Web Services resource that sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or X-Ray. Only some Amazon Web Services services support being configured as a delivery source. These services are listed in Enable logging from Amazon Web Services services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_api.with_raw_response.describe_deliveries(
    XAmzTargetDescribeDeliveries.LOGS_20140328_DESCRIBE_DELIVERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliveriesErrorBody
```

**Async**

```python
result = await async_client.delivery_api.with_raw_response.describe_deliveries(
    XAmzTargetDescribeDeliveries.LOGS_20140328_DESCRIBE_DELIVERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliveriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDeliveriesOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_deliveries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeDeliveriesErrorBody](amazon_cloudwatch/errors/describe_deliveries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDeliveriesErrorBody](amazon_cloudwatch/errors/describe_deliveries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_delivery(x_amz_target: XAmzTargetGetDeliveryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDeliveryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns complete information about one logical delivery. A delivery is a connection between a delivery source and a delivery destination . A delivery source represents an Amazon Web Services resource that sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, or Firehose. Only some Amazon Web Services services support being configured as a delivery source. These services are listed in Enable logging from Amazon Web Services services. You need to specify the delivery id in this operation. You can find the IDs of the deliveries in your account with the DescribeDeliveries operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_api.with_raw_response.get_delivery(XAmzTargetGetDelivery.LOGS_20140328_GET_DELIVERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliveryErrorBody
```

**Async**

```python
result = await async_client.delivery_api.with_raw_response.get_delivery(
    XAmzTargetGetDelivery.LOGS_20140328_GET_DELIVERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliveryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeliveryOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_delivery.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetDeliveryErrorBody](amazon_cloudwatch/errors/get_delivery_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDeliveryErrorBody](amazon_cloudwatch/errors/get_delivery_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DeliveryDestinationApi

> Source: [DeliveryDestinationApi](amazon_cloudwatch/apis/delivery_destination_api.py)

<details>
<summary><code>def delete_delivery_destination(x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDeliveryDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a delivery destination. A delivery is a connection between a logical delivery source and a logical delivery destination. You can't delete a delivery destination if any current deliveries are associated with it. To find whether any deliveries are associated with this delivery destination, use the DescribeDeliveries operation and check the deliveryDestinationArn field in the results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_destination_api.with_raw_response.delete_delivery_destination(
    XAmzTargetAmazonCloudWatchDeliveryDestinationApi.LOGS_20140328_DELETE_DELIVERY_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliveryDestinationErrorBody
```

**Async**

```python
result = await async_client.delivery_destination_api.with_raw_response.delete_delivery_destination(
    XAmzTargetAmazonCloudWatchDeliveryDestinationApi.LOGS_20140328_DELETE_DELIVERY_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliveryDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_delivery_destination_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteDeliveryDestinationErrorBody](amazon_cloudwatch/errors/delete_delivery_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDeliveryDestinationErrorBody](amazon_cloudwatch/errors/delete_delivery_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_delivery_destinations(x_amz_target: XAmzTargetDescribeDeliveryDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDeliveryDestinationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of the delivery destinations that have been created in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_destination_api.with_raw_response.describe_delivery_destinations(
    XAmzTargetDescribeDeliveryDestinations.LOGS_20140328_DESCRIBE_DELIVERY_DESTINATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliveryDestinationsErrorBody
```

**Async**

```python
result = await async_client.delivery_destination_api.with_raw_response.describe_delivery_destinations(
    XAmzTargetDescribeDeliveryDestinations.LOGS_20140328_DESCRIBE_DELIVERY_DESTINATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliveryDestinationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDeliveryDestinationsOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_delivery_destinations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeDeliveryDestinationsErrorBody](amazon_cloudwatch/errors/describe_delivery_destinations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDeliveryDestinationsErrorBody](amazon_cloudwatch/errors/describe_delivery_destinations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_delivery_destination(x_amz_target: XAmzTargetGetDeliveryDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDeliveryDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves complete information about one delivery destination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_destination_api.with_raw_response.get_delivery_destination(
    XAmzTargetGetDeliveryDestination.LOGS_20140328_GET_DELIVERY_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliveryDestinationErrorBody
```

**Async**

```python
result = await async_client.delivery_destination_api.with_raw_response.get_delivery_destination(
    XAmzTargetGetDeliveryDestination.LOGS_20140328_GET_DELIVERY_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliveryDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeliveryDestinationOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_delivery_destination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetDeliveryDestinationErrorBody](amazon_cloudwatch/errors/get_delivery_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDeliveryDestinationErrorBody](amazon_cloudwatch/errors/get_delivery_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_delivery_destination(x_amz_target: XAmzTargetPutDeliveryDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutDeliveryDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a logical delivery destination. A delivery destination is an Amazon Web Services resource that represents an Amazon Web Services service that logs can be sent to. CloudWatch Logs, Amazon S3, and Firehose are supported as logs delivery destinations and X-Ray as the trace delivery destination. To configure logs delivery between a supported Amazon Web Services service and a destination, you must do the following: Create a delivery source, which is a logical object that represents the resource that is actually sending the logs. For more information, see PutDeliverySource. Use PutDeliveryDestination to create a delivery destination in the same account of the actual delivery destination. The delivery destination that you create is a logical object that represents the actual delivery destination. If you are delivering logs cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by pairing exactly one delivery source and one delivery destination. For more information, see CreateDelivery. You can configure a singl

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_destination_api.with_raw_response.put_delivery_destination(
    XAmzTargetPutDeliveryDestination.LOGS_20140328_PUT_DELIVERY_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDeliveryDestinationErrorBody
```

**Async**

```python
result = await async_client.delivery_destination_api.with_raw_response.put_delivery_destination(
    XAmzTargetPutDeliveryDestination.LOGS_20140328_PUT_DELIVERY_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDeliveryDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutDeliveryDestinationOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_delivery_destination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutDeliveryDestinationErrorBody](amazon_cloudwatch/errors/put_delivery_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutDeliveryDestinationErrorBody](amazon_cloudwatch/errors/put_delivery_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DeliveryDestinationPolicy

> Source: [DeliveryDestinationPolicy](amazon_cloudwatch/apis/delivery_destination_policy.py)

<details>
<summary><code>def delete_delivery_destination_policy(x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDeliveryDestinationPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a delivery destination policy. For more information about these policies, see PutDeliveryDestinationPolicy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_destination_policy.with_raw_response.delete_delivery_destination_policy(
    XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApi.LOGS_20140328_DELETE_DELIVERY_DESTINATION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliveryDestinationPolicyErrorBody
```

**Async**

```python
result = await async_client.delivery_destination_policy.with_raw_response.delete_delivery_destination_policy(
    XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApi.LOGS_20140328_DELETE_DELIVERY_DESTINATION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliveryDestinationPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_delivery_destination_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteDeliveryDestinationPolicyErrorBody](amazon_cloudwatch/errors/delete_delivery_destination_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDeliveryDestinationPolicyErrorBody](amazon_cloudwatch/errors/delete_delivery_destination_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_delivery_destination_policy(x_amz_target: XAmzTargetGetDeliveryDestinationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDeliveryDestinationPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the delivery destination policy assigned to the delivery destination that you specify. For more information about delivery destinations and their policies, see PutDeliveryDestinationPolicy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_destination_policy.with_raw_response.get_delivery_destination_policy(
    XAmzTargetGetDeliveryDestinationPolicy.LOGS_20140328_GET_DELIVERY_DESTINATION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliveryDestinationPolicyErrorBody
```

**Async**

```python
result = await async_client.delivery_destination_policy.with_raw_response.get_delivery_destination_policy(
    XAmzTargetGetDeliveryDestinationPolicy.LOGS_20140328_GET_DELIVERY_DESTINATION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliveryDestinationPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeliveryDestinationPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_delivery_destination_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetDeliveryDestinationPolicyErrorBody](amazon_cloudwatch/errors/get_delivery_destination_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDeliveryDestinationPolicyErrorBody](amazon_cloudwatch/errors/get_delivery_destination_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_delivery_destination_policy(x_amz_target: XAmzTargetPutDeliveryDestinationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutDeliveryDestinationPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and assigns an IAM policy that grants permissions to CloudWatch Logs to deliver logs cross-account to a specified destination in this account. To configure the delivery of logs from an Amazon Web Services service in another account to a logs delivery destination in the current account, you must do the following: Create a delivery source, which is a logical object that represents the resource that is actually sending the logs. For more information, see PutDeliverySource. Create a delivery destination, which is a logical object that represents the actual delivery destination. For more information, see PutDeliveryDestination. Use this operation in the destination account to assign an IAM policy to the destination. This policy allows delivery to that destination. Create a delivery by pairing exactly one delivery source and one delivery destination. For more information, see CreateDelivery. Only some Amazon Web Services services support being configured as a delivery source. These services are listed as Supported [V2 Permissions] in the table at Enabling logging from Amazon Web Services services. The contents of the policy must include two statements. One statement enables gener

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_destination_policy.with_raw_response.put_delivery_destination_policy(
    XAmzTargetPutDeliveryDestinationPolicy.LOGS_20140328_PUT_DELIVERY_DESTINATION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDeliveryDestinationPolicyErrorBody
```

**Async**

```python
result = await async_client.delivery_destination_policy.with_raw_response.put_delivery_destination_policy(
    XAmzTargetPutDeliveryDestinationPolicy.LOGS_20140328_PUT_DELIVERY_DESTINATION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDeliveryDestinationPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutDeliveryDestinationPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_delivery_destination_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutDeliveryDestinationPolicyErrorBody](amazon_cloudwatch/errors/put_delivery_destination_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutDeliveryDestinationPolicyErrorBody](amazon_cloudwatch/errors/put_delivery_destination_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DeliverySourceApi

> Source: [DeliverySourceApi](amazon_cloudwatch/apis/delivery_source_api.py)

<details>
<summary><code>def delete_delivery_source(x_amz_target: XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDeliverySourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a delivery source. A delivery is a connection between a logical delivery source and a logical delivery destination. You can't delete a delivery source if any current deliveries are associated with it. To find whether any deliveries are associated with this delivery source, use the DescribeDeliveries operation and check the deliverySourceName field in the results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_source_api.with_raw_response.delete_delivery_source(
    XAmzTargetAmazonCloudWatchDeliverySourceApi.LOGS_20140328_DELETE_DELIVERY_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliverySourceErrorBody
```

**Async**

```python
result = await async_client.delivery_source_api.with_raw_response.delete_delivery_source(
    XAmzTargetAmazonCloudWatchDeliverySourceApi.LOGS_20140328_DELETE_DELIVERY_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliverySourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_delivery_source_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteDeliverySourceErrorBody](amazon_cloudwatch/errors/delete_delivery_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDeliverySourceErrorBody](amazon_cloudwatch/errors/delete_delivery_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_delivery_sources(x_amz_target: XAmzTargetDescribeDeliverySourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDeliverySourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of the delivery sources that have been created in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_source_api.with_raw_response.describe_delivery_sources(
    XAmzTargetDescribeDeliverySources.LOGS_20140328_DESCRIBE_DELIVERY_SOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliverySourcesErrorBody
```

**Async**

```python
result = await async_client.delivery_source_api.with_raw_response.describe_delivery_sources(
    XAmzTargetDescribeDeliverySources.LOGS_20140328_DESCRIBE_DELIVERY_SOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliverySourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDeliverySourcesOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_delivery_sources.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeDeliverySourcesErrorBody](amazon_cloudwatch/errors/describe_delivery_sources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDeliverySourcesErrorBody](amazon_cloudwatch/errors/describe_delivery_sources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_delivery_source(x_amz_target: XAmzTargetGetDeliverySourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDeliverySourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves complete information about one delivery source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_source_api.with_raw_response.get_delivery_source(
    XAmzTargetGetDeliverySource.LOGS_20140328_GET_DELIVERY_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliverySourceErrorBody
```

**Async**

```python
result = await async_client.delivery_source_api.with_raw_response.get_delivery_source(
    XAmzTargetGetDeliverySource.LOGS_20140328_GET_DELIVERY_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeliverySourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeliverySourceOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_delivery_source.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetDeliverySourceErrorBody](amazon_cloudwatch/errors/get_delivery_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDeliverySourceErrorBody](amazon_cloudwatch/errors/get_delivery_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_delivery_source(x_amz_target: XAmzTargetPutDeliverySourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutDeliverySourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a logical delivery source. A delivery source represents an Amazon Web Services resource that sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or X-Ray for sending traces. To configure logs delivery between a delivery destination and an Amazon Web Services service that is supported as a delivery source, you must do the following: Use PutDeliverySource to create a delivery source, which is a logical object that represents the resource that is actually sending the logs. Use PutDeliveryDestination to create a delivery destination, which is a logical object that represents the actual delivery destination. For more information, see PutDeliveryDestination. If you are delivering logs cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by pairing exactly one delivery source and one delivery destination. For more information, see CreateDelivery. You can configure a single delivery source to send logs to multiple destinations by creating multiple deliveries.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_source_api.with_raw_response.put_delivery_source(
    XAmzTargetPutDeliverySource.LOGS_20140328_PUT_DELIVERY_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDeliverySourceErrorBody
```

**Async**

```python
result = await async_client.delivery_source_api.with_raw_response.put_delivery_source(
    XAmzTargetPutDeliverySource.LOGS_20140328_PUT_DELIVERY_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDeliverySourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutDeliverySourceOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_delivery_source.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutDeliverySourceErrorBody](amazon_cloudwatch/errors/put_delivery_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutDeliverySourceErrorBody](amazon_cloudwatch/errors/put_delivery_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DestinationApi

> Source: [DestinationApi](amazon_cloudwatch/apis/destination_api.py)

<details>
<summary><code>def delete_destination(x_amz_target: XAmzTargetAmazonCloudWatchDestinationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified destination, and eventually disables all the subscription filters that publish to it. This operation does not delete the physical resource encapsulated by the destination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.destination_api.with_raw_response.delete_destination(
    XAmzTargetAmazonCloudWatchDestinationApi.LOGS_20140328_DELETE_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDestinationErrorBody
```

**Async**

```python
result = await async_client.destination_api.with_raw_response.delete_destination(
    XAmzTargetAmazonCloudWatchDestinationApi.LOGS_20140328_DELETE_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchDestinationApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_destination_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteDestinationErrorBody](amazon_cloudwatch/errors/delete_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDestinationErrorBody](amazon_cloudwatch/errors/delete_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_destinations(x_amz_target: XAmzTargetDescribeDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDestinationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all your destinations. The results are ASCII-sorted by destination name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.destination_api.with_raw_response.describe_destinations(
    XAmzTargetDescribeDestinations.LOGS_20140328_DESCRIBE_DESTINATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDestinationsErrorBody
```

**Async**

```python
result = await async_client.destination_api.with_raw_response.describe_destinations(
    XAmzTargetDescribeDestinations.LOGS_20140328_DESCRIBE_DESTINATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDestinationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDestinationsOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_destinations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeDestinationsErrorBody](amazon_cloudwatch/errors/describe_destinations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDestinationsErrorBody](amazon_cloudwatch/errors/describe_destinations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_destination(x_amz_target: XAmzTargetPutDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a destination. This operation is used only to create destinations for cross-account subscriptions. A destination encapsulates a physical resource (such as an Amazon Kinesis stream). With a destination, you can subscribe to a real-time stream of log events for a different account, ingested using PutLogEvents. Through an access policy, a destination controls what is written to it. By default, PutDestination does not set any access policy with the destination, which means a cross-account user cannot call PutSubscriptionFilter against this destination. To enable this, the destination owner must call PutDestinationPolicy after PutDestination. To perform a PutDestination operation, you must also have the iam:PassRole permission.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.destination_api.with_raw_response.put_destination(
    XAmzTargetPutDestination.LOGS_20140328_PUT_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDestinationErrorBody
```

**Async**

```python
result = await async_client.destination_api.with_raw_response.put_destination(
    XAmzTargetPutDestination.LOGS_20140328_PUT_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutDestinationOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_destination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutDestinationErrorBody](amazon_cloudwatch/errors/put_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutDestinationErrorBody](amazon_cloudwatch/errors/put_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ExportTaskApi

> Source: [ExportTaskApi](amazon_cloudwatch/apis/export_task_api.py)

<details>
<summary><code>def cancel_export_task(x_amz_target: XAmzTargetAmazonCloudWatchExportTaskApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelExportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the specified export task. The task must be in the PENDING or RUNNING state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.export_task_api.with_raw_response.cancel_export_task(
    XAmzTargetAmazonCloudWatchExportTaskApi.LOGS_20140328_CANCEL_EXPORT_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelExportTaskErrorBody
```

**Async**

```python
result = await async_client.export_task_api.with_raw_response.cancel_export_task(
    XAmzTargetAmazonCloudWatchExportTaskApi.LOGS_20140328_CANCEL_EXPORT_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelExportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchExportTaskApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_export_task_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CancelExportTaskErrorBody](amazon_cloudwatch/errors/cancel_export_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelExportTaskErrorBody](amazon_cloudwatch/errors/cancel_export_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_export_task(x_amz_target: XAmzTargetCreateExportTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateExportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an export task so that you can efficiently export data from a log group to an Amazon S3 bucket. When you perform a CreateExportTask operation, you must use credentials that have permission to write to the S3 bucket that you specify as the destination. Exporting log data to S3 buckets that are encrypted by KMS is supported. Exporting log data to Amazon S3 buckets that have S3 Object Lock enabled with a retention period is also supported. Exporting to S3 buckets that are encrypted with AES-256 is supported. This is an asynchronous call. If all the required information is provided, this operation initiates an export task and responds with the ID of the task. After the task has started, you can use DescribeExportTasks to get the status of the export task. Each account can only have one active (RUNNING or PENDING) export task at a time. To cancel an export task, use CancelExportTask. You can export logs from multiple log groups or multiple time ranges to the same S3 bucket. To separate log data for each export task, specify a prefix to be used as the Amazon S3 key prefix for all exported objects. We recommend that you don't regularly export to Amazon S3 as a way to continuously

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.export_task_api.with_raw_response.create_export_task(
    XAmzTargetCreateExportTask.LOGS_20140328_CREATE_EXPORT_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExportTaskErrorBody
```

**Async**

```python
result = await async_client.export_task_api.with_raw_response.create_export_task(
    XAmzTargetCreateExportTask.LOGS_20140328_CREATE_EXPORT_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateExportTaskOrStr](amazon_cloudwatch/models/enums/x_amz_target_create_export_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateExportTaskErrorBody](amazon_cloudwatch/errors/create_export_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateExportTaskErrorBody](amazon_cloudwatch/errors/create_export_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_export_tasks(x_amz_target: XAmzTargetDescribeExportTasksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeExportTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the specified export tasks. You can list all your export tasks or filter the results based on task ID or task status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.export_task_api.with_raw_response.describe_export_tasks(
    XAmzTargetDescribeExportTasks.LOGS_20140328_DESCRIBE_EXPORT_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExportTasksErrorBody
```

**Async**

```python
result = await async_client.export_task_api.with_raw_response.describe_export_tasks(
    XAmzTargetDescribeExportTasks.LOGS_20140328_DESCRIBE_EXPORT_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExportTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeExportTasksOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_export_tasks.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeExportTasksErrorBody](amazon_cloudwatch/errors/describe_export_tasks_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeExportTasksErrorBody](amazon_cloudwatch/errors/describe_export_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GroupApi

> Source: [GroupApi](amazon_cloudwatch/apis/group_api.py)

<details>
<summary><code>def create_group(*, body: GroupRequest | GroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGroupResponse, CreateGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a group which you can use to associate canaries with each other, including cross-Region canaries. Using groups can help you with managing and automating your canaries, and you can also view aggregated run results and statistics for all canaries in a group. Groups are global resources. When you create a group, it is replicated across Amazon Web Services Regions, and you can view it and add canaries to it from any Region. Although the group ARN format reflects the Region name where it was created, a group is not constrained to any Region. This means that you can put canaries from multiple Regions into the same group, and then use that group to view and manage all of those canaries in a single view. Groups are supported in all Regions except the Regions that are disabled by default. For more information about these Regions, see Enabling a Region. Each group can contain as many as 10 canaries. You can have as many as 20 groups in your account. Any single canary can be a member of up to 10 groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_api.with_raw_response.create_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupErrorBody
```

**Async**

```python
result = await async_client.group_api.with_raw_response.create_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GroupRequest](amazon_cloudwatch/models/group_request.py) \| [GroupRequestDict](amazon_cloudwatch/models/group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[CreateGroupResponse](amazon_cloudwatch/models/create_group_response.py), [CreateGroupErrorBody](amazon_cloudwatch/errors/create_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGroupResponse](amazon_cloudwatch/models/create_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGroupErrorBody](amazon_cloudwatch/errors/create_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 402 | <code>[SyntheticsServiceQuotaExceededException](amazon_cloudwatch/models/synthetics_service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_group(group_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a group. The group doesn't need to be empty to be deleted. If there are canaries in the group, they are not deleted when you delete the group. Groups are a global resource that appear in all Regions, but the request to delete a group must be made from its home Region. You can find the home Region of a group within its ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_api.with_raw_response.delete_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupErrorBody
```

**Async**

```python
result = await async_client.group_api.with_raw_response.delete_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_identifier</code> | <code>str</code> | Specifies which group to delete. You can specify the group name, the ARN, or the group ID as the GroupIdentifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteGroupErrorBody](amazon_cloudwatch/errors/delete_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteGroupErrorBody](amazon_cloudwatch/errors/delete_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group(group_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGroupResponse, GetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one group. Groups are a global resource, so you can use this operation from any Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_api.with_raw_response.get_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupErrorBody
```

**Async**

```python
result = await async_client.group_api.with_raw_response.get_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_identifier</code> | <code>str</code> | Specifies the group to return information for. You can specify the group name, the ARN, or the group ID as the GroupIdentifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetGroupResponse](amazon_cloudwatch/models/get_group_response.py), [GetGroupErrorBody](amazon_cloudwatch/errors/get_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGroupResponse](amazon_cloudwatch/models/get_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGroupErrorBody](amazon_cloudwatch/errors/get_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_associated_groups(resource_arn: str, *, body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAssociatedGroupsResponse, ListAssociatedGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the groups that the specified canary is associated with. The canary that you specify must be in the current Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_api.with_raw_response.list_associated_groups("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAssociatedGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssociatedGroupsErrorBody
```

**Async**

```python
result = await async_client.group_api.with_raw_response.list_associated_groups("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAssociatedGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssociatedGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the canary that you want to view groups for. |
| <code>body</code> | <code>[ResourceGroupsRequest](amazon_cloudwatch/models/resource_groups_request.py) \| [ResourceGroupsRequestDict](amazon_cloudwatch/models/resource_groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListAssociatedGroupsResponse](amazon_cloudwatch/models/list_associated_groups_response.py), [ListAssociatedGroupsErrorBody](amazon_cloudwatch/errors/list_associated_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAssociatedGroupsResponse](amazon_cloudwatch/models/list_associated_groups_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAssociatedGroupsErrorBody](amazon_cloudwatch/errors/list_associated_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups(*, body: GroupsRequest | GroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGroupsResponse, ListGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from all Regions are returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_api.with_raw_response.list_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsErrorBody
```

**Async**

```python
result = await async_client.group_api.with_raw_response.list_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GroupsRequest](amazon_cloudwatch/models/groups_request.py) \| [GroupsRequestDict](amazon_cloudwatch/models/groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListGroupsResponse](amazon_cloudwatch/models/list_groups_response.py), [ListGroupsErrorBody](amazon_cloudwatch/errors/list_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGroupsResponse](amazon_cloudwatch/models/list_groups_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGroupsErrorBody](amazon_cloudwatch/errors/list_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ImportTask

> Source: [ImportTask](amazon_cloudwatch/apis/import_task.py)

<details>
<summary><code>def cancel_import_task(x_amz_target: XAmzTargetAmazonCloudWatchImportTaskApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelImportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels an active import task and stops importing data from the CloudTrail Lake Event Data Store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_task.with_raw_response.cancel_import_task(
    XAmzTargetAmazonCloudWatchImportTaskApi.LOGS_20140328_CANCEL_IMPORT_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelImportTaskErrorBody
```

**Async**

```python
result = await async_client.import_task.with_raw_response.cancel_import_task(
    XAmzTargetAmazonCloudWatchImportTaskApi.LOGS_20140328_CANCEL_IMPORT_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelImportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchImportTaskApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_import_task_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CancelImportTaskErrorBody](amazon_cloudwatch/errors/cancel_import_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelImportTaskErrorBody](amazon_cloudwatch/errors/cancel_import_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_import_task(x_amz_target: XAmzTargetCreateImportTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateImportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an import from a data source to CloudWatch Log and creates a managed log group as the destination for the imported data. Currently, CloudTrail Event Data Store is the only supported data source. The import task must satisfy the following constraints: The specified source must be in an ACTIVE state. The API caller must have permissions to access the data in the provided source and to perform iam:PassRole on the provided import role which has the same permissions, as described below. The provided IAM role must trust the "cloudtrail.amazonaws.com" principal and have the following permissions: cloudtrail:GetEventDataStoreData logs:CreateLogGroup logs:CreateLogStream logs:PutResourcePolicy (If source has an associated Amazon Web Services KMS Key) kms:Decrypt (If source has an associated Amazon Web Services KMS Key) kms:GenerateDataKey Example IAM policy for provided import role: [ { "Effect": "Allow", "Action": "iam:PassRole", "Resource": "arn:aws:iam::123456789012:role/apiCallerCredentials", "Condition": { "StringLike": { "iam:AssociatedResourceARN": "arn:aws:logs:us-east-1:123456789012:log-group:aws/cloudtrail/f1d45bff-d0e3-4868-b5d9-2eb678aa32fb:*" } } }, { "Effect": "Allow",

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_task.with_raw_response.create_import_task(
    XAmzTargetCreateImportTask.LOGS_20140328_CREATE_IMPORT_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateImportTaskErrorBody
```

**Async**

```python
result = await async_client.import_task.with_raw_response.create_import_task(
    XAmzTargetCreateImportTask.LOGS_20140328_CREATE_IMPORT_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateImportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateImportTaskOrStr](amazon_cloudwatch/models/enums/x_amz_target_create_import_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateImportTaskErrorBody](amazon_cloudwatch/errors/create_import_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateImportTaskErrorBody](amazon_cloudwatch/errors/create_import_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_import_tasks(x_amz_target: XAmzTargetDescribeImportTasksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeImportTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists and describes import tasks, with optional filtering by import status and source ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_task.with_raw_response.describe_import_tasks(
    XAmzTargetDescribeImportTasks.LOGS_20140328_DESCRIBE_IMPORT_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImportTasksErrorBody
```

**Async**

```python
result = await async_client.import_task.with_raw_response.describe_import_tasks(
    XAmzTargetDescribeImportTasks.LOGS_20140328_DESCRIBE_IMPORT_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImportTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeImportTasksOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_import_tasks.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeImportTasksErrorBody](amazon_cloudwatch/errors/describe_import_tasks_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeImportTasksErrorBody](amazon_cloudwatch/errors/describe_import_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## IndexPolicyApi

> Source: [IndexPolicyApi](amazon_cloudwatch/apis/index_policy_api.py)

<details>
<summary><code>def delete_index_policy(x_amz_target: XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIndexPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a log-group level field index policy that was applied to a single log group. The indexing of the log events that happened before you delete the policy will still be used for as many as 30 days to improve CloudWatch Logs Insights queries. If the deleted policy included facet configurations, those facets will no longer be available for interactive exploration in the CloudWatch Logs Insights console for this log group. However, facet data is retained for up to 30 days. You can't use this operation to delete an account-level index policy. Instead, use DeleteAccountPolicy. If you delete a log-group level field index policy and there is an account-level field index policy, in a few minutes the log group begins using that account-wide policy to index new incoming log events. This operation only affects log group-level policies, including any facet configurations, and preserves any data source-based account policies that may apply to the log group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index_policy_api.with_raw_response.delete_index_policy(
    XAmzTargetAmazonCloudWatchIndexPolicyApi.LOGS_20140328_DELETE_INDEX_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIndexPolicyErrorBody
```

**Async**

```python
result = await async_client.index_policy_api.with_raw_response.delete_index_policy(
    XAmzTargetAmazonCloudWatchIndexPolicyApi.LOGS_20140328_DELETE_INDEX_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIndexPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_index_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteIndexPolicyErrorBody](amazon_cloudwatch/errors/delete_index_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIndexPolicyErrorBody](amazon_cloudwatch/errors/delete_index_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_index_policies(x_amz_target: XAmzTargetDescribeIndexPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeIndexPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the field index policies of the specified log group. For more information about field index policies, see PutIndexPolicy. If a specified log group has a log-group level index policy, that policy is returned by this operation. If a specified log group doesn't have a log-group level index policy, but an account-wide index policy applies to it, that account-wide policy is returned by this operation. To find information about only account-level policies, use DescribeAccountPolicies instead.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index_policy_api.with_raw_response.describe_index_policies(
    XAmzTargetDescribeIndexPolicies.LOGS_20140328_DESCRIBE_INDEX_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIndexPoliciesErrorBody
```

**Async**

```python
result = await async_client.index_policy_api.with_raw_response.describe_index_policies(
    XAmzTargetDescribeIndexPolicies.LOGS_20140328_DESCRIBE_INDEX_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIndexPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeIndexPoliciesOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_index_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeIndexPoliciesErrorBody](amazon_cloudwatch/errors/describe_index_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeIndexPoliciesErrorBody](amazon_cloudwatch/errors/describe_index_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_index_policy(x_amz_target: XAmzTargetPutIndexPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutIndexPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a field index policy for the specified log group. Only log groups in the Standard log class support field index policies. For more information about log classes, see Log classes. You can use field index policies to create field indexes on fields found in log events in the log group. Creating field indexes speeds up and lowers the costs for CloudWatch Logs Insights queries that reference those field indexes, because these queries attempt to skip the processing of log events that are known to not match the indexed field. Good fields to index are fields that you often need to query for and fields or values that match only a small fraction of the total log events. Common examples of indexes include request ID, session ID, userID, and instance IDs. For more information, see Create field indexes to improve query performance and reduce costs. You can configure indexed fields as facets to enable interactive exploration and filtering of your logs in the CloudWatch Logs Insights console. Facets allow you to view value distributions and counts for indexed fields without running queries. When you create a field index, you can optionally set it as a facet to enable this inter

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index_policy_api.with_raw_response.put_index_policy(
    XAmzTargetPutIndexPolicy.LOGS_20140328_PUT_INDEX_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIndexPolicyErrorBody
```

**Async**

```python
result = await async_client.index_policy_api.with_raw_response.put_index_policy(
    XAmzTargetPutIndexPolicy.LOGS_20140328_PUT_INDEX_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIndexPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutIndexPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_index_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutIndexPolicyErrorBody](amazon_cloudwatch/errors/put_index_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutIndexPolicyErrorBody](amazon_cloudwatch/errors/put_index_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InsightRuleApi

> Source: [InsightRuleApi](amazon_cloudwatch/apis/insight_rule_api.py)

<details>
<summary><code>def delete_insight_rules(x_amz_target: XAmzTargetAmazonCloudWatchInsightRuleApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteInsightRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes the specified Contributor Insights rules. If you create a rule, delete it, and then re-create it with the same name, historical data from the first time the rule was created might not be available.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.insight_rule_api.with_raw_response.delete_insight_rules(
    XAmzTargetAmazonCloudWatchInsightRuleApi.GRANITE_SERVICE_VERSION20100801_DELETE_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInsightRulesErrorBody
```

**Async**

```python
result = await async_client.insight_rule_api.with_raw_response.delete_insight_rules(
    XAmzTargetAmazonCloudWatchInsightRuleApi.GRANITE_SERVICE_VERSION20100801_DELETE_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInsightRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchInsightRuleApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_insight_rule_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteInsightRulesErrorBody](amazon_cloudwatch/errors/delete_insight_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteInsightRulesErrorBody](amazon_cloudwatch/errors/delete_insight_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_insight_rules(x_amz_target: XAmzTargetDescribeInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeInsightRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all the Contributor Insights rules in your account. For more information about Contributor Insights, see Using Contributor Insights to Analyze High-Cardinality Data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.insight_rule_api.with_raw_response.describe_insight_rules(
    XAmzTargetDescribeInsightRules.GRANITE_SERVICE_VERSION20100801_DESCRIBE_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInsightRulesErrorBody
```

**Async**

```python
result = await async_client.insight_rule_api.with_raw_response.describe_insight_rules(
    XAmzTargetDescribeInsightRules.GRANITE_SERVICE_VERSION20100801_DESCRIBE_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInsightRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeInsightRulesOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_insight_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeInsightRulesErrorBody](amazon_cloudwatch/errors/describe_insight_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeInsightRulesErrorBody](amazon_cloudwatch/errors/describe_insight_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_insight_rules(x_amz_target: XAmzTargetDisableInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableInsightRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the specified Contributor Insights rules. When rules are disabled, they do not analyze log groups and do not incur costs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.insight_rule_api.with_raw_response.disable_insight_rules(
    XAmzTargetDisableInsightRules.GRANITE_SERVICE_VERSION20100801_DISABLE_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableInsightRulesErrorBody
```

**Async**

```python
result = await async_client.insight_rule_api.with_raw_response.disable_insight_rules(
    XAmzTargetDisableInsightRules.GRANITE_SERVICE_VERSION20100801_DISABLE_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableInsightRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableInsightRulesOrStr](amazon_cloudwatch/models/enums/x_amz_target_disable_insight_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DisableInsightRulesErrorBody](amazon_cloudwatch/errors/disable_insight_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableInsightRulesErrorBody](amazon_cloudwatch/errors/disable_insight_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_insight_rules(x_amz_target: XAmzTargetEnableInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableInsightRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the specified Contributor Insights rules. When rules are enabled, they immediately begin analyzing log data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.insight_rule_api.with_raw_response.enable_insight_rules(
    XAmzTargetEnableInsightRules.GRANITE_SERVICE_VERSION20100801_ENABLE_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableInsightRulesErrorBody
```

**Async**

```python
result = await async_client.insight_rule_api.with_raw_response.enable_insight_rules(
    XAmzTargetEnableInsightRules.GRANITE_SERVICE_VERSION20100801_ENABLE_INSIGHT_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableInsightRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableInsightRulesOrStr](amazon_cloudwatch/models/enums/x_amz_target_enable_insight_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [EnableInsightRulesErrorBody](amazon_cloudwatch/errors/enable_insight_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableInsightRulesErrorBody](amazon_cloudwatch/errors/enable_insight_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_insight_rule(x_amz_target: XAmzTargetPutInsightRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutInsightRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Contributor Insights rule. Rules evaluate log events in a CloudWatch Logs log group, enabling you to find contributor data for the log events in that log group. For more information, see Using Contributor Insights to Analyze High-Cardinality Data. If you create a rule, delete it, and then re-create it with the same name, historical data from the first time the rule was created might not be available.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.insight_rule_api.with_raw_response.put_insight_rule(
    XAmzTargetPutInsightRule.GRANITE_SERVICE_VERSION20100801_PUT_INSIGHT_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutInsightRuleErrorBody
```

**Async**

```python
result = await async_client.insight_rule_api.with_raw_response.put_insight_rule(
    XAmzTargetPutInsightRule.GRANITE_SERVICE_VERSION20100801_PUT_INSIGHT_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutInsightRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutInsightRuleOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_insight_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutInsightRuleErrorBody](amazon_cloudwatch/errors/put_insight_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutInsightRuleErrorBody](amazon_cloudwatch/errors/put_insight_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Integration

> Source: [Integration](amazon_cloudwatch/apis/integration.py)

<details>
<summary><code>def delete_integration(x_amz_target: XAmzTargetAmazonCloudWatchIntegrationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the integration between CloudWatch Logs and OpenSearch Service. If your integration has active vended logs dashboards, you must specify true for the force parameter, otherwise the operation will fail. If you delete the integration by setting force to true, all your vended logs dashboards powered by OpenSearch Service will be deleted and the data that was on them will no longer be accessible.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration.with_raw_response.delete_integration(
    XAmzTargetAmazonCloudWatchIntegrationApi.LOGS_20140328_DELETE_INTEGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationErrorBody
```

**Async**

```python
result = await async_client.integration.with_raw_response.delete_integration(
    XAmzTargetAmazonCloudWatchIntegrationApi.LOGS_20140328_DELETE_INTEGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchIntegrationApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_integration_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteIntegrationErrorBody](amazon_cloudwatch/errors/delete_integration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIntegrationErrorBody](amazon_cloudwatch/errors/delete_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integration(x_amz_target: XAmzTargetGetIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one integration between CloudWatch Logs and OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration.with_raw_response.get_integration(XAmzTargetGetIntegration.LOGS_20140328_GET_INTEGRATION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationErrorBody
```

**Async**

```python
result = await async_client.integration.with_raw_response.get_integration(
    XAmzTargetGetIntegration.LOGS_20140328_GET_INTEGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetIntegrationOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_integration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetIntegrationErrorBody](amazon_cloudwatch/errors/get_integration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetIntegrationErrorBody](amazon_cloudwatch/errors/get_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_integrations(x_amz_target: XAmzTargetListIntegrationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListIntegrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of integrations between CloudWatch Logs and other services in this account. Currently, only one integration can be created in an account, and this integration must be with OpenSearch Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration.with_raw_response.list_integrations(
    XAmzTargetListIntegrations.LOGS_20140328_LIST_INTEGRATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIntegrationsErrorBody
```

**Async**

```python
result = await async_client.integration.with_raw_response.list_integrations(
    XAmzTargetListIntegrations.LOGS_20140328_LIST_INTEGRATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIntegrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListIntegrationsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_integrations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListIntegrationsErrorBody](amazon_cloudwatch/errors/list_integrations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListIntegrationsErrorBody](amazon_cloudwatch/errors/list_integrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_integration(x_amz_target: XAmzTargetPutIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an integration between CloudWatch Logs and another service in this account. Currently, only integrations with OpenSearch Service are supported, and currently you can have only one integration in your account. Integrating with OpenSearch Service makes it possible for you to create curated vended logs dashboards, powered by OpenSearch Service analytics. For more information, see Vended log dashboards powered by Amazon OpenSearch Service. You can use this operation only to create a new integration. You can't modify an existing integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integration.with_raw_response.put_integration(XAmzTargetPutIntegration.LOGS_20140328_PUT_INTEGRATION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIntegrationErrorBody
```

**Async**

```python
result = await async_client.integration.with_raw_response.put_integration(
    XAmzTargetPutIntegration.LOGS_20140328_PUT_INTEGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutIntegrationOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_integration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutIntegrationErrorBody](amazon_cloudwatch/errors/put_integration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutIntegrationErrorBody](amazon_cloudwatch/errors/put_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LogAnomalyDetector

> Source: [LogAnomalyDetector](amazon_cloudwatch/apis/log_anomaly_detector.py)

<details>
<summary><code>def create_log_anomaly_detector(x_amz_target: XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLogAnomalyDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an anomaly detector that regularly scans one or more log groups and look for patterns and anomalies in the logs. An anomaly detector can help surface issues by automatically discovering anomalies in your log event traffic. An anomaly detector uses machine learning algorithms to scan log events and find patterns. A pattern is a shared text structure that recurs among your log fields. Patterns provide a useful tool for analyzing large sets of logs because a large number of log events can often be compressed into a few patterns. The anomaly detector uses pattern recognition to find anomalies, which are unusual log events. It uses the evaluationFrequency to compare current log events and patterns with trained baselines. Fields within a pattern are called tokens. Fields that vary within a pattern, such as a request ID or timestamp, are referred to as dynamic tokens and represented by . The following is an example of a pattern: [INFO] Request time: ms This pattern represents log events like [INFO] Request time: 327 ms and other similar log events that differ only by the number, in this csse 327. When the pattern is displayed, the different numbers are replaced by Any parts of log

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_anomaly_detector.with_raw_response.create_log_anomaly_detector(
    XAmzTargetAmazonCloudWatchLogAnomalyDetectorApi.LOGS_20140328_CREATE_LOG_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLogAnomalyDetectorErrorBody
```

**Async**

```python
result = await async_client.log_anomaly_detector.with_raw_response.create_log_anomaly_detector(
    XAmzTargetAmazonCloudWatchLogAnomalyDetectorApi.LOGS_20140328_CREATE_LOG_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLogAnomalyDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_log_anomaly_detector_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateLogAnomalyDetectorErrorBody](amazon_cloudwatch/errors/create_log_anomaly_detector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLogAnomalyDetectorErrorBody](amazon_cloudwatch/errors/create_log_anomaly_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_log_anomaly_detector(x_amz_target: XAmzTargetDeleteLogAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLogAnomalyDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified CloudWatch Logs anomaly detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_anomaly_detector.with_raw_response.delete_log_anomaly_detector(
    XAmzTargetDeleteLogAnomalyDetector.LOGS_20140328_DELETE_LOG_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogAnomalyDetectorErrorBody
```

**Async**

```python
result = await async_client.log_anomaly_detector.with_raw_response.delete_log_anomaly_detector(
    XAmzTargetDeleteLogAnomalyDetector.LOGS_20140328_DELETE_LOG_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogAnomalyDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLogAnomalyDetectorOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_log_anomaly_detector.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteLogAnomalyDetectorErrorBody](amazon_cloudwatch/errors/delete_log_anomaly_detector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLogAnomalyDetectorErrorBody](amazon_cloudwatch/errors/delete_log_anomaly_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_log_anomaly_detector(x_amz_target: XAmzTargetGetLogAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLogAnomalyDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the log anomaly detector that you specify. The KMS key ARN detected is valid.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_anomaly_detector.with_raw_response.get_log_anomaly_detector(
    XAmzTargetGetLogAnomalyDetector.LOGS_20140328_GET_LOG_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogAnomalyDetectorErrorBody
```

**Async**

```python
result = await async_client.log_anomaly_detector.with_raw_response.get_log_anomaly_detector(
    XAmzTargetGetLogAnomalyDetector.LOGS_20140328_GET_LOG_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogAnomalyDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLogAnomalyDetectorOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_log_anomaly_detector.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetLogAnomalyDetectorErrorBody](amazon_cloudwatch/errors/get_log_anomaly_detector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLogAnomalyDetectorErrorBody](amazon_cloudwatch/errors/get_log_anomaly_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_log_anomaly_detectors(x_amz_target: XAmzTargetListLogAnomalyDetectorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLogAnomalyDetectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of the log anomaly detectors in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_anomaly_detector.with_raw_response.list_log_anomaly_detectors(
    XAmzTargetListLogAnomalyDetectors.LOGS_20140328_LIST_LOG_ANOMALY_DETECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogAnomalyDetectorsErrorBody
```

**Async**

```python
result = await async_client.log_anomaly_detector.with_raw_response.list_log_anomaly_detectors(
    XAmzTargetListLogAnomalyDetectors.LOGS_20140328_LIST_LOG_ANOMALY_DETECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogAnomalyDetectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLogAnomalyDetectorsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_log_anomaly_detectors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListLogAnomalyDetectorsErrorBody](amazon_cloudwatch/errors/list_log_anomaly_detectors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLogAnomalyDetectorsErrorBody](amazon_cloudwatch/errors/list_log_anomaly_detectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_log_anomaly_detector(x_amz_target: XAmzTargetUpdateLogAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLogAnomalyDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing log anomaly detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_anomaly_detector.with_raw_response.update_log_anomaly_detector(
    XAmzTargetUpdateLogAnomalyDetector.LOGS_20140328_UPDATE_LOG_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLogAnomalyDetectorErrorBody
```

**Async**

```python
result = await async_client.log_anomaly_detector.with_raw_response.update_log_anomaly_detector(
    XAmzTargetUpdateLogAnomalyDetector.LOGS_20140328_UPDATE_LOG_ANOMALY_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLogAnomalyDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLogAnomalyDetectorOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_log_anomaly_detector.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateLogAnomalyDetectorErrorBody](amazon_cloudwatch/errors/update_log_anomaly_detector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLogAnomalyDetectorErrorBody](amazon_cloudwatch/errors/update_log_anomaly_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LogGroupApi

> Source: [LogGroupApi](amazon_cloudwatch/apis/log_group_api.py)

<details>
<summary><code>def create_log_group(x_amz_target: XAmzTargetAmazonCloudWatchLogGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLogGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a log group with the specified name. You can create up to 1,000,000 log groups per Region per account. You must use the following guidelines when naming a log group: Log group names must be unique within a Region for an Amazon Web Services account. Log group names can be between 1 and 512 characters long. Log group names consist of the following characters: a-z, A-Z, 0-9, '_' (underscore), '-' (hyphen), '/' (forward slash), '.' (period), and '#' (number sign) Log group names can't start with the string aws/ When you create a log group, by default the log events in the log group do not expire. To set a retention policy so that events expire and are deleted after a specified time, use PutRetentionPolicy. If you associate an KMS key with the log group, ingested data is encrypted using the KMS key. This association is stored as long as the data encrypted with the KMS key is still within CloudWatch Logs. This enables CloudWatch Logs to decrypt this data whenever it is requested. If you attempt to associate a KMS key with the log group but the KMS key does not exist or the KMS key is disabled, you receive an InvalidParameterException error. CloudWatch Logs supports only symmetric

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_group_api.with_raw_response.create_log_group(
    XAmzTargetAmazonCloudWatchLogGroupApi.LOGS_20140328_CREATE_LOG_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLogGroupErrorBody
```

**Async**

```python
result = await async_client.log_group_api.with_raw_response.create_log_group(
    XAmzTargetAmazonCloudWatchLogGroupApi.LOGS_20140328_CREATE_LOG_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLogGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchLogGroupApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_log_group_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateLogGroupErrorBody](amazon_cloudwatch/errors/create_log_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLogGroupErrorBody](amazon_cloudwatch/errors/create_log_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_log_group(x_amz_target: XAmzTargetDeleteLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLogGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified log group and permanently deletes all the archived log events associated with the log group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_group_api.with_raw_response.delete_log_group(
    XAmzTargetDeleteLogGroup.LOGS_20140328_DELETE_LOG_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogGroupErrorBody
```

**Async**

```python
result = await async_client.log_group_api.with_raw_response.delete_log_group(
    XAmzTargetDeleteLogGroup.LOGS_20140328_DELETE_LOG_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLogGroupOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_log_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteLogGroupErrorBody](amazon_cloudwatch/errors/delete_log_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLogGroupErrorBody](amazon_cloudwatch/errors/delete_log_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_log_groups(x_amz_target: XAmzTargetDescribeLogGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLogGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about log groups, including data sources that ingest into each log group. You can return all your log groups or filter the results by prefix. The results are ASCII-sorted by log group name. If an account-level retention policy applies to a log group, retentionInDays shows the retention period from that policy, and retentionPolicyName shows the name of the policy. CloudWatch Logs doesn't support IAM policies that control access to the DescribeLogGroups action by using the aws:ResourceTag/key-name condition key. Other CloudWatch Logs actions do support the use of the aws:ResourceTag/key-name condition key to control access. For more information about using tags to control access, see Controlling access to Amazon Web Services resources using tags. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view data from the linked source accounts. For more information, see CloudWatch cross-account observability.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_group_api.with_raw_response.describe_log_groups(
    XAmzTargetDescribeLogGroups.LOGS_20140328_DESCRIBE_LOG_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLogGroupsErrorBody
```

**Async**

```python
result = await async_client.log_group_api.with_raw_response.describe_log_groups(
    XAmzTargetDescribeLogGroups.LOGS_20140328_DESCRIBE_LOG_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLogGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLogGroupsOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_log_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeLogGroupsErrorBody](amazon_cloudwatch/errors/describe_log_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLogGroupsErrorBody](amazon_cloudwatch/errors/describe_log_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_log_groups(x_amz_target: XAmzTargetListLogGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLogGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of log groups in the Region in your account. If you are performing this action in a monitoring account, you can choose to also return log groups from source accounts that are linked to the monitoring account. For more information about using cross-account observability to set up monitoring accounts and source accounts, see CloudWatch cross-account observability. You can optionally filter the results by log group class, log group name pattern, field indexes, data sources, field index names, or log group tags. If you specify more than one filter type, the results include log groups that satisfy all filters. This operation is paginated. By default, your first use of this operation returns 50 results, and includes a token to use in a subsequent operation to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_group_api.with_raw_response.list_log_groups(XAmzTargetListLogGroups.LOGS_20140328_LIST_LOG_GROUPS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogGroupsErrorBody
```

**Async**

```python
result = await async_client.log_group_api.with_raw_response.list_log_groups(
    XAmzTargetListLogGroups.LOGS_20140328_LIST_LOG_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLogGroupsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_log_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListLogGroupsErrorBody](amazon_cloudwatch/errors/list_log_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLogGroupsErrorBody](amazon_cloudwatch/errors/list_log_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_log_groups_for_query(x_amz_target: XAmzTargetListLogGroupsForQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLogGroupsForQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the log groups that were analyzed during a single CloudWatch Logs Insights query. This can be useful for queries that use log group name prefixes or the filterIndex command, because the log groups are dynamically selected in these cases. For more information about field indexes, see Create field indexes to improve query performance and reduce costs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_group_api.with_raw_response.list_log_groups_for_query(
    XAmzTargetListLogGroupsForQuery.LOGS_20140328_LIST_LOG_GROUPS_FOR_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogGroupsForQueryErrorBody
```

**Async**

```python
result = await async_client.log_group_api.with_raw_response.list_log_groups_for_query(
    XAmzTargetListLogGroupsForQuery.LOGS_20140328_LIST_LOG_GROUPS_FOR_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogGroupsForQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLogGroupsForQueryOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_log_groups_for_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListLogGroupsForQueryErrorBody](amazon_cloudwatch/errors/list_log_groups_for_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLogGroupsForQueryErrorBody](amazon_cloudwatch/errors/list_log_groups_for_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_log_group(x_amz_target: XAmzTargetTagLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagLogGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The TagLogGroup operation is on the path to deprecation. We recommend that you use TagResource instead. Adds or updates the specified tags for the specified log group. To list the tags for a log group, use ListTagsForResource. To remove tags, use UntagResource. For more information about tags, see Tag Log Groups in Amazon CloudWatch Logs in the Amazon CloudWatch Logs User Guide. CloudWatch Logs doesn't support IAM policies that prevent users from assigning specified tags to log groups using the aws:Resource/key-name or aws:TagKeys condition keys. For more information about using tags to control access, see Controlling access to Amazon Web Services resources using tags.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_group_api.with_raw_response.tag_log_group(XAmzTargetTagLogGroup.LOGS_20140328_TAG_LOG_GROUP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagLogGroupErrorBody
```

**Async**

```python
result = await async_client.log_group_api.with_raw_response.tag_log_group(
    XAmzTargetTagLogGroup.LOGS_20140328_TAG_LOG_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagLogGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagLogGroupOrStr](amazon_cloudwatch/models/enums/x_amz_target_tag_log_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [TagLogGroupErrorBody](amazon_cloudwatch/errors/tag_log_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagLogGroupErrorBody](amazon_cloudwatch/errors/tag_log_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_log_group(x_amz_target: XAmzTargetUntagLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagLogGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The UntagLogGroup operation is on the path to deprecation. We recommend that you use UntagResource instead. Removes the specified tags from the specified log group. To list the tags for a log group, use ListTagsForResource. To add tags, use TagResource. When using IAM policies to control tag management for CloudWatch Logs log groups, the condition keys aws:Resource/key-name and aws:TagKeys cannot be used to restrict which tags users can assign.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_group_api.with_raw_response.untag_log_group(XAmzTargetUntagLogGroup.LOGS_20140328_UNTAG_LOG_GROUP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagLogGroupErrorBody
```

**Async**

```python
result = await async_client.log_group_api.with_raw_response.untag_log_group(
    XAmzTargetUntagLogGroup.LOGS_20140328_UNTAG_LOG_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagLogGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagLogGroupOrStr](amazon_cloudwatch/models/enums/x_amz_target_untag_log_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UntagLogGroupErrorBody](amazon_cloudwatch/errors/untag_log_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagLogGroupErrorBody](amazon_cloudwatch/errors/untag_log_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LogPatternApi

> Source: [LogPatternApi](amazon_cloudwatch/apis/log_pattern_api.py)

<details>
<summary><code>def create_log_pattern(x_amz_target: XAmzTargetAmazonCloudWatchLogPatternApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLogPatternErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an log pattern to a LogPatternSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_pattern_api.with_raw_response.create_log_pattern(
    XAmzTargetAmazonCloudWatchLogPatternApi.EC2_WINDOWS_BARLEY_SERVICE_CREATE_LOG_PATTERN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLogPatternErrorBody
```

**Async**

```python
result = await async_client.log_pattern_api.with_raw_response.create_log_pattern(
    XAmzTargetAmazonCloudWatchLogPatternApi.EC2_WINDOWS_BARLEY_SERVICE_CREATE_LOG_PATTERN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLogPatternErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchLogPatternApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_log_pattern_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateLogPatternErrorBody](amazon_cloudwatch/errors/create_log_pattern_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLogPatternErrorBody](amazon_cloudwatch/errors/create_log_pattern_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_log_pattern(x_amz_target: XAmzTargetDeleteLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLogPatternErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified log pattern from a LogPatternSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_pattern_api.with_raw_response.delete_log_pattern(
    XAmzTargetDeleteLogPattern.EC2_WINDOWS_BARLEY_SERVICE_DELETE_LOG_PATTERN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogPatternErrorBody
```

**Async**

```python
result = await async_client.log_pattern_api.with_raw_response.delete_log_pattern(
    XAmzTargetDeleteLogPattern.EC2_WINDOWS_BARLEY_SERVICE_DELETE_LOG_PATTERN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogPatternErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLogPatternOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_log_pattern.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteLogPatternErrorBody](amazon_cloudwatch/errors/delete_log_pattern_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLogPatternErrorBody](amazon_cloudwatch/errors/delete_log_pattern_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_log_pattern(x_amz_target: XAmzTargetDescribeLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLogPatternErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describe a specific log pattern from a LogPatternSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_pattern_api.with_raw_response.describe_log_pattern(
    XAmzTargetDescribeLogPattern.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_LOG_PATTERN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLogPatternErrorBody
```

**Async**

```python
result = await async_client.log_pattern_api.with_raw_response.describe_log_pattern(
    XAmzTargetDescribeLogPattern.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_LOG_PATTERN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLogPatternErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLogPatternOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_log_pattern.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeLogPatternErrorBody](amazon_cloudwatch/errors/describe_log_pattern_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLogPatternErrorBody](amazon_cloudwatch/errors/describe_log_pattern_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_log_patterns(x_amz_target: XAmzTargetListLogPatternsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLogPatternsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the log patterns in the specific log LogPatternSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_pattern_api.with_raw_response.list_log_patterns(
    XAmzTargetListLogPatterns.EC2_WINDOWS_BARLEY_SERVICE_LIST_LOG_PATTERNS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogPatternsErrorBody
```

**Async**

```python
result = await async_client.log_pattern_api.with_raw_response.list_log_patterns(
    XAmzTargetListLogPatterns.EC2_WINDOWS_BARLEY_SERVICE_LIST_LOG_PATTERNS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogPatternsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLogPatternsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_log_patterns.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListLogPatternsErrorBody](amazon_cloudwatch/errors/list_log_patterns_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLogPatternsErrorBody](amazon_cloudwatch/errors/list_log_patterns_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_log_pattern(x_amz_target: XAmzTargetUpdateLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLogPatternErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a log pattern to a LogPatternSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_pattern_api.with_raw_response.update_log_pattern(
    XAmzTargetUpdateLogPattern.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_LOG_PATTERN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLogPatternErrorBody
```

**Async**

```python
result = await async_client.log_pattern_api.with_raw_response.update_log_pattern(
    XAmzTargetUpdateLogPattern.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_LOG_PATTERN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLogPatternErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLogPatternOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_log_pattern.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateLogPatternErrorBody](amazon_cloudwatch/errors/update_log_pattern_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLogPatternErrorBody](amazon_cloudwatch/errors/update_log_pattern_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LogStreamApi

> Source: [LogStreamApi](amazon_cloudwatch/apis/log_stream_api.py)

<details>
<summary><code>def create_log_stream(x_amz_target: XAmzTargetAmazonCloudWatchLogStreamApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLogStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a log stream for the specified log group. A log stream is a sequence of log events that originate from a single source, such as an application instance or a resource that is being monitored. There is no limit on the number of log streams that you can create for a log group. There is a limit of 50 TPS on CreateLogStream operations, after which transactions are throttled. You must use the following guidelines when naming a log stream: Log stream names must be unique within the log group. Log stream names can be between 1 and 512 characters long. Don't use ':' (colon) or '*' (asterisk) characters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_stream_api.with_raw_response.create_log_stream(
    XAmzTargetAmazonCloudWatchLogStreamApi.LOGS_20140328_CREATE_LOG_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLogStreamErrorBody
```

**Async**

```python
result = await async_client.log_stream_api.with_raw_response.create_log_stream(
    XAmzTargetAmazonCloudWatchLogStreamApi.LOGS_20140328_CREATE_LOG_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLogStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchLogStreamApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_log_stream_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateLogStreamErrorBody](amazon_cloudwatch/errors/create_log_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLogStreamErrorBody](amazon_cloudwatch/errors/create_log_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_log_stream(x_amz_target: XAmzTargetDeleteLogStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLogStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified log stream and permanently deletes all the archived log events associated with the log stream.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_stream_api.with_raw_response.delete_log_stream(
    XAmzTargetDeleteLogStream.LOGS_20140328_DELETE_LOG_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogStreamErrorBody
```

**Async**

```python
result = await async_client.log_stream_api.with_raw_response.delete_log_stream(
    XAmzTargetDeleteLogStream.LOGS_20140328_DELETE_LOG_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLogStreamOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_log_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteLogStreamErrorBody](amazon_cloudwatch/errors/delete_log_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLogStreamErrorBody](amazon_cloudwatch/errors/delete_log_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_log_streams(x_amz_target: XAmzTargetDescribeLogStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLogStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the log streams for the specified log group. You can list all the log streams or filter the results by prefix. You can also control how the results are ordered. You can specify the log group to search by using either logGroupIdentifier or logGroupName. You must include one of these two parameters, but you can't include both. This operation has a limit of 25 transactions per second, after which transactions are throttled. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view data from the linked source accounts. For more information, see CloudWatch cross-account observability.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.log_stream_api.with_raw_response.describe_log_streams(
    XAmzTargetDescribeLogStreams.LOGS_20140328_DESCRIBE_LOG_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLogStreamsErrorBody
```

**Async**

```python
result = await async_client.log_stream_api.with_raw_response.describe_log_streams(
    XAmzTargetDescribeLogStreams.LOGS_20140328_DESCRIBE_LOG_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLogStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLogStreamsOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_log_streams.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeLogStreamsErrorBody](amazon_cloudwatch/errors/describe_log_streams_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLogStreamsErrorBody](amazon_cloudwatch/errors/describe_log_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LookupTableApi

> Source: [LookupTableApi](amazon_cloudwatch/apis/lookup_table_api.py)

<details>
<summary><code>def create_lookup_table(x_amz_target: XAmzTargetAmazonCloudWatchLookupTableApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLookupTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a lookup table by uploading CSV data or from CloudWatch Logs query results. You can use lookup tables to enrich log data in CloudWatch Logs queries with reference data such as user details, application names, or error descriptions. The table name must be unique within your account and Region. You must specify either tableBody or queryId, but not both. If you use tableBody, the CSV content must include a header row with column names, use UTF-8 encoding, and not exceed 10 MB.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lookup_table_api.with_raw_response.create_lookup_table(
    XAmzTargetAmazonCloudWatchLookupTableApi.LOGS_20140328_CREATE_LOOKUP_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLookupTableErrorBody
```

**Async**

```python
result = await async_client.lookup_table_api.with_raw_response.create_lookup_table(
    XAmzTargetAmazonCloudWatchLookupTableApi.LOGS_20140328_CREATE_LOOKUP_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLookupTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchLookupTableApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_lookup_table_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateLookupTableErrorBody](amazon_cloudwatch/errors/create_lookup_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLookupTableErrorBody](amazon_cloudwatch/errors/create_lookup_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_lookup_table(x_amz_target: XAmzTargetDeleteLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLookupTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a lookup table permanently. This operation cannot be undone. Queries that reference a deleted table will return an error. Before deleting a lookup table, review any saved queries or dashboards that may reference it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lookup_table_api.with_raw_response.delete_lookup_table(
    XAmzTargetDeleteLookupTable.LOGS_20140328_DELETE_LOOKUP_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLookupTableErrorBody
```

**Async**

```python
result = await async_client.lookup_table_api.with_raw_response.delete_lookup_table(
    XAmzTargetDeleteLookupTable.LOGS_20140328_DELETE_LOOKUP_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLookupTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLookupTableOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_lookup_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteLookupTableErrorBody](amazon_cloudwatch/errors/delete_lookup_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLookupTableErrorBody](amazon_cloudwatch/errors/delete_lookup_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_lookup_tables(x_amz_target: XAmzTargetDescribeLookupTablesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLookupTablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves metadata about lookup tables in your account. You can optionally filter the results by table name prefix. Results are sorted by table name in ascending order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lookup_table_api.with_raw_response.describe_lookup_tables(
    XAmzTargetDescribeLookupTables.LOGS_20140328_DESCRIBE_LOOKUP_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLookupTablesErrorBody
```

**Async**

```python
result = await async_client.lookup_table_api.with_raw_response.describe_lookup_tables(
    XAmzTargetDescribeLookupTables.LOGS_20140328_DESCRIBE_LOOKUP_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLookupTablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLookupTablesOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_lookup_tables.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeLookupTablesErrorBody](amazon_cloudwatch/errors/describe_lookup_tables_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLookupTablesErrorBody](amazon_cloudwatch/errors/describe_lookup_tables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lookup_table(x_amz_target: XAmzTargetGetLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLookupTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the full content of a lookup table, including the CSV data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lookup_table_api.with_raw_response.get_lookup_table(
    XAmzTargetGetLookupTable.LOGS_20140328_GET_LOOKUP_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLookupTableErrorBody
```

**Async**

```python
result = await async_client.lookup_table_api.with_raw_response.get_lookup_table(
    XAmzTargetGetLookupTable.LOGS_20140328_GET_LOOKUP_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLookupTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLookupTableOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_lookup_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetLookupTableErrorBody](amazon_cloudwatch/errors/get_lookup_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLookupTableErrorBody](amazon_cloudwatch/errors/get_lookup_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_lookup_table(x_amz_target: XAmzTargetUpdateLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLookupTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing lookup table by replacing all of its content with new CSV data or CloudWatch Logs query results. After the update completes, queries that use this table use the new data. This is a full replacement operation. All existing content is replaced. You must specify either tableBody or queryId, but not both.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lookup_table_api.with_raw_response.update_lookup_table(
    XAmzTargetUpdateLookupTable.LOGS_20140328_UPDATE_LOOKUP_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLookupTableErrorBody
```

**Async**

```python
result = await async_client.lookup_table_api.with_raw_response.update_lookup_table(
    XAmzTargetUpdateLookupTable.LOGS_20140328_UPDATE_LOOKUP_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLookupTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLookupTableOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_lookup_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateLookupTableErrorBody](amazon_cloudwatch/errors/update_lookup_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLookupTableErrorBody](amazon_cloudwatch/errors/update_lookup_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MetricFilterApi

> Source: [MetricFilterApi](amazon_cloudwatch/apis/metric_filter_api.py)

<details>
<summary><code>def delete_metric_filter(x_amz_target: XAmzTargetAmazonCloudWatchMetricFilterApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteMetricFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified metric filter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_filter_api.with_raw_response.delete_metric_filter(
    XAmzTargetAmazonCloudWatchMetricFilterApi.LOGS_20140328_DELETE_METRIC_FILTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMetricFilterErrorBody
```

**Async**

```python
result = await async_client.metric_filter_api.with_raw_response.delete_metric_filter(
    XAmzTargetAmazonCloudWatchMetricFilterApi.LOGS_20140328_DELETE_METRIC_FILTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMetricFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchMetricFilterApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_metric_filter_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteMetricFilterErrorBody](amazon_cloudwatch/errors/delete_metric_filter_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteMetricFilterErrorBody](amazon_cloudwatch/errors/delete_metric_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_metric_filters(x_amz_target: XAmzTargetDescribeMetricFiltersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMetricFiltersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the specified metric filters. You can list all of the metric filters or filter the results by log name, prefix, metric name, or metric namespace. The results are ASCII-sorted by filter name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_filter_api.with_raw_response.describe_metric_filters(
    XAmzTargetDescribeMetricFilters.LOGS_20140328_DESCRIBE_METRIC_FILTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetricFiltersErrorBody
```

**Async**

```python
result = await async_client.metric_filter_api.with_raw_response.describe_metric_filters(
    XAmzTargetDescribeMetricFilters.LOGS_20140328_DESCRIBE_METRIC_FILTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetricFiltersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMetricFiltersOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_metric_filters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeMetricFiltersErrorBody](amazon_cloudwatch/errors/describe_metric_filters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMetricFiltersErrorBody](amazon_cloudwatch/errors/describe_metric_filters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_metric_filter(x_amz_target: XAmzTargetPutMetricFilterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutMetricFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a metric filter and associates it with the specified log group. With metric filters, you can configure rules to extract metric data from log events ingested through PutLogEvents. The maximum number of metric filters that can be associated with a log group is 100. Using regular expressions in filter patterns is supported. For these filters, there is a quota of two regular expression patterns within a single filter pattern. There is also a quota of five regular expression patterns per log group. For more information about using regular expressions in filter patterns, see Filter pattern syntax for metric filters, subscription filters, filter log events, and Live Tail. When you create a metric filter, you can also optionally assign a unit and dimensions to the metric that is created. Metrics extracted from log events are charged as custom metrics. To prevent unexpected high charges, do not specify high-cardinality fields such as IPAddress or requestID as dimensions. Each different value found for a dimension is treated as a separate metric and accrues charges as a separate custom metric. CloudWatch Logs might disable a metric filter if it generates 1,000 different na

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_filter_api.with_raw_response.put_metric_filter(
    XAmzTargetPutMetricFilter.LOGS_20140328_PUT_METRIC_FILTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricFilterErrorBody
```

**Async**

```python
result = await async_client.metric_filter_api.with_raw_response.put_metric_filter(
    XAmzTargetPutMetricFilter.LOGS_20140328_PUT_METRIC_FILTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutMetricFilterOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_metric_filter.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutMetricFilterErrorBody](amazon_cloudwatch/errors/put_metric_filter_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutMetricFilterErrorBody](amazon_cloudwatch/errors/put_metric_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_metric_filter(x_amz_target: XAmzTargetTestMetricFilterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestMetricFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tests the filter pattern of a metric filter against a sample of log event messages. You can use this operation to validate the correctness of a metric filter pattern.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_filter_api.with_raw_response.test_metric_filter(
    XAmzTargetTestMetricFilter.LOGS_20140328_TEST_METRIC_FILTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestMetricFilterErrorBody
```

**Async**

```python
result = await async_client.metric_filter_api.with_raw_response.test_metric_filter(
    XAmzTargetTestMetricFilter.LOGS_20140328_TEST_METRIC_FILTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestMetricFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTestMetricFilterOrStr](amazon_cloudwatch/models/enums/x_amz_target_test_metric_filter.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [TestMetricFilterErrorBody](amazon_cloudwatch/errors/test_metric_filter_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestMetricFilterErrorBody](amazon_cloudwatch/errors/test_metric_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MetricStream

> Source: [MetricStream](amazon_cloudwatch/apis/metric_stream.py)

<details>
<summary><code>def delete_metric_stream(x_amz_target: XAmzTargetAmazonCloudWatchMetricStreamApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteMetricStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes the metric stream that you specify.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_stream.with_raw_response.delete_metric_stream(
    XAmzTargetAmazonCloudWatchMetricStreamApi.GRANITE_SERVICE_VERSION20100801_DELETE_METRIC_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMetricStreamErrorBody
```

**Async**

```python
result = await async_client.metric_stream.with_raw_response.delete_metric_stream(
    XAmzTargetAmazonCloudWatchMetricStreamApi.GRANITE_SERVICE_VERSION20100801_DELETE_METRIC_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMetricStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchMetricStreamApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_metric_stream_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteMetricStreamErrorBody](amazon_cloudwatch/errors/delete_metric_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteMetricStreamErrorBody](amazon_cloudwatch/errors/delete_metric_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_metric_stream(x_amz_target: XAmzTargetGetMetricStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetMetricStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the metric stream that you specify.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_stream.with_raw_response.get_metric_stream(
    XAmzTargetGetMetricStream.GRANITE_SERVICE_VERSION20100801_GET_METRIC_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetricStreamErrorBody
```

**Async**

```python
result = await async_client.metric_stream.with_raw_response.get_metric_stream(
    XAmzTargetGetMetricStream.GRANITE_SERVICE_VERSION20100801_GET_METRIC_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetricStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetMetricStreamOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_metric_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetMetricStreamErrorBody](amazon_cloudwatch/errors/get_metric_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetMetricStreamErrorBody](amazon_cloudwatch/errors/get_metric_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_metric_streams(x_amz_target: XAmzTargetListMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListMetricStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of metric streams in this account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_stream.with_raw_response.list_metric_streams(
    XAmzTargetListMetricStreams.GRANITE_SERVICE_VERSION20100801_LIST_METRIC_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMetricStreamsErrorBody
```

**Async**

```python
result = await async_client.metric_stream.with_raw_response.list_metric_streams(
    XAmzTargetListMetricStreams.GRANITE_SERVICE_VERSION20100801_LIST_METRIC_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMetricStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListMetricStreamsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_metric_streams.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListMetricStreamsErrorBody](amazon_cloudwatch/errors/list_metric_streams_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListMetricStreamsErrorBody](amazon_cloudwatch/errors/list_metric_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_metric_stream(x_amz_target: XAmzTargetPutMetricStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutMetricStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a metric stream. Metric streams can automatically stream CloudWatch metrics to Amazon Web Services destinations, including Amazon S3, and to many third-party solutions. For more information, see Using Metric Streams. To create a metric stream, you must be signed in to an account that has the iam:PassRole permission and either the CloudWatchFullAccess policy or the cloudwatch:PutMetricStream permission. When you create or update a metric stream, you choose one of the following: Stream metrics from all metric namespaces in the account. Stream metrics from all metric namespaces in the account, except for the namespaces that you list in ExcludeFilters. Stream metrics from only the metric namespaces that you list in IncludeFilters. By default, a metric stream always sends the MAX, MIN, SUM, and SAMPLECOUNT statistics for each metric that is streamed. You can use the StatisticsConfigurations parameter to have the metric stream send additional statistics in the stream. Streaming additional statistics incurs additional costs. For more information, see Amazon CloudWatch Pricing. When you use PutMetricStream to create a new metric stream, the stream is created in the runni

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_stream.with_raw_response.put_metric_stream(
    XAmzTargetPutMetricStream.GRANITE_SERVICE_VERSION20100801_PUT_METRIC_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricStreamErrorBody
```

**Async**

```python
result = await async_client.metric_stream.with_raw_response.put_metric_stream(
    XAmzTargetPutMetricStream.GRANITE_SERVICE_VERSION20100801_PUT_METRIC_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutMetricStreamOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_metric_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutMetricStreamErrorBody](amazon_cloudwatch/errors/put_metric_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutMetricStreamErrorBody](amazon_cloudwatch/errors/put_metric_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_metric_streams(x_amz_target: XAmzTargetStartMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartMetricStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the streaming of metrics for one or more of your metric streams.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_stream.with_raw_response.start_metric_streams(
    XAmzTargetStartMetricStreams.GRANITE_SERVICE_VERSION20100801_START_METRIC_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetricStreamsErrorBody
```

**Async**

```python
result = await async_client.metric_stream.with_raw_response.start_metric_streams(
    XAmzTargetStartMetricStreams.GRANITE_SERVICE_VERSION20100801_START_METRIC_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetricStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartMetricStreamsOrStr](amazon_cloudwatch/models/enums/x_amz_target_start_metric_streams.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [StartMetricStreamsErrorBody](amazon_cloudwatch/errors/start_metric_streams_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartMetricStreamsErrorBody](amazon_cloudwatch/errors/start_metric_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_metric_streams(x_amz_target: XAmzTargetStopMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopMetricStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the streaming of metrics for one or more of your metric streams.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_stream.with_raw_response.stop_metric_streams(
    XAmzTargetStopMetricStreams.GRANITE_SERVICE_VERSION20100801_STOP_METRIC_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopMetricStreamsErrorBody
```

**Async**

```python
result = await async_client.metric_stream.with_raw_response.stop_metric_streams(
    XAmzTargetStopMetricStreams.GRANITE_SERVICE_VERSION20100801_STOP_METRIC_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopMetricStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopMetricStreamsOrStr](amazon_cloudwatch/models/enums/x_amz_target_stop_metric_streams.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [StopMetricStreamsErrorBody](amazon_cloudwatch/errors/stop_metric_streams_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopMetricStreamsErrorBody](amazon_cloudwatch/errors/stop_metric_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Metrics

> Source: [Metrics](amazon_cloudwatch/apis/metrics.py)

<details>
<summary><code>def batch_create_rum_metric_definitions(app_monitor_name: str, *, body: RummetricsMetricsRequest | RummetricsMetricsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchCreateRumMetricDefinitionsResponse, BatchCreateRumMetricDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Specifies the extended metrics and custom metrics that you want a CloudWatch RUM app monitor to send to a destination. Valid destinations include CloudWatch and Evidently. By default, RUM app monitors send some metrics to CloudWatch. These default metrics are listed in CloudWatch metrics that you can collect with CloudWatch RUM. In addition to these default metrics, you can choose to send extended metrics, custom metrics, or both. Extended metrics let you send metrics with additional dimensions that aren't included in the default metrics. You can also send extended metrics to both Evidently and CloudWatch. The valid dimension names for the additional dimensions for extended metrics are BrowserName, CountryCode, DeviceType, FileType, OSName, and PageId. For more information, see Extended metrics that you can send to CloudWatch and CloudWatch Evidently. Custom metrics are metrics that you define. You can send custom metrics to CloudWatch. CloudWatch Evidently, or both. With custom metrics, you can use any metric name and namespace. To derive the metrics, you can use any custom events, built-in events, custom attributes, or default attributes. You can't send custom metrics to the AWS/

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metrics.with_raw_response.batch_create_rum_metric_definitions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchCreateRumMetricDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCreateRumMetricDefinitionsErrorBody
```

**Async**

```python
result = await async_client.metrics.with_raw_response.batch_create_rum_metric_definitions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchCreateRumMetricDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCreateRumMetricDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_monitor_name</code> | <code>str</code> | The name of the CloudWatch RUM app monitor that is to send the metrics. |
| <code>body</code> | <code>[RummetricsMetricsRequest](amazon_cloudwatch/models/rummetrics_metrics_request.py) \| [RummetricsMetricsRequestDict](amazon_cloudwatch/models/rummetrics_metrics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[BatchCreateRumMetricDefinitionsResponse](amazon_cloudwatch/models/batch_create_rum_metric_definitions_response.py), [BatchCreateRumMetricDefinitionsErrorBody](amazon_cloudwatch/errors/batch_create_rum_metric_definitions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchCreateRumMetricDefinitionsResponse](amazon_cloudwatch/models/batch_create_rum_metric_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchCreateRumMetricDefinitionsErrorBody](amazon_cloudwatch/errors/batch_create_rum_metric_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 402 | <code>[RumServiceQuotaExceededException](amazon_cloudwatch/models/rum_service_quota_exceeded_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_rum_metric_definitions(app_monitor_name: str, destination: str, metric_definition_ids: list[str], *, destination_arn: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchDeleteRumMetricDefinitionsResponse, BatchDeleteRumMetricDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified metrics from being sent to an extended metrics destination. If some metric definition IDs specified in a BatchDeleteRumMetricDefinitions operations are not valid, those metric definitions fail and return errors, but all valid metric definition IDs in the same operation are still deleted. The maximum number of metric definitions that you can specify in one BatchDeleteRumMetricDefinitions operation is 200.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metrics.with_raw_response.batch_delete_rum_metric_definitions(
    "some example string", "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteRumMetricDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteRumMetricDefinitionsErrorBody
```

**Async**

```python
result = await async_client.metrics.with_raw_response.batch_delete_rum_metric_definitions(
    "some example string", "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteRumMetricDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteRumMetricDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_monitor_name</code> | <code>str</code> | The name of the CloudWatch RUM app monitor that is sending these metrics. |
| <code>destination</code> | <code>str</code> | Defines the destination where you want to stop sending the specified metrics. Valid values are CloudWatch and Evidently. If you specify Evidently, you must also specify the ARN of the CloudWatchEvidently experiment that is to be the destination and an IAM role that has permission to write to the experiment. |
| <code>metric_definition_ids</code> | <code>list&#91;str&#93;</code> | An array of structures which define the metrics that you want to stop sending. |
| <code>destination_arn</code> | <code>str \| None</code> | This parameter is required if Destination is Evidently. If Destination is CloudWatch, do not use this parameter. This parameter specifies the ARN of the Evidently experiment that was receiving the metrics that are being deleted.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[BatchDeleteRumMetricDefinitionsResponse](amazon_cloudwatch/models/batch_delete_rum_metric_definitions_response.py), [BatchDeleteRumMetricDefinitionsErrorBody](amazon_cloudwatch/errors/batch_delete_rum_metric_definitions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchDeleteRumMetricDefinitionsResponse](amazon_cloudwatch/models/batch_delete_rum_metric_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchDeleteRumMetricDefinitionsErrorBody](amazon_cloudwatch/errors/batch_delete_rum_metric_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_rum_metric_definitions(app_monitor_name: str, destination: str, *, destination_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetRumMetricDefinitionsResponse, BatchGetRumMetricDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the list of metrics and dimensions that a RUM app monitor is sending to a single destination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metrics.with_raw_response.batch_get_rum_metric_definitions("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetRumMetricDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetRumMetricDefinitionsErrorBody
```

**Async**

```python
result = await async_client.metrics.with_raw_response.batch_get_rum_metric_definitions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetRumMetricDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetRumMetricDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_monitor_name</code> | <code>str</code> | The name of the CloudWatch RUM app monitor that is sending the metrics. |
| <code>destination</code> | <code>str</code> | The type of destination that you want to view metrics for. Valid values are CloudWatch and Evidently. |
| <code>destination_arn</code> | <code>str \| None</code> | This parameter is required if Destination is Evidently. If Destination is CloudWatch, do not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to the destination.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. The default is 50. The maximum that you can specify is 100. To retrieve the remaining results, make another call with the returned NextToken value.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Use the token returned by the previous operation to request the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[BatchGetRumMetricDefinitionsResponse](amazon_cloudwatch/models/batch_get_rum_metric_definitions_response.py), [BatchGetRumMetricDefinitionsErrorBody](amazon_cloudwatch/errors/batch_get_rum_metric_definitions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetRumMetricDefinitionsResponse](amazon_cloudwatch/models/batch_get_rum_metric_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetRumMetricDefinitionsErrorBody](amazon_cloudwatch/errors/batch_get_rum_metric_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_metric_data2(x_amz_target: XAmzTargetGetMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetMetricData2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can use the GetMetricData API to retrieve CloudWatch metric values. The operation can also include a CloudWatch Metrics Insights query, and one or more metric math functions. A GetMetricData operation that does not include a query can retrieve as many as 500 different metrics in a single request, with a total of as many as 100,800 data points. You can also optionally perform metric math expressions on the values of the returned statistics, to create new time series that represent new insights into your data. For example, using Lambda metrics, you could divide the Errors metric by the Invocations metric to get an error rate time series. For more information about metric math expressions, see Metric Math Syntax and Functions in the Amazon CloudWatch User Guide. If you include a Metrics Insights query, each GetMetricData operation can include only one query. But the same GetMetricData operation can also retrieve other metrics. Metrics Insights queries can query the most recent two weeks of metric data. For alarm condition evaluations, Metrics Insights queries can query only the most recent three hours of metric data. For more information about Metrics Insights, see Query your metr

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metrics.with_raw_response.get_metric_data2(
    XAmzTargetGetMetricData.GRANITE_SERVICE_VERSION20100801_GET_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetricData2ErrorBody
```

**Async**

```python
result = await async_client.metrics.with_raw_response.get_metric_data2(
    XAmzTargetGetMetricData.GRANITE_SERVICE_VERSION20100801_GET_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetricData2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetMetricDataOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetMetricData2ErrorBody](amazon_cloudwatch/errors/get_metric_data2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetMetricData2ErrorBody](amazon_cloudwatch/errors/get_metric_data2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_metric_statistics2(x_amz_target: XAmzTargetGetMetricStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetMetricStatistics2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets statistics for the specified metric. The maximum number of data points returned from a single call is 1,440. If you request more than 1,440 data points, CloudWatch returns an error. To reduce the number of data points, you can narrow the specified time range and make multiple requests across adjacent time ranges, or you can increase the specified period. Data points are not returned in chronological order. CloudWatch aggregates data points based on the length of the period that you specify. For example, if you request statistics with a one-hour period, CloudWatch aggregates all data points with time stamps that fall within each one-hour period. Therefore, the number of values aggregated by CloudWatch is larger than the number of data points returned. CloudWatch needs raw data points to calculate percentile statistics. If you publish data using a statistic set instead, you can only retrieve percentile statistics for this data if one of the following conditions is true: The SampleCount value of the statistic set is 1. The Min and the Max values of the statistic set are equal. Percentile statistics are not available for metrics when any of the metric values are negative numbers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metrics.with_raw_response.get_metric_statistics2(
    XAmzTargetGetMetricStatistics.GRANITE_SERVICE_VERSION20100801_GET_METRIC_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetricStatistics2ErrorBody
```

**Async**

```python
result = await async_client.metrics.with_raw_response.get_metric_statistics2(
    XAmzTargetGetMetricStatistics.GRANITE_SERVICE_VERSION20100801_GET_METRIC_STATISTICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetricStatistics2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetMetricStatisticsOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_metric_statistics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetMetricStatistics2ErrorBody](amazon_cloudwatch/errors/get_metric_statistics2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetMetricStatistics2ErrorBody](amazon_cloudwatch/errors/get_metric_statistics2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_metrics(x_amz_target: XAmzTargetAmazonCloudWatchMetricsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListMetricsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the specified metrics. You can use the returned metrics with GetMetricData or GetMetricStatistics to get statistical data. Up to 500 results are returned for any one call. To retrieve additional results, use the returned token with subsequent calls. After you create a metric, allow up to 15 minutes for the metric to appear. To see metric statistics sooner, use GetMetricData or GetMetricStatistics. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view metrics from the linked source accounts. For more information, see CloudWatch cross-account observability. ListMetrics doesn't return information about metrics if those metrics haven't reported data in the past two weeks. To retrieve those metrics, use GetMetricData or GetMetricStatistics.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metrics.with_raw_response.list_metrics(
    XAmzTargetAmazonCloudWatchMetricsApi.GRANITE_SERVICE_VERSION20100801_LIST_METRICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMetricsErrorBody
```

**Async**

```python
result = await async_client.metrics.with_raw_response.list_metrics(
    XAmzTargetAmazonCloudWatchMetricsApi.GRANITE_SERVICE_VERSION20100801_LIST_METRICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMetricsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchMetricsApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_metrics_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListMetricsErrorBody](amazon_cloudwatch/errors/list_metrics_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListMetricsErrorBody](amazon_cloudwatch/errors/list_metrics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_metric_data2(x_amz_target: XAmzTargetPutMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutMetricData2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Publishes metric data to Amazon CloudWatch. CloudWatch associates the data with the specified metric. If the specified metric does not exist, CloudWatch creates the metric. When CloudWatch creates a metric, it can take up to fifteen minutes for the metric to appear in calls to ListMetrics. You can publish metrics with associated entity data (so that related telemetry can be found and viewed together), or publish metric data by itself. To send entity data with your metrics, use the EntityMetricData parameter. To send metrics without entity data, use the MetricData parameter. The EntityMetricData structure includes MetricData structures for the metric data. You can publish either individual values in the Value field, or arrays of values and the number of times each value occurred during the period by using the Values and Counts fields in the MetricData structure. Using the Values and Counts method enables you to publish up to 150 values per metric with one PutMetricData request, and supports retrieving percentile statistics on this data. Each PutMetricData request is limited to 1 MB in size for HTTP POST requests. You can send a payload compressed by gzip. Each request is also limite

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metrics.with_raw_response.put_metric_data2(
    XAmzTargetPutMetricData.GRANITE_SERVICE_VERSION20100801_PUT_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricData2ErrorBody
```

**Async**

```python
result = await async_client.metrics.with_raw_response.put_metric_data2(
    XAmzTargetPutMetricData.GRANITE_SERVICE_VERSION20100801_PUT_METRIC_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetricData2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutMetricDataOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_metric_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutMetricData2ErrorBody](amazon_cloudwatch/errors/put_metric_data2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutMetricData2ErrorBody](amazon_cloudwatch/errors/put_metric_data2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_rum_metric_definition(app_monitor_name: str, *, body: RummetricsMetricsRequestUpdateRumMetricDefinition | RummetricsMetricsRequestUpdateRumMetricDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateRumMetricDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies one existing metric definition for CloudWatch RUM extended metrics. For more information about extended metrics, see BatchCreateRumMetricsDefinitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metrics.with_raw_response.update_rum_metric_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRumMetricDefinitionErrorBody
```

**Async**

```python
result = await async_client.metrics.with_raw_response.update_rum_metric_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRumMetricDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_monitor_name</code> | <code>str</code> | The name of the CloudWatch RUM app monitor that sends these metrics. |
| <code>body</code> | <code>[RummetricsMetricsRequestUpdateRumMetricDefinition](amazon_cloudwatch/models/rummetrics_metrics_request_update_rum_metric_definition.py) \| [RummetricsMetricsRequestUpdateRumMetricDefinitionDict](amazon_cloudwatch/models/rummetrics_metrics_request_update_rum_metric_definition.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateRumMetricDefinitionErrorBody](amazon_cloudwatch/errors/update_rum_metric_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRumMetricDefinitionErrorBody](amazon_cloudwatch/errors/update_rum_metric_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 402 | <code>[RumServiceQuotaExceededException](amazon_cloudwatch/models/rum_service_quota_exceeded_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Metricsdestination

> Source: [Metricsdestination](amazon_cloudwatch/apis/metricsdestination.py)

<details>
<summary><code>def delete_rum_metrics_destination(app_monitor_name: str, destination: str, *, destination_arn: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteRumMetricsDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a destination for CloudWatch RUM extended metrics, so that the specified app monitor stops sending extended metrics to that destination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metricsdestination.with_raw_response.delete_rum_metrics_destination(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRumMetricsDestinationErrorBody
```

**Async**

```python
result = await async_client.metricsdestination.with_raw_response.delete_rum_metrics_destination(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRumMetricsDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_monitor_name</code> | <code>str</code> | The name of the app monitor that is sending metrics to the destination that you want to delete. |
| <code>destination</code> | <code>str</code> | The type of destination to delete. Valid values are CloudWatch and Evidently. |
| <code>destination_arn</code> | <code>str \| None</code> | This parameter is required if Destination is Evidently. If Destination is CloudWatch, do not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to the destination to delete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteRumMetricsDestinationErrorBody](amazon_cloudwatch/errors/delete_rum_metrics_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRumMetricsDestinationErrorBody](amazon_cloudwatch/errors/delete_rum_metrics_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rum_metrics_destinations(app_monitor_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRumMetricsDestinationsResponse, ListRumMetricsDestinationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of destinations that you have created to receive RUM extended metrics, for the specified app monitor. For more information about extended metrics, see AddRumMetrics.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metricsdestination.with_raw_response.list_rum_metrics_destinations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRumMetricsDestinationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRumMetricsDestinationsErrorBody
```

**Async**

```python
result = await async_client.metricsdestination.with_raw_response.list_rum_metrics_destinations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRumMetricsDestinationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRumMetricsDestinationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_monitor_name</code> | <code>str</code> | The name of the app monitor associated with the destinations that you want to retrieve. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. The default is 50. The maximum that you can specify is 100. To retrieve the remaining results, make another call with the returned NextToken value.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Use the token returned by the previous operation to request the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListRumMetricsDestinationsResponse](amazon_cloudwatch/models/list_rum_metrics_destinations_response.py), [ListRumMetricsDestinationsErrorBody](amazon_cloudwatch/errors/list_rum_metrics_destinations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRumMetricsDestinationsResponse](amazon_cloudwatch/models/list_rum_metrics_destinations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRumMetricsDestinationsErrorBody](amazon_cloudwatch/errors/list_rum_metrics_destinations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_rum_metrics_destination(app_monitor_name: str, *, body: RummetricsMetricsdestinationRequest | RummetricsMetricsdestinationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PutRumMetricsDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a destination to receive extended metrics from CloudWatch RUM. You can send extended metrics to CloudWatch or to a CloudWatch Evidently experiment. For more information about extended metrics, see BatchCreateRumMetricDefinitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metricsdestination.with_raw_response.put_rum_metrics_destination("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRumMetricsDestinationErrorBody
```

**Async**

```python
result = await async_client.metricsdestination.with_raw_response.put_rum_metrics_destination("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRumMetricsDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_monitor_name</code> | <code>str</code> | The name of the CloudWatch RUM app monitor that will send the metrics. |
| <code>body</code> | <code>[RummetricsMetricsdestinationRequest](amazon_cloudwatch/models/rummetrics_metricsdestination_request.py) \| [RummetricsMetricsdestinationRequestDict](amazon_cloudwatch/models/rummetrics_metricsdestination_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [PutRumMetricsDestinationErrorBody](amazon_cloudwatch/errors/put_rum_metrics_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PutRumMetricsDestinationErrorBody](amazon_cloudwatch/errors/put_rum_metrics_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Monitors

> Source: [Monitors](amazon_cloudwatch/apis/monitors.py)

<details>
<summary><code>def create_monitor(*, body: V20210603MonitorsRequest | V20210603MonitorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMonitorOutput, CreateMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a monitor in Amazon CloudWatch Internet Monitor. A monitor is built based on information from the application resources that you add: VPCs, Network Load Balancers (NLBs), Amazon CloudFront distributions, and Amazon WorkSpaces directories. Internet Monitor then publishes internet measurements from Amazon Web Services that are specific to the city-networks. That is, the locations and ASNs (typically internet service providers or ISPs), where clients access your application. For more information, see Using Amazon CloudWatch Internet Monitor in the Amazon CloudWatch User Guide. When you create a monitor, you choose the percentage of traffic that you want to monitor. You can also set a maximum limit for the number of city-networks where client traffic is monitored, that caps the total traffic that Internet Monitor monitors. A city-network maximum is the limit of city-networks, but you only pay for the number of city-networks that are actually monitored. You can update your monitor at any time to change the percentage of traffic to monitor or the city-networks maximum. For more information, see Choosing a city-network maximum value in the Amazon CloudWatch User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitors.with_raw_response.create_monitor()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMonitorOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMonitorErrorBody
```

**Async**

```python
result = await async_client.monitors.with_raw_response.create_monitor()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMonitorOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V20210603MonitorsRequest](amazon_cloudwatch/models/v20210603_monitors_request.py) \| [V20210603MonitorsRequestDict](amazon_cloudwatch/models/v20210603_monitors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[CreateMonitorOutput](amazon_cloudwatch/models/create_monitor_output.py), [CreateMonitorErrorBody](amazon_cloudwatch/errors/create_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMonitorOutput](amazon_cloudwatch/models/create_monitor_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMonitorErrorBody](amazon_cloudwatch/errors/create_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 409 | <code>[InternetmonitorConflictException](amazon_cloudwatch/models/internetmonitor_conflict_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_monitor(monitor_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a monitor in Amazon CloudWatch Internet Monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitors.with_raw_response.delete_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMonitorErrorBody
```

**Async**

```python
result = await async_client.monitors.with_raw_response.delete_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteMonitorErrorBody](amazon_cloudwatch/errors/delete_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMonitorErrorBody](amazon_cloudwatch/errors/delete_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_monitor(monitor_name: str, *, linked_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMonitorOutput, GetMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a monitor in Amazon CloudWatch Internet Monitor based on a monitor name. The information returned includes the Amazon Resource Name (ARN), create time, modified time, resources included in the monitor, and status information.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitors.with_raw_response.get_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMonitorOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMonitorErrorBody
```

**Async**

```python
result = await async_client.monitors.with_raw_response.get_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMonitorOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor. |
| <code>linked_account_id</code> | <code>str \| None</code> | The account ID for an account that you've set up cross-account sharing for in Amazon CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more information, see Internet Monitor cross-account observability in the Amazon CloudWatch Internet Monitor User Guide.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetMonitorOutput](amazon_cloudwatch/models/get_monitor_output.py), [GetMonitorErrorBody](amazon_cloudwatch/errors/get_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMonitorOutput](amazon_cloudwatch/models/get_monitor_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMonitorErrorBody](amazon_cloudwatch/errors/get_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_monitors(*, next_token: str | None = None, max_results: int | None = None, monitor_status: str | None = None, include_linked_accounts: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMonitorsOutput, ListMonitorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of your monitors for Amazon CloudWatch Internet Monitor and their statuses, along with the Amazon Resource Name (ARN) and name of each monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitors.with_raw_response.list_monitors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMonitorsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMonitorsErrorBody
```

**Async**

```python
result = await async_client.monitors.with_raw_response.list_monitors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMonitorsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMonitorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. You receive this token from a previous call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The number of monitor objects that you want to return with this call.<br>**Default**: <code>None</code> |
| <code>monitor_status</code> | <code>str \| None</code> | The status of a monitor. This includes the status of the data processing for the monitor and the status of the monitor itself. For information about the statuses for a monitor, see Monitor.<br>**Default**: <code>None</code> |
| <code>include_linked_accounts</code> | <code>bool \| None</code> | A boolean option that you can set to TRUE to include monitors for linked accounts in a list of monitors, when you've set up cross-account sharing in Amazon CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more information, see Internet Monitor cross-account observability in the Amazon CloudWatch Internet Monitor User Guide.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListMonitorsOutput](amazon_cloudwatch/models/list_monitors_output.py), [ListMonitorsErrorBody](amazon_cloudwatch/errors/list_monitors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMonitorsOutput](amazon_cloudwatch/models/list_monitors_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMonitorsErrorBody](amazon_cloudwatch/errors/list_monitors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_monitor(monitor_name: str, *, body: V20210603MonitorsRequestUpdateMonitor | V20210603MonitorsRequestUpdateMonitorDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateMonitorOutput, UpdateMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a monitor. You can update a monitor to change the percentage of traffic to monitor or the maximum number of city-networks (locations and ASNs), to add or remove resources, or to change the status of the monitor. Note that you can't change the name of a monitor. The city-network maximum that you choose is the limit, but you only pay for the number of city-networks that are actually monitored. For more information, see Choosing a city-network maximum value in the Amazon CloudWatch User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitors.with_raw_response.update_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMonitorOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMonitorErrorBody
```

**Async**

```python
result = await async_client.monitors.with_raw_response.update_monitor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMonitorOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor. |
| <code>body</code> | <code>[V20210603MonitorsRequestUpdateMonitor](amazon_cloudwatch/models/v20210603_monitors_request_update_monitor.py) \| [V20210603MonitorsRequestUpdateMonitorDict](amazon_cloudwatch/models/v20210603_monitors_request_update_monitor.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[UpdateMonitorOutput](amazon_cloudwatch/models/update_monitor_output.py), [UpdateMonitorErrorBody](amazon_cloudwatch/errors/update_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateMonitorOutput](amazon_cloudwatch/models/update_monitor_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMonitorErrorBody](amazon_cloudwatch/errors/update_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 404 | <code>[InternetmonitorResourceNotFoundException](amazon_cloudwatch/models/internetmonitor_resource_not_found_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## OTelEnrichment

> Source: [OTelEnrichment](amazon_cloudwatch/apis/o_tel_enrichment.py)

<details>
<summary><code>def get_o_tel_enrichment(x_amz_target: XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current status of vended metric enrichment for the account, including whether CloudWatch vended metrics are enriched with resource ARN and resource tag labels and queryable using PromQL. For the list of supported resources, see Supported Amazon Web Services infrastructure metrics.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.o_tel_enrichment.with_raw_response.get_o_tel_enrichment(
    XAmzTargetAmazonCloudWatchOTelEnrichmentApi.GRANITE_SERVICE_VERSION20100801_GET_O_TEL_ENRICHMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.o_tel_enrichment.with_raw_response.get_o_tel_enrichment(
    XAmzTargetAmazonCloudWatchOTelEnrichmentApi.GRANITE_SERVICE_VERSION20100801_GET_O_TEL_ENRICHMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_o_tel_enrichment_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [RawError](amazon_cloudwatch/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudwatch/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_o_tel_enrichment(x_amz_target: XAmzTargetStartOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartOTelEnrichmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services resources in the account. Once enabled, metrics that contain a resource identifier dimension (for example, EC2 CPUUtilization with an InstanceId dimension) are enriched with resource ARN and resource tag labels and become queryable using PromQL. Before calling this operation, you must enable resource tags on telemetry for your account. For more information, see Enable resource tags on telemetry. Optionally, IncludeFilters and ExcludeFilters limit enrichment to a subset of the account's metrics. These filters are stored only when this operation starts enrichment. Calling StartOTelEnrichment for an account where enrichment is already running has no effect and does not modify the filters that are applied. To change them, use UpdateOTelEnrichment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.o_tel_enrichment.with_raw_response.start_o_tel_enrichment(
    XAmzTargetStartOTelEnrichment.GRANITE_SERVICE_VERSION20100801_START_O_TEL_ENRICHMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartOTelEnrichmentErrorBody
```

**Async**

```python
result = await async_client.o_tel_enrichment.with_raw_response.start_o_tel_enrichment(
    XAmzTargetStartOTelEnrichment.GRANITE_SERVICE_VERSION20100801_START_O_TEL_ENRICHMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartOTelEnrichmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartOTelEnrichmentOrStr](amazon_cloudwatch/models/enums/x_amz_target_start_o_tel_enrichment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [StartOTelEnrichmentErrorBody](amazon_cloudwatch/errors/start_o_tel_enrichment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartOTelEnrichmentErrorBody](amazon_cloudwatch/errors/start_o_tel_enrichment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_o_tel_enrichment(x_amz_target: XAmzTargetStopOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services resources in the account. After disabling, these metrics are no longer enriched with resource ARN and resource tag labels, and cannot be queried using PromQL.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.o_tel_enrichment.with_raw_response.stop_o_tel_enrichment(
    XAmzTargetStopOTelEnrichment.GRANITE_SERVICE_VERSION20100801_STOP_O_TEL_ENRICHMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.o_tel_enrichment.with_raw_response.stop_o_tel_enrichment(
    XAmzTargetStopOTelEnrichment.GRANITE_SERVICE_VERSION20100801_STOP_O_TEL_ENRICHMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopOTelEnrichmentOrStr](amazon_cloudwatch/models/enums/x_amz_target_stop_o_tel_enrichment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [RawError](amazon_cloudwatch/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_cloudwatch/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_o_tel_enrichment(x_amz_target: XAmzTargetUpdateOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateOTelEnrichmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces the filters that determine which CloudWatch vended metrics are enriched with resource ARN and resource tag labels for the account. Enrichment must already be running for the account. If it is not, this operation returns a ResourceNotFoundException. To start enrichment, use StartOTelEnrichment. The filters in the request completely replace the stored filters; they are not merged with them. IncludeFilters and ExcludeFilters are replaced as a pair, so a request that specifies only IncludeFilters also clears the stored ExcludeFilters, and a request that specifies neither clears both.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.o_tel_enrichment.with_raw_response.update_o_tel_enrichment(
    XAmzTargetUpdateOTelEnrichment.GRANITE_SERVICE_VERSION20100801_UPDATE_O_TEL_ENRICHMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOTelEnrichmentErrorBody
```

**Async**

```python
result = await async_client.o_tel_enrichment.with_raw_response.update_o_tel_enrichment(
    XAmzTargetUpdateOTelEnrichment.GRANITE_SERVICE_VERSION20100801_UPDATE_O_TEL_ENRICHMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOTelEnrichmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateOTelEnrichmentOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_o_tel_enrichment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateOTelEnrichmentErrorBody](amazon_cloudwatch/errors/update_o_tel_enrichment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateOTelEnrichmentErrorBody](amazon_cloudwatch/errors/update_o_tel_enrichment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_cloudwatch/apis/operations.py)

<details>
<summary><code>def associate_kms_key(x_amz_target: XAmzTargetAssociateKmsKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateKmsKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified KMS key with either one log group in the account, or with all stored CloudWatch Logs query insights results in the account. When you use AssociateKmsKey, you specify either the logGroupName parameter or the resourceIdentifier parameter. You can't specify both of those parameters in the same operation. Specify the logGroupName parameter to cause log events ingested into that log group to be encrypted with that key. Only the log events ingested after the key is associated are encrypted with that key. Associating a KMS key with a log group overrides any existing associations between the log group and a KMS key. After a KMS key is associated with a log group, all newly ingested data for the log group is encrypted using the KMS key. This association is stored as long as the data encrypted with the KMS key is still within CloudWatch Logs. This enables CloudWatch Logs to decrypt this data whenever it is requested. Associating a key with a log group does not cause the results of queries of that log group to be encrypted with that key. To have query results encrypted with a KMS key, you must use an AssociateKmsKey operation with the resourceIdentifier parameter that

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_kms_key(
    XAmzTargetAssociateKmsKey.LOGS_20140328_ASSOCIATE_KMS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateKmsKeyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_kms_key(
    XAmzTargetAssociateKmsKey.LOGS_20140328_ASSOCIATE_KMS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateKmsKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateKmsKeyOrStr](amazon_cloudwatch/models/enums/x_amz_target_associate_kms_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [AssociateKmsKeyErrorBody](amazon_cloudwatch/errors/associate_kms_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateKmsKeyErrorBody](amazon_cloudwatch/errors/associate_kms_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_resource(group_identifier: str, *, body: GroupAssociateRequest | GroupAssociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AssociateResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a canary with a group. Using groups can help you with managing and automating your canaries, and you can also view aggregated run results and statistics for all canaries in a group. You must run this operation in the Region where the canary exists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_identifier</code> | <code>str</code> | Specifies the group. You can specify the group name, the ARN, or the group ID as the GroupIdentifier. |
| <code>body</code> | <code>[GroupAssociateRequest](amazon_cloudwatch/models/group_associate_request.py) \| [GroupAssociateRequestDict](amazon_cloudwatch/models/group_associate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [AssociateResourceErrorBody](amazon_cloudwatch/errors/associate_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AssociateResourceErrorBody](amazon_cloudwatch/errors/associate_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 402 | <code>[SyntheticsServiceQuotaExceededException](amazon_cloudwatch/models/synthetics_service_quota_exceeded_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_instrumentation_configurations(*, body: BatchDeleteInstrumentationConfigurationsRequest | BatchDeleteInstrumentationConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchDeleteInstrumentationConfigurationsResponse, BatchDeleteInstrumentationConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes multiple instrumentation configurations in a single request. Supports two mutually exclusive selection methods: - By scope: Delete all configurations matching a Service + Environment + InstrumentationType - By ARN list: Delete specific configurations by providing a list of resource ARNs

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_delete_instrumentation_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteInstrumentationConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteInstrumentationConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_delete_instrumentation_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteInstrumentationConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteInstrumentationConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchDeleteInstrumentationConfigurationsRequest](amazon_cloudwatch/models/batch_delete_instrumentation_configurations_request.py) \| [BatchDeleteInstrumentationConfigurationsRequestDict](amazon_cloudwatch/models/batch_delete_instrumentation_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[BatchDeleteInstrumentationConfigurationsResponse](amazon_cloudwatch/models/batch_delete_instrumentation_configurations_response.py), [BatchDeleteInstrumentationConfigurationsErrorBody](amazon_cloudwatch/errors/batch_delete_instrumentation_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchDeleteInstrumentationConfigurationsResponse](amazon_cloudwatch/models/batch_delete_instrumentation_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchDeleteInstrumentationConfigurationsErrorBody](amazon_cloudwatch/errors/batch_delete_instrumentation_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_service_level_objective_budget_report(*, body: BudgetReportRequest | BudgetReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetServiceLevelObjectiveBudgetReportOutput, BatchGetServiceLevelObjectiveBudgetReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to retrieve one or more service level objective (SLO) budget reports. An error budget is the amount of time or requests in an unhealthy state that your service can accumulate during an interval before your overall SLO budget health is breached and the SLO is considered to be unmet. For example, an SLO with a threshold of 99.95% and a monthly interval translates to an error budget of 21.9 minutes of downtime in a 30-day month. Budget reports include a health indicator, the attainment value, and remaining budget. For more information about SLO error budgets, see SLO concepts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_service_level_objective_budget_report()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetServiceLevelObjectiveBudgetReportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetServiceLevelObjectiveBudgetReportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_service_level_objective_budget_report()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetServiceLevelObjectiveBudgetReportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetServiceLevelObjectiveBudgetReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BudgetReportRequest](amazon_cloudwatch/models/budget_report_request.py) \| [BudgetReportRequestDict](amazon_cloudwatch/models/budget_report_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[BatchGetServiceLevelObjectiveBudgetReportOutput](amazon_cloudwatch/models/batch_get_service_level_objective_budget_report_output.py), [BatchGetServiceLevelObjectiveBudgetReportErrorBody](amazon_cloudwatch/errors/batch_get_service_level_objective_budget_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetServiceLevelObjectiveBudgetReportOutput](amazon_cloudwatch/models/batch_get_service_level_objective_budget_report_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetServiceLevelObjectiveBudgetReportErrorBody](amazon_cloudwatch/errors/batch_get_service_level_objective_budget_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_update_exclusion_windows(*, body: ExclusionWindowsRequest | ExclusionWindowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchUpdateExclusionWindowsOutput, BatchUpdateExclusionWindowsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add or remove time window exclusions for one or more Service Level Objectives (SLOs).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_update_exclusion_windows()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpdateExclusionWindowsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateExclusionWindowsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_update_exclusion_windows()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpdateExclusionWindowsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateExclusionWindowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ExclusionWindowsRequest](amazon_cloudwatch/models/exclusion_windows_request.py) \| [ExclusionWindowsRequestDict](amazon_cloudwatch/models/exclusion_windows_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[BatchUpdateExclusionWindowsOutput](amazon_cloudwatch/models/batch_update_exclusion_windows_output.py), [BatchUpdateExclusionWindowsErrorBody](amazon_cloudwatch/errors/batch_update_exclusion_windows_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchUpdateExclusionWindowsOutput](amazon_cloudwatch/models/batch_update_exclusion_windows_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchUpdateExclusionWindowsErrorBody](amazon_cloudwatch/errors/batch_update_exclusion_windows_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_instrumentation_configuration(*, body: CreateInstrumentationConfigurationRequest | CreateInstrumentationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateInstrumentationConfigurationResponse, CreateInstrumentationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a dynamic instrumentation configuration for a specific code or endpoint location within a service and environment. Configurations are immutable after creation. For BREAKPOINT type configurations, they expire after 24 hours unless a shorter expiration is provided. For PROBE type configurations, they persist until explicitly deleted; an expiration cannot be set for PROBE configurations. If a configuration already exists for the same service, environment, signal type, and location, this operation returns a conflict instead of overwriting it. Use attribute filters and capture settings to control where the instrumentation runs and which data is collected.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_instrumentation_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateInstrumentationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstrumentationConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_instrumentation_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateInstrumentationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstrumentationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateInstrumentationConfigurationRequest](amazon_cloudwatch/models/create_instrumentation_configuration_request.py) \| [CreateInstrumentationConfigurationRequestDict](amazon_cloudwatch/models/create_instrumentation_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[CreateInstrumentationConfigurationResponse](amazon_cloudwatch/models/create_instrumentation_configuration_response.py), [CreateInstrumentationConfigurationErrorBody](amazon_cloudwatch/errors/create_instrumentation_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateInstrumentationConfigurationResponse](amazon_cloudwatch/models/create_instrumentation_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateInstrumentationConfigurationErrorBody](amazon_cloudwatch/errors/create_instrumentation_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 402 | <code>[ApplicationSignalsServiceQuotaExceededException](amazon_cloudwatch/models/application_signals_service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ApplicationSignalsConflictException](amazon_cloudwatch/models/application_signals_conflict_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_link(*, body: CreateLinkRequest | CreateLinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateLinkOutput, CreateLinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a link between a source account and a sink that you have created in a monitoring account. After the link is created, data is sent from the source account to the monitoring account. When you create a link, you can optionally specify filters that specify which metric namespaces and which log groups are shared from the source account to the monitoring account. Before you create a link, you must create a sink in the monitoring account and create a sink policy in that account. The sink policy must permit the source account to link to it. You can grant permission to source accounts by granting permission to an entire organization or to individual accounts. For more information, see CreateSink and PutSinkPolicy. Each monitoring account can be linked to as many as 100,000 source accounts. Each source account can be linked to as many as five monitoring accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLinkOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLinkErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLinkOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateLinkRequest](amazon_cloudwatch/models/create_link_request.py) \| [CreateLinkRequestDict](amazon_cloudwatch/models/create_link_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[CreateLinkOutput](amazon_cloudwatch/models/create_link_output.py), [CreateLinkErrorBody](amazon_cloudwatch/errors/create_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateLinkOutput](amazon_cloudwatch/models/create_link_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateLinkErrorBody](amazon_cloudwatch/errors/create_link_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 409 | <code>[OamConflictException](amazon_cloudwatch/models/oam_conflict_exception.py)</code> |
| 429 | <code>[OamServiceQuotaExceededException](amazon_cloudwatch/models/oam_service_quota_exceeded_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_sink(*, body: CreateSinkRequest | CreateSinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSinkOutput, CreateSinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this to create a sink in the current account, so that it can be used as a monitoring account in CloudWatch cross-account observability. A sink is a resource that represents an attachment point in a monitoring account. Source accounts can link to the sink to send observability data. After you create a sink, you must create a sink policy that allows source accounts to attach to it. For more information, see PutSinkPolicy. Each account can contain one sink per Region. If you delete a sink, you can then create a new one in that Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_sink()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSinkOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSinkErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_sink()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSinkOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateSinkRequest](amazon_cloudwatch/models/create_sink_request.py) \| [CreateSinkRequestDict](amazon_cloudwatch/models/create_sink_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[CreateSinkOutput](amazon_cloudwatch/models/create_sink_output.py), [CreateSinkErrorBody](amazon_cloudwatch/errors/create_sink_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSinkOutput](amazon_cloudwatch/models/create_sink_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSinkErrorBody](amazon_cloudwatch/errors/create_sink_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 409 | <code>[OamConflictException](amazon_cloudwatch/models/oam_conflict_exception.py)</code> |
| 429 | <code>[OamServiceQuotaExceededException](amazon_cloudwatch/models/oam_service_quota_exceeded_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_grouping_configuration(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteGroupingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the grouping configuration for this account. This removes all custom grouping attribute definitions that were previously configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_grouping_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupingConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_grouping_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteGroupingConfigurationErrorBody](amazon_cloudwatch/errors/delete_grouping_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteGroupingConfigurationErrorBody](amazon_cloudwatch/errors/delete_grouping_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[ApplicationSignalsAccessDeniedException](amazon_cloudwatch/models/application_signals_access_denied_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_instrumentation_configuration(*, body: DeleteInstrumentationConfigurationRequest | DeleteInstrumentationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteInstrumentationConfigurationResponse, DeleteInstrumentationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified instrumentation configuration. SDKs remove the instrumentation during their next sync after the configuration is deleted or expires.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_instrumentation_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInstrumentationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstrumentationConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_instrumentation_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInstrumentationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstrumentationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteInstrumentationConfigurationRequest](amazon_cloudwatch/models/delete_instrumentation_configuration_request.py) \| [DeleteInstrumentationConfigurationRequestDict](amazon_cloudwatch/models/delete_instrumentation_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[DeleteInstrumentationConfigurationResponse](amazon_cloudwatch/models/delete_instrumentation_configuration_response.py), [DeleteInstrumentationConfigurationErrorBody](amazon_cloudwatch/errors/delete_instrumentation_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteInstrumentationConfigurationResponse](amazon_cloudwatch/models/delete_instrumentation_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteInstrumentationConfigurationErrorBody](amazon_cloudwatch/errors/delete_instrumentation_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_link(*, body: DeleteLinkRequest | DeleteLinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteLinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a link between a monitoring account sink and a source account. You must run this operation in the source account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLinkErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteLinkRequest](amazon_cloudwatch/models/delete_link_request.py) \| [DeleteLinkRequestDict](amazon_cloudwatch/models/delete_link_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteLinkErrorBody](amazon_cloudwatch/errors/delete_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteLinkErrorBody](amazon_cloudwatch/errors/delete_link_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_retention_policy(x_amz_target: XAmzTargetDeleteRetentionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRetentionPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified retention policy. Log events do not expire if they belong to log groups without a retention policy. If an account-level retention policy applies to this log group, the log group uses the retention period from that policy. For more information about account-level retention policies, see PutAccountPolicy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_retention_policy(
    XAmzTargetDeleteRetentionPolicy.LOGS_20140328_DELETE_RETENTION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRetentionPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_retention_policy(
    XAmzTargetDeleteRetentionPolicy.LOGS_20140328_DELETE_RETENTION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRetentionPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRetentionPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_retention_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteRetentionPolicyErrorBody](amazon_cloudwatch/errors/delete_retention_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRetentionPolicyErrorBody](amazon_cloudwatch/errors/delete_retention_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_sink(*, body: DeleteSinkRequest | DeleteSinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteSinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a sink. You must delete all links to a sink before you can delete that sink.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_sink()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSinkErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_sink()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteSinkRequest](amazon_cloudwatch/models/delete_sink_request.py) \| [DeleteSinkRequestDict](amazon_cloudwatch/models/delete_sink_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteSinkErrorBody](amazon_cloudwatch/errors/delete_sink_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSinkErrorBody](amazon_cloudwatch/errors/delete_sink_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| 409 | <code>[OamConflictException](amazon_cloudwatch/models/oam_conflict_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_canaries2(*, body: CanariesRequest | CanariesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeCanariesResponse, DescribeCanaries2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns a list of the canaries in your account, along with full details about each canary. This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the Names parameter, the operation is successful only if you have authorization to view all the canaries that you specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to viewing specific canaries.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_canaries2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCanariesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCanaries2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_canaries2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCanariesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCanaries2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CanariesRequest](amazon_cloudwatch/models/canaries_request.py) \| [CanariesRequestDict](amazon_cloudwatch/models/canaries_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[DescribeCanariesResponse](amazon_cloudwatch/models/describe_canaries_response.py), [DescribeCanaries2ErrorBody](amazon_cloudwatch/errors/describe_canaries2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeCanariesResponse](amazon_cloudwatch/models/describe_canaries_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeCanaries2ErrorBody](amazon_cloudwatch/errors/describe_canaries2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_canaries_last_run2(*, body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeCanariesLastRunResponse, DescribeCanariesLastRun2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to see information from the most recent run of each canary that you have created. This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the Names parameter, the operation is successful only if you have authorization to view all the canaries that you specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to viewing specific canaries.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_canaries_last_run2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCanariesLastRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCanariesLastRun2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_canaries_last_run2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCanariesLastRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCanariesLastRun2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CanariesLastRunRequest](amazon_cloudwatch/models/canaries_last_run_request.py) \| [CanariesLastRunRequestDict](amazon_cloudwatch/models/canaries_last_run_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[DescribeCanariesLastRunResponse](amazon_cloudwatch/models/describe_canaries_last_run_response.py), [DescribeCanariesLastRun2ErrorBody](amazon_cloudwatch/errors/describe_canaries_last_run2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeCanariesLastRunResponse](amazon_cloudwatch/models/describe_canaries_last_run_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeCanariesLastRun2ErrorBody](amazon_cloudwatch/errors/describe_canaries_last_run2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_component_configuration(x_amz_target: XAmzTargetDescribeComponentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeComponentConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the monitoring configuration of the component.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_component_configuration(
    XAmzTargetDescribeComponentConfiguration.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_COMPONENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComponentConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_component_configuration(
    XAmzTargetDescribeComponentConfiguration.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_COMPONENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComponentConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeComponentConfigurationOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_component_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeComponentConfigurationErrorBody](amazon_cloudwatch/errors/describe_component_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeComponentConfigurationErrorBody](amazon_cloudwatch/errors/describe_component_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_component_configuration_recommendation(x_amz_target: XAmzTargetDescribeComponentConfigurationRecommendationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeComponentConfigurationRecommendationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the recommended monitoring configuration of the component.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_component_configuration_recommendation(
    XAmzTargetDescribeComponentConfigurationRecommendation.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_COMPONENT_CONFIGURATION_RECOMMENDATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComponentConfigurationRecommendationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_component_configuration_recommendation(
    XAmzTargetDescribeComponentConfigurationRecommendation.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_COMPONENT_CONFIGURATION_RECOMMENDATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComponentConfigurationRecommendationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeComponentConfigurationRecommendationOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_component_configuration_recommendation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeComponentConfigurationRecommendationErrorBody](amazon_cloudwatch/errors/describe_component_configuration_recommendation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeComponentConfigurationRecommendationErrorBody](amazon_cloudwatch/errors/describe_component_configuration_recommendation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_configuration_templates(x_amz_target: XAmzTargetDescribeConfigurationTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConfigurationTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to return the valid and default values that are used when creating delivery sources, delivery destinations, and deliveries. For more information about deliveries, see CreateDelivery.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_configuration_templates(
    XAmzTargetDescribeConfigurationTemplates.LOGS_20140328_DESCRIBE_CONFIGURATION_TEMPLATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigurationTemplatesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_configuration_templates(
    XAmzTargetDescribeConfigurationTemplates.LOGS_20140328_DESCRIBE_CONFIGURATION_TEMPLATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigurationTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConfigurationTemplatesOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_configuration_templates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeConfigurationTemplatesErrorBody](amazon_cloudwatch/errors/describe_configuration_templates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConfigurationTemplatesErrorBody](amazon_cloudwatch/errors/describe_configuration_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_field_indexes(x_amz_target: XAmzTargetDescribeFieldIndexesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFieldIndexesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of field indexes discovered in log data. By default, the response includes the DEFAULT, CUSTOM, and INACTIVE index categories. To return indexes from other categories, use the indexCategories parameter. For more information about field index policies, see PutIndexPolicy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_field_indexes(
    XAmzTargetDescribeFieldIndexes.LOGS_20140328_DESCRIBE_FIELD_INDEXES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFieldIndexesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_field_indexes(
    XAmzTargetDescribeFieldIndexes.LOGS_20140328_DESCRIBE_FIELD_INDEXES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFieldIndexesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFieldIndexesOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_field_indexes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeFieldIndexesErrorBody](amazon_cloudwatch/errors/describe_field_indexes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFieldIndexesErrorBody](amazon_cloudwatch/errors/describe_field_indexes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_import_task_batches(x_amz_target: XAmzTargetDescribeImportTaskBatchesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeImportTaskBatchesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed information about the individual batches within an import task, including their status and any error messages. For CloudTrail Event Data Store sources, a batch refers to a subset of stored events grouped by their eventTime.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_import_task_batches(
    XAmzTargetDescribeImportTaskBatches.LOGS_20140328_DESCRIBE_IMPORT_TASK_BATCHES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImportTaskBatchesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_import_task_batches(
    XAmzTargetDescribeImportTaskBatches.LOGS_20140328_DESCRIBE_IMPORT_TASK_BATCHES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImportTaskBatchesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeImportTaskBatchesOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_import_task_batches.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeImportTaskBatchesErrorBody](amazon_cloudwatch/errors/describe_import_task_batches_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeImportTaskBatchesErrorBody](amazon_cloudwatch/errors/describe_import_task_batches_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_observation(x_amz_target: XAmzTargetDescribeObservationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeObservationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes an anomaly or error with the application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_observation(
    XAmzTargetDescribeObservation.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_OBSERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeObservationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_observation(
    XAmzTargetDescribeObservation.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_OBSERVATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeObservationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeObservationOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_observation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeObservationErrorBody](amazon_cloudwatch/errors/describe_observation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeObservationErrorBody](amazon_cloudwatch/errors/describe_observation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_problem_observations(x_amz_target: XAmzTargetDescribeProblemObservationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeProblemObservationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the anomalies or errors associated with the problem.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_problem_observations(
    XAmzTargetDescribeProblemObservations.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_PROBLEM_OBSERVATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProblemObservationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_problem_observations(
    XAmzTargetDescribeProblemObservations.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_PROBLEM_OBSERVATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProblemObservationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeProblemObservationsOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_problem_observations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeProblemObservationsErrorBody](amazon_cloudwatch/errors/describe_problem_observations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeProblemObservationsErrorBody](amazon_cloudwatch/errors/describe_problem_observations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_runtime_versions(*, body: RuntimeVersionsRequest | RuntimeVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeRuntimeVersionsResponse, DescribeRuntimeVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of Synthetics canary runtime versions. For more information, see Canary Runtime Versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_runtime_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeRuntimeVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuntimeVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_runtime_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeRuntimeVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuntimeVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RuntimeVersionsRequest](amazon_cloudwatch/models/runtime_versions_request.py) \| [RuntimeVersionsRequestDict](amazon_cloudwatch/models/runtime_versions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[DescribeRuntimeVersionsResponse](amazon_cloudwatch/models/describe_runtime_versions_response.py), [DescribeRuntimeVersionsErrorBody](amazon_cloudwatch/errors/describe_runtime_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeRuntimeVersionsResponse](amazon_cloudwatch/models/describe_runtime_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeRuntimeVersionsErrorBody](amazon_cloudwatch/errors/describe_runtime_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_kms_key(x_amz_target: XAmzTargetDisassociateKmsKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateKmsKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates the specified KMS key from the specified log group or from all CloudWatch Logs Insights query results in the account. When you use DisassociateKmsKey, you specify either the logGroupName parameter or the resourceIdentifier parameter. You can't specify both of those parameters in the same operation. Specify the logGroupName parameter to stop using the KMS key to encrypt future log events ingested and stored in the log group. Instead, they will be encrypted with the default CloudWatch Logs method. The log events that were ingested while the key was associated with the log group are still encrypted with that key. Therefore, CloudWatch Logs will need permissions for the key whenever that data is accessed. Specify the resourceIdentifier parameter with the query-result resource to stop using the KMS key to encrypt the results of all future StartQuery operations in the account. They will instead be encrypted with the default CloudWatch Logs method. The results from queries that ran while the key was associated with the account are still encrypted with that key. Therefore, CloudWatch Logs will need permissions for the key whenever that data is accessed. It can take up to 5 mi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_kms_key(
    XAmzTargetDisassociateKmsKey.LOGS_20140328_DISASSOCIATE_KMS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateKmsKeyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_kms_key(
    XAmzTargetDisassociateKmsKey.LOGS_20140328_DISASSOCIATE_KMS_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateKmsKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateKmsKeyOrStr](amazon_cloudwatch/models/enums/x_amz_target_disassociate_kms_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DisassociateKmsKeyErrorBody](amazon_cloudwatch/errors/disassociate_kms_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateKmsKeyErrorBody](amazon_cloudwatch/errors/disassociate_kms_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_resource(group_identifier: str, *, body: GroupDisassociateRequest | GroupDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a canary from a group. You must run this operation in the Region where the canary exists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_identifier</code> | <code>str</code> | Specifies the group. You can specify the group name, the ARN, or the group ID as the GroupIdentifier. |
| <code>body</code> | <code>[GroupDisassociateRequest](amazon_cloudwatch/models/group_disassociate_request.py) \| [GroupDisassociateRequestDict](amazon_cloudwatch/models/group_disassociate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateResourceErrorBody](amazon_cloudwatch/errors/disassociate_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateResourceErrorBody](amazon_cloudwatch/errors/disassociate_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def filter_log_events(x_amz_target: XAmzTargetAmazonCloudWatchOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, FilterLogEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists log events from the specified log group. You can list all the log events or filter the results using one or more of the following: A filter pattern A time range The log stream name, or a log stream name prefix that matches multiple log streams You must have the logs:FilterLogEvents permission to perform this operation. You can specify the log group to search by using either logGroupIdentifier or logGroupName. You must include one of these two parameters, but you can't include both. FilterLogEvents is a paginated operation. Each page returned can contain up to 1 MB of log events or up to 10,000 log events. A returned page might only be partially full, or even empty. For example, if the result of a query would return 15,000 log events, the first page isn't guaranteed to have 10,000 log events even if they all fit into 1 MB. Partially full or empty pages don't necessarily mean that pagination is finished. If the results include a nextToken, there might be more log events available. You can return these additional log events by providing the nextToken in a subsequent FilterLogEvents operation. If the results don't include a nextToken, then pagination is finished. Specifying the l

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.filter_log_events(
    XAmzTargetAmazonCloudWatchOperationsApi.LOGS_20140328_FILTER_LOG_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FilterLogEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.filter_log_events(
    XAmzTargetAmazonCloudWatchOperationsApi.LOGS_20140328_FILTER_LOG_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FilterLogEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchOperationsApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [FilterLogEventsErrorBody](amazon_cloudwatch/errors/filter_log_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[FilterLogEventsErrorBody](amazon_cloudwatch/errors/filter_log_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_app_monitor_data(name: str, *, body: AppmonitorDataRequest | AppmonitorDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAppMonitorDataResponse, GetAppMonitorDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the raw performance events that RUM has collected from your web application, so that you can do your own processing or analysis of this data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_app_monitor_data("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAppMonitorDataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAppMonitorDataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_app_monitor_data("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAppMonitorDataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAppMonitorDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the app monitor that collected the data that you want to retrieve. |
| <code>body</code> | <code>[AppmonitorDataRequest](amazon_cloudwatch/models/appmonitor_data_request.py) \| [AppmonitorDataRequestDict](amazon_cloudwatch/models/appmonitor_data_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetAppMonitorDataResponse](amazon_cloudwatch/models/get_app_monitor_data_response.py), [GetAppMonitorDataErrorBody](amazon_cloudwatch/errors/get_app_monitor_data_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAppMonitorDataResponse](amazon_cloudwatch/models/get_app_monitor_data_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAppMonitorDataErrorBody](amazon_cloudwatch/errors/get_app_monitor_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_canary_runs(name: str, *, body: CanaryRunsRequest | CanaryRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCanaryRunsResponse, GetCanaryRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of runs for a specified canary.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_canary_runs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCanaryRunsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCanaryRunsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_canary_runs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCanaryRunsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCanaryRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the canary that you want to see runs for. |
| <code>body</code> | <code>[CanaryRunsRequest](amazon_cloudwatch/models/canary_runs_request.py) \| [CanaryRunsRequestDict](amazon_cloudwatch/models/canary_runs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetCanaryRunsResponse](amazon_cloudwatch/models/get_canary_runs_response.py), [GetCanaryRunsErrorBody](amazon_cloudwatch/errors/get_canary_runs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCanaryRunsResponse](amazon_cloudwatch/models/get_canary_runs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCanaryRunsErrorBody](amazon_cloudwatch/errors/get_canary_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_health_event(monitor_name: str, event_id: str, *, linked_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetHealthEventOutput, GetHealthEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information that Amazon CloudWatch Internet Monitor has created and stored about a health event for a specified monitor. This information includes the impacted locations, and all the information related to the event, by location. The information returned includes the impact on performance, availability, and round-trip time, information about the network providers (ASNs), the event type, and so on. Information rolled up at the global traffic level is also returned, including the impact type and total traffic impact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_health_event("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetHealthEventOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHealthEventErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_health_event("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetHealthEventOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHealthEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor. |
| <code>event_id</code> | <code>str</code> | The internally-generated identifier of a health event. Because EventID contains the forward slash (“/”) character, you must URL-encode the EventID field in the request URL. |
| <code>linked_account_id</code> | <code>str \| None</code> | The account ID for an account that you've set up cross-account sharing for in Amazon CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more information, see Internet Monitor cross-account observability in the Amazon CloudWatch Internet Monitor User Guide.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetHealthEventOutput](amazon_cloudwatch/models/get_health_event_output.py), [GetHealthEventErrorBody](amazon_cloudwatch/errors/get_health_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetHealthEventOutput](amazon_cloudwatch/models/get_health_event_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetHealthEventErrorBody](amazon_cloudwatch/errors/get_health_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instrumentation_configuration(*, body: GetInstrumentationConfigurationRequest | GetInstrumentationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetInstrumentationConfigurationResponse, GetInstrumentationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of a single instrumentation configuration identified by service, environment, signal type, and location. Use this to audit or display configuration details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_instrumentation_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInstrumentationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstrumentationConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_instrumentation_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInstrumentationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstrumentationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetInstrumentationConfigurationRequest](amazon_cloudwatch/models/get_instrumentation_configuration_request.py) \| [GetInstrumentationConfigurationRequestDict](amazon_cloudwatch/models/get_instrumentation_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetInstrumentationConfigurationResponse](amazon_cloudwatch/models/get_instrumentation_configuration_response.py), [GetInstrumentationConfigurationErrorBody](amazon_cloudwatch/errors/get_instrumentation_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetInstrumentationConfigurationResponse](amazon_cloudwatch/models/get_instrumentation_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetInstrumentationConfigurationErrorBody](amazon_cloudwatch/errors/get_instrumentation_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instrumentation_configuration_status(*, body: GetInstrumentationConfigurationStatusRequest | GetInstrumentationConfigurationStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetInstrumentationConfigurationStatusResponse, GetInstrumentationConfigurationStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the status history for a single instrumentation configuration during a specified time range. The response lists when the configuration was ACTIVE, READY, ERROR, or DISABLED. If no status or time window is provided, the operation defaults to ACTIVE events from the last hour.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_instrumentation_configuration_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInstrumentationConfigurationStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstrumentationConfigurationStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_instrumentation_configuration_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInstrumentationConfigurationStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstrumentationConfigurationStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetInstrumentationConfigurationStatusRequest](amazon_cloudwatch/models/get_instrumentation_configuration_status_request.py) \| [GetInstrumentationConfigurationStatusRequestDict](amazon_cloudwatch/models/get_instrumentation_configuration_status_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetInstrumentationConfigurationStatusResponse](amazon_cloudwatch/models/get_instrumentation_configuration_status_response.py), [GetInstrumentationConfigurationStatusErrorBody](amazon_cloudwatch/errors/get_instrumentation_configuration_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetInstrumentationConfigurationStatusResponse](amazon_cloudwatch/models/get_instrumentation_configuration_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetInstrumentationConfigurationStatusErrorBody](amazon_cloudwatch/errors/get_instrumentation_configuration_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_internet_event(event_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetInternetEventOutput, GetInternetEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information that Amazon CloudWatch Internet Monitor has generated about an internet event. Internet Monitor displays information about recent global health events, called internet events, on a global outages map that is available to all Amazon Web Services customers. The information returned here includes the impacted location, when the event started and (if the event is over) ended, the type of event (PERFORMANCE or AVAILABILITY), and the status (ACTIVE or RESOLVED).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_internet_event("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInternetEventOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInternetEventErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_internet_event("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInternetEventOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInternetEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>str</code> | The EventId of the internet event to return information for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetInternetEventOutput](amazon_cloudwatch/models/get_internet_event_output.py), [GetInternetEventErrorBody](amazon_cloudwatch/errors/get_internet_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetInternetEventOutput](amazon_cloudwatch/models/get_internet_event_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetInternetEventErrorBody](amazon_cloudwatch/errors/get_internet_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_link(*, body: GetLinkRequest | GetLinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLinkOutput, GetLinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns complete information about one link. To use this operation, provide the link ARN. To retrieve a list of link ARNs, use ListLinks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLinkOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLinkErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLinkOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetLinkRequest](amazon_cloudwatch/models/get_link_request.py) \| [GetLinkRequestDict](amazon_cloudwatch/models/get_link_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetLinkOutput](amazon_cloudwatch/models/get_link_output.py), [GetLinkErrorBody](amazon_cloudwatch/errors/get_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLinkOutput](amazon_cloudwatch/models/get_link_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLinkErrorBody](amazon_cloudwatch/errors/get_link_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_log_events(x_amz_target: XAmzTargetGetLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLogEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists log events from the specified log stream. You can list all of the log events or filter using a time range. GetLogEvents is a paginated operation. Each page returned can contain up to 1 MB of log events or up to 10,000 log events. A returned page might only be partially full, or even empty. For example, if the result of a query would return 15,000 log events, the first page isn't guaranteed to have 10,000 log events even if they all fit into 1 MB. Partially full or empty pages don't necessarily mean that pagination is finished. As long as the nextBackwardToken or nextForwardToken returned is NOT equal to the nextToken that you passed into the API call, there might be more log events available. The token that you use depends on the direction you want to move in along the log stream. The returned tokens are never null. If you set startFromHead to true and you don’t include endTime in your request, you can end up in a situation where the pagination doesn't terminate. This can happen when the new log events are being added to the target log streams faster than they are being read. This situation is a good use case for the CloudWatch Logs Live Tail feature. If you are using CloudWa

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_log_events(XAmzTargetGetLogEvents.LOGS_20140328_GET_LOG_EVENTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_log_events(
    XAmzTargetGetLogEvents.LOGS_20140328_GET_LOG_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLogEventsOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_log_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetLogEventsErrorBody](amazon_cloudwatch/errors/get_log_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLogEventsErrorBody](amazon_cloudwatch/errors/get_log_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_log_fields(x_amz_target: XAmzTargetGetLogFieldsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLogFieldsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovers available fields for a specific data source and type. The response includes any field modifications introduced through pipelines, such as new fields or changed field types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_log_fields(XAmzTargetGetLogFields.LOGS_20140328_GET_LOG_FIELDS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogFieldsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_log_fields(
    XAmzTargetGetLogFields.LOGS_20140328_GET_LOG_FIELDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogFieldsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLogFieldsOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_log_fields.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetLogFieldsErrorBody](amazon_cloudwatch/errors/get_log_fields_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLogFieldsErrorBody](amazon_cloudwatch/errors/get_log_fields_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_log_group_fields(x_amz_target: XAmzTargetGetLogGroupFieldsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLogGroupFieldsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the fields that are included in log events in the specified log group. Includes the percentage of log events that contain each field. The search is limited to a time period that you specify. This operation is used for discovering fields within log group events. For discovering fields across data sources, use the GetLogFields operation. You can specify the log group to search by using either logGroupIdentifier or logGroupName. You must specify one of these parameters, but you can't specify both. In the results, fields that start with @ are fields generated by CloudWatch Logs. For example, @timestamp is the timestamp of each log event. For more information about the fields that are generated by CloudWatch logs, see Supported Logs and Discovered Fields. The response results are sorted by the frequency percentage, starting with the highest percentage. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view data from the linked source accounts. For more information, see CloudWatch cross-account observability.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_log_group_fields(
    XAmzTargetGetLogGroupFields.LOGS_20140328_GET_LOG_GROUP_FIELDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogGroupFieldsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_log_group_fields(
    XAmzTargetGetLogGroupFields.LOGS_20140328_GET_LOG_GROUP_FIELDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogGroupFieldsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLogGroupFieldsOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_log_group_fields.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetLogGroupFieldsErrorBody](amazon_cloudwatch/errors/get_log_group_fields_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLogGroupFieldsErrorBody](amazon_cloudwatch/errors/get_log_group_fields_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_log_object(x_amz_target: XAmzTargetGetLogObjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLogObjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a large logging object (LLO) and streams it back. This API is used to fetch the content of large portions of log events that have been ingested through the PutOpenTelemetryLogs API. When log events contain fields that would cause the total event size to exceed 1MB, CloudWatch Logs automatically processes up to 10 fields, starting with the largest fields. Each field is truncated as needed to keep the total event size as close to 1MB as possible. The excess portions are stored as Large Log Objects (LLOs) and these fields are processed separately and LLO reference system fields (in the format @ptr.$[path.to.field]) are added. The path in the reference field reflects the original JSON structure where the large field was located. For example, this could be @ptr.$['input']['message'], @ptr.$['AAA']['BBB']['CCC']['DDD'], @ptr.$['AAA'], or any other path matching your log structure. The GetLogObject API routes requests using SDK host prefix injection. SDK versions released before April 1, 2026 route to streaming-logs.Region.amazonaws.com, which does not support VPC endpoints. SDK versions released on or after April 1, 2026 route to stream-logs.Region.amazonaws.com, which supports

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_log_object(XAmzTargetGetLogObject.LOGS_20140328_GET_LOG_OBJECT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogObjectErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_log_object(
    XAmzTargetGetLogObject.LOGS_20140328_GET_LOG_OBJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogObjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLogObjectOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_log_object.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetLogObjectErrorBody](amazon_cloudwatch/errors/get_log_object_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLogObjectErrorBody](amazon_cloudwatch/errors/get_log_object_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_log_record(x_amz_target: XAmzTargetGetLogRecordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLogRecordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all of the fields and values of a single log event. All fields are retrieved, even if the original query that produced the logRecordPointer retrieved only a subset of fields. Fields are returned as field name/field value pairs. The full unparsed log event is returned within @message.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_log_record(XAmzTargetGetLogRecord.LOGS_20140328_GET_LOG_RECORD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogRecordErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_log_record(
    XAmzTargetGetLogRecord.LOGS_20140328_GET_LOG_RECORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogRecordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLogRecordOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_log_record.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetLogRecordErrorBody](amazon_cloudwatch/errors/get_log_record_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLogRecordErrorBody](amazon_cloudwatch/errors/get_log_record_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_query_results(x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetQueryResultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the results from the specified query. Only the fields requested in the query are returned, along with a @ptr field, which is the identifier for the log record. You can use the value of @ptr in a GetLogRecord operation to get the full log record. GetQueryResults does not start running a query. To run a query, use StartQuery. For more information about how long results of previous queries are available, see CloudWatch Logs quotas. If the value of the Status field in the output is Running, this operation returns only partial results. If you see a value of Scheduled or Running for the status, you can retry the operation later to see the final results. This operation is used both for retrieving results from interactive queries and from automated scheduled query executions. Scheduled queries use GetQueryResults internally to retrieve query results for processing and delivery to configured destinations. You can retrieve up to 100,000 log event results from a query, if available, by using pagination. Use the nextToken returned in the response to request additional pages of results, with each page returning up to 10,000 log events. This is only supported for Logs Insights QL and is

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_query_results(
    XAmzTargetGetQueryResults.LOGS_20140328_GET_QUERY_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryResultsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_query_results(
    XAmzTargetGetQueryResults.LOGS_20140328_GET_QUERY_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetQueryResultsOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_query_results.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetQueryResultsErrorBody](amazon_cloudwatch/errors/get_query_results_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetQueryResultsErrorBody](amazon_cloudwatch/errors/get_query_results_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_query_results_amazon_cloud_watch_operations_api(monitor_name: str, query_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetQueryResultsOutput, GetQueryResultsAmazonCloudWatchOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return the data for a query with the Amazon CloudWatch Internet Monitor query interface. Specify the query that you want to return results for by providing a QueryId and a monitor name. For more information about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query interface in the Amazon CloudWatch Internet Monitor User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_query_results_amazon_cloud_watch_operations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetQueryResultsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryResultsAmazonCloudWatchOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_query_results_amazon_cloud_watch_operations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetQueryResultsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryResultsAmazonCloudWatchOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor to return data for. |
| <code>query_id</code> | <code>str</code> | The ID of the query that you want to return data results for. A QueryId is an internally-generated identifier for a specific query. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. You receive this token from a previous call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The number of query results that you want to return with this call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetQueryResultsOutput](amazon_cloudwatch/models/get_query_results_output.py), [GetQueryResultsAmazonCloudWatchOperationsApiErrorBody](amazon_cloudwatch/errors/get_query_results_amazon_cloud_watch_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetQueryResultsOutput](amazon_cloudwatch/models/get_query_results_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetQueryResultsAmazonCloudWatchOperationsApiErrorBody](amazon_cloudwatch/errors/get_query_results_amazon_cloud_watch_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_query_status(monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetQueryStatusOutput, GetQueryStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current status of a query for the Amazon CloudWatch Internet Monitor query interface, for a specified query ID and monitor. When you run a query, check the status to make sure that the query has SUCCEEDED before you review the results. QUEUED: The query is scheduled to run. RUNNING: The query is in progress but not complete. SUCCEEDED: The query completed sucessfully. FAILED: The query failed due to an error. CANCELED: The query was canceled.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_query_status("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetQueryStatusOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_query_status("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetQueryStatusOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQueryStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor. |
| <code>query_id</code> | <code>str</code> | The ID of the query that you want to return the status for. A QueryId is an internally-generated dentifier for a specific query. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetQueryStatusOutput](amazon_cloudwatch/models/get_query_status_output.py), [GetQueryStatusErrorBody](amazon_cloudwatch/errors/get_query_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetQueryStatusOutput](amazon_cloudwatch/models/get_query_status_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetQueryStatusErrorBody](amazon_cloudwatch/errors/get_query_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_scheduled_query_history(x_amz_target: XAmzTargetGetScheduledQueryHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetScheduledQueryHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the execution history of a scheduled query within a specified time range, including query results and destination processing status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_scheduled_query_history(
    XAmzTargetGetScheduledQueryHistory.LOGS_20140328_GET_SCHEDULED_QUERY_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScheduledQueryHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_scheduled_query_history(
    XAmzTargetGetScheduledQueryHistory.LOGS_20140328_GET_SCHEDULED_QUERY_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScheduledQueryHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetScheduledQueryHistoryOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_scheduled_query_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetScheduledQueryHistoryErrorBody](amazon_cloudwatch/errors/get_scheduled_query_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetScheduledQueryHistoryErrorBody](amazon_cloudwatch/errors/get_scheduled_query_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service(start_time: str, end_time: str, *, body: ServiceRequest | ServiceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetServiceOutput, GetServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a service discovered by Application Signals.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_service("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetServiceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_service("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetServiceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_time</code> | <code>str</code> | The start of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded to the nearest hour. |
| <code>end_time</code> | <code>str</code> | The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded to the nearest hour. |
| <code>body</code> | <code>[ServiceRequest](amazon_cloudwatch/models/service_request.py) \| [ServiceRequestDict](amazon_cloudwatch/models/service_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetServiceOutput](amazon_cloudwatch/models/get_service_output.py), [GetServiceErrorBody](amazon_cloudwatch/errors/get_service_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetServiceOutput](amazon_cloudwatch/models/get_service_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetServiceErrorBody](amazon_cloudwatch/errors/get_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sink(*, body: GetSinkRequest | GetSinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSinkOutput, GetSinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns complete information about one monitoring account sink. To use this operation, provide the sink ARN. To retrieve a list of sink ARNs, use ListSinks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_sink()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSinkOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSinkErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_sink()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSinkOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetSinkRequest](amazon_cloudwatch/models/get_sink_request.py) \| [GetSinkRequestDict](amazon_cloudwatch/models/get_sink_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetSinkOutput](amazon_cloudwatch/models/get_sink_output.py), [GetSinkErrorBody](amazon_cloudwatch/errors/get_sink_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSinkOutput](amazon_cloudwatch/models/get_sink_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSinkErrorBody](amazon_cloudwatch/errors/get_sink_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sink_policy(*, body: GetSinkPolicyRequest | GetSinkPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSinkPolicyOutput, GetSinkPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current sink policy attached to this sink. The sink policy specifies what accounts can attach to this sink as source accounts, and what types of data they can share.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_sink_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSinkPolicyOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSinkPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_sink_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSinkPolicyOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSinkPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetSinkPolicyRequest](amazon_cloudwatch/models/get_sink_policy_request.py) \| [GetSinkPolicyRequestDict](amazon_cloudwatch/models/get_sink_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetSinkPolicyOutput](amazon_cloudwatch/models/get_sink_policy_output.py), [GetSinkPolicyErrorBody](amazon_cloudwatch/errors/get_sink_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSinkPolicyOutput](amazon_cloudwatch/models/get_sink_policy_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSinkPolicyErrorBody](amazon_cloudwatch/errors/get_sink_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_storage_tier_policy(x_amz_target: XAmzTargetGetStorageTierPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetStorageTierPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the storage tier policy for the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_storage_tier_policy(
    XAmzTargetGetStorageTierPolicy.LOGS_20140328_GET_STORAGE_TIER_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStorageTierPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_storage_tier_policy(
    XAmzTargetGetStorageTierPolicy.LOGS_20140328_GET_STORAGE_TIER_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStorageTierPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetStorageTierPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_storage_tier_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetStorageTierPolicyErrorBody](amazon_cloudwatch/errors/get_storage_tier_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetStorageTierPolicyErrorBody](amazon_cloudwatch/errors/get_storage_tier_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_aggregate_log_group_summaries(x_amz_target: XAmzTargetListAggregateLogGroupSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAggregateLogGroupSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an aggregate summary of all log groups in the Region grouped by specified data source characteristics. Supports optional filtering by log group class, name patterns, and data sources. If you perform this action in a monitoring account, you can also return aggregated summaries of log groups from source accounts that are linked to the monitoring account. For more information about using cross-account observability to set up monitoring accounts and source accounts, see CloudWatch cross-account observability. The operation aggregates log groups by data source name and type and optionally format, providing counts of log groups that share these characteristics. The operation paginates results. By default, it returns up to 50 results and includes a token to retrieve more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_aggregate_log_group_summaries(
    XAmzTargetListAggregateLogGroupSummaries.LOGS_20140328_LIST_AGGREGATE_LOG_GROUP_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAggregateLogGroupSummariesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_aggregate_log_group_summaries(
    XAmzTargetListAggregateLogGroupSummaries.LOGS_20140328_LIST_AGGREGATE_LOG_GROUP_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAggregateLogGroupSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAggregateLogGroupSummariesOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_aggregate_log_group_summaries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListAggregateLogGroupSummariesErrorBody](amazon_cloudwatch/errors/list_aggregate_log_group_summaries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAggregateLogGroupSummariesErrorBody](amazon_cloudwatch/errors/list_aggregate_log_group_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_anomalies(x_amz_target: XAmzTargetListAnomaliesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAnomaliesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of anomalies that log anomaly detectors have found. For details about the structure format of each anomaly object that is returned, see the example in this section.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_anomalies(XAmzTargetListAnomalies.LOGS_20140328_LIST_ANOMALIES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnomaliesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_anomalies(
    XAmzTargetListAnomalies.LOGS_20140328_LIST_ANOMALIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnomaliesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAnomaliesOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_anomalies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListAnomaliesErrorBody](amazon_cloudwatch/errors/list_anomalies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAnomaliesErrorBody](amazon_cloudwatch/errors/list_anomalies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_app_monitors2(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAppMonitorsResponse, ListAppMonitors2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the Amazon CloudWatch RUM app monitors in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_app_monitors2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAppMonitorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAppMonitors2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_app_monitors2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAppMonitorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAppMonitors2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. The default is 50. The maximum that you can specify is 100.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Use the token returned by the previous operation to request the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListAppMonitorsResponse](amazon_cloudwatch/models/list_app_monitors_response.py), [ListAppMonitors2ErrorBody](amazon_cloudwatch/errors/list_app_monitors2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAppMonitorsResponse](amazon_cloudwatch/models/list_app_monitors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAppMonitors2ErrorBody](amazon_cloudwatch/errors/list_app_monitors2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_associated_groups2(resource_arn: str, *, body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAssociatedGroupsResponse, ListAssociatedGroups2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the groups that the specified canary is associated with. The canary that you specify must be in the current Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_associated_groups2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAssociatedGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssociatedGroups2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_associated_groups2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAssociatedGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssociatedGroups2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the canary that you want to view groups for. |
| <code>body</code> | <code>[ResourceGroupsRequest](amazon_cloudwatch/models/resource_groups_request.py) \| [ResourceGroupsRequestDict](amazon_cloudwatch/models/resource_groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListAssociatedGroupsResponse](amazon_cloudwatch/models/list_associated_groups_response.py), [ListAssociatedGroups2ErrorBody](amazon_cloudwatch/errors/list_associated_groups2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAssociatedGroupsResponse](amazon_cloudwatch/models/list_associated_groups_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAssociatedGroups2ErrorBody](amazon_cloudwatch/errors/list_associated_groups2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_attached_links(*, body: ListAttachedLinksRequest | ListAttachedLinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAttachedLinksOutput, ListAttachedLinksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of source account links that are linked to this monitoring account sink. To use this operation, provide the sink ARN. To retrieve a list of sink ARNs, use ListSinks. To find a list of links for one source account, use ListLinks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_attached_links()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAttachedLinksOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachedLinksErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_attached_links()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAttachedLinksOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachedLinksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListAttachedLinksRequest](amazon_cloudwatch/models/list_attached_links_request.py) \| [ListAttachedLinksRequestDict](amazon_cloudwatch/models/list_attached_links_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListAttachedLinksOutput](amazon_cloudwatch/models/list_attached_links_output.py), [ListAttachedLinksErrorBody](amazon_cloudwatch/errors/list_attached_links_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAttachedLinksOutput](amazon_cloudwatch/models/list_attached_links_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAttachedLinksErrorBody](amazon_cloudwatch/errors/list_attached_links_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_audit_findings(start_time: str, end_time: str, *, body: AuditFindingsRequest | AuditFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAuditFindingsOutput, ListAuditFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of audit findings that provide automated analysis of service behavior and root cause analysis. These findings help identify the most significant observations about your services, including performance issues, anomalies, and potential problems. The findings are generated using heuristic algorithms based on established troubleshooting patterns.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_audit_findings("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditFindingsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditFindingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_audit_findings(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditFindingsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_time</code> | <code>str</code> | The start of the time period to retrieve audit findings for. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example, 1698778057 |
| <code>end_time</code> | <code>str</code> | The end of the time period to retrieve audit findings for. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. For example, 1698778057 |
| <code>body</code> | <code>[AuditFindingsRequest](amazon_cloudwatch/models/audit_findings_request.py) \| [AuditFindingsRequestDict](amazon_cloudwatch/models/audit_findings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListAuditFindingsOutput](amazon_cloudwatch/models/list_audit_findings_output.py), [ListAuditFindingsErrorBody](amazon_cloudwatch/errors/list_audit_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAuditFindingsOutput](amazon_cloudwatch/models/list_audit_findings_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAuditFindingsErrorBody](amazon_cloudwatch/errors/list_audit_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_configuration_history(x_amz_target: XAmzTargetListConfigurationHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListConfigurationHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the INFO, WARN, and ERROR events for periodic configuration updates performed by Application Insights. Examples of events represented are: INFO: creating a new alarm or updating an alarm threshold. WARN: alarm not created due to insufficient data points used to predict thresholds. ERROR: alarm not created due to permission errors or exceeding quotas.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_configuration_history(
    XAmzTargetListConfigurationHistory.EC2_WINDOWS_BARLEY_SERVICE_LIST_CONFIGURATION_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfigurationHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_configuration_history(
    XAmzTargetListConfigurationHistory.EC2_WINDOWS_BARLEY_SERVICE_LIST_CONFIGURATION_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfigurationHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListConfigurationHistoryOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_configuration_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListConfigurationHistoryErrorBody](amazon_cloudwatch/errors/list_configuration_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListConfigurationHistoryErrorBody](amazon_cloudwatch/errors/list_configuration_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_entity_events(*, max_results: int | None = None, next_token: str | None = None, body: EventsRequest | EventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEntityEventsOutput, ListEntityEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of change events for a specific entity, such as deployments, configuration changes, or other state-changing activities. This operation helps track the history of changes that may have affected service performance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_entity_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEntityEventsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntityEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_entity_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEntityEventsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntityEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of change events to return in one operation. If you omit this parameter, the default of 50 is used.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Include this value, if it was returned by the previous operation, to get the next set of change events.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[EventsRequest](amazon_cloudwatch/models/events_request.py) \| [EventsRequestDict](amazon_cloudwatch/models/events_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListEntityEventsOutput](amazon_cloudwatch/models/list_entity_events_output.py), [ListEntityEventsErrorBody](amazon_cloudwatch/errors/list_entity_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEntityEventsOutput](amazon_cloudwatch/models/list_entity_events_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEntityEventsErrorBody](amazon_cloudwatch/errors/list_entity_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_group_resources(group_identifier: str, *, body: GroupResourcesRequest | GroupResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGroupResourcesResponse, ListGroupResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns a list of the ARNs of the canaries that are associated with the specified group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_group_resources("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupResourcesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_group_resources("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_identifier</code> | <code>str</code> | Specifies the group to return information for. You can specify the group name, the ARN, or the group ID as the GroupIdentifier. |
| <code>body</code> | <code>[GroupResourcesRequest](amazon_cloudwatch/models/group_resources_request.py) \| [GroupResourcesRequestDict](amazon_cloudwatch/models/group_resources_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListGroupResourcesResponse](amazon_cloudwatch/models/list_group_resources_response.py), [ListGroupResourcesErrorBody](amazon_cloudwatch/errors/list_group_resources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGroupResourcesResponse](amazon_cloudwatch/models/list_group_resources_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGroupResourcesErrorBody](amazon_cloudwatch/errors/list_group_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_grouping_attribute_definitions(*, next_token: str | None = None, aws_account_id: str | None = None, include_linked_accounts: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGroupingAttributeDefinitionsOutput, ListGroupingAttributeDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current grouping configuration for this account, including all custom grouping attribute definitions that have been configured. These definitions determine how services are logically grouped based on telemetry attributes, Amazon Web Services tags, or predefined mappings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_grouping_attribute_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupingAttributeDefinitionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupingAttributeDefinitionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_grouping_attribute_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupingAttributeDefinitionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupingAttributeDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | Include this value, if it was returned by the previous operation, to get the next set of grouping attribute definitions.<br>**Default**: <code>None</code> |
| <code>aws_account_id</code> | <code>str \| None</code> | The Amazon Web Services account ID to retrieve grouping attribute definitions for. Use this when accessing grouping configurations from a different account in cross-account monitoring scenarios.<br>**Default**: <code>None</code> |
| <code>include_linked_accounts</code> | <code>bool \| None</code> | If you are using this operation in a monitoring account, specify true to include grouping attributes from source accounts in the returned data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListGroupingAttributeDefinitionsOutput](amazon_cloudwatch/models/list_grouping_attribute_definitions_output.py), [ListGroupingAttributeDefinitionsErrorBody](amazon_cloudwatch/errors/list_grouping_attribute_definitions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGroupingAttributeDefinitionsOutput](amazon_cloudwatch/models/list_grouping_attribute_definitions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGroupingAttributeDefinitionsErrorBody](amazon_cloudwatch/errors/list_grouping_attribute_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[ApplicationSignalsAccessDeniedException](amazon_cloudwatch/models/application_signals_access_denied_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups2(*, body: GroupsRequest | GroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGroupsResponse, ListGroups2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from all Regions are returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_groups2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroups2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_groups2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroups2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GroupsRequest](amazon_cloudwatch/models/groups_request.py) \| [GroupsRequestDict](amazon_cloudwatch/models/groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListGroupsResponse](amazon_cloudwatch/models/list_groups_response.py), [ListGroups2ErrorBody](amazon_cloudwatch/errors/list_groups2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGroupsResponse](amazon_cloudwatch/models/list_groups_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGroups2ErrorBody](amazon_cloudwatch/errors/list_groups2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_health_events(monitor_name: str, *, start_time: str | None = None, end_time: str | None = None, next_token: str | None = None, max_results: int | None = None, event_status: str | None = None, linked_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListHealthEventsOutput, ListHealthEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all health events for a monitor in Amazon CloudWatch Internet Monitor. Returns information for health events including the event start and end times, and the status. Health events that have start times during the time frame that is requested are not included in the list of health events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_health_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListHealthEventsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListHealthEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_health_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListHealthEventsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListHealthEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor. |
| <code>start_time</code> | <code>str \| None</code> | The time when a health event started.<br>**Default**: <code>None</code> |
| <code>end_time</code> | <code>str \| None</code> | The time when a health event ended. If the health event is still ongoing, then the end time is not set.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. You receive this token from a previous call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The number of health event objects that you want to return with this call.<br>**Default**: <code>None</code> |
| <code>event_status</code> | <code>str \| None</code> | The status of a health event.<br>**Default**: <code>None</code> |
| <code>linked_account_id</code> | <code>str \| None</code> | The account ID for an account that you've set up cross-account sharing for in Amazon CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more information, see Internet Monitor cross-account observability in the Amazon CloudWatch Internet Monitor User Guide.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListHealthEventsOutput](amazon_cloudwatch/models/list_health_events_output.py), [ListHealthEventsErrorBody](amazon_cloudwatch/errors/list_health_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListHealthEventsOutput](amazon_cloudwatch/models/list_health_events_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListHealthEventsErrorBody](amazon_cloudwatch/errors/list_health_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instrumentation_configurations(*, body: ListInstrumentationConfigurationsRequest | ListInstrumentationConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InstrumentationConfigurationsPage, ListInstrumentationConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all active instrumentation configurations for a service and environment. SDKs use this operation to sync configurations and apply client-side filters locally. Include the previous SyncedAt value to perform incremental syncs. When no changes are detected, the response sets Changed to false and omits configuration details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_instrumentation_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InstrumentationConfigurationsPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstrumentationConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_instrumentation_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InstrumentationConfigurationsPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstrumentationConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListInstrumentationConfigurationsRequest](amazon_cloudwatch/models/list_instrumentation_configurations_request.py) \| [ListInstrumentationConfigurationsRequestDict](amazon_cloudwatch/models/list_instrumentation_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[InstrumentationConfigurationsPage](amazon_cloudwatch/models/instrumentation_configurations_page.py), [ListInstrumentationConfigurationsErrorBody](amazon_cloudwatch/errors/list_instrumentation_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InstrumentationConfigurationsPage](amazon_cloudwatch/models/instrumentation_configurations_page.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInstrumentationConfigurationsErrorBody](amazon_cloudwatch/errors/list_instrumentation_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_internet_events(*, next_token: str | None = None, internet_event_max_results: int | None = None, start_time: str | None = None, end_time: str | None = None, event_status: str | None = None, event_type: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInternetEventsOutput, ListInternetEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists internet events that cause performance or availability issues for client locations. Amazon CloudWatch Internet Monitor displays information about recent global health events, called internet events, on a global outages map that is available to all Amazon Web Services customers. You can constrain the list of internet events returned by providing a start time and end time to define a total time frame for events you want to list. Both start time and end time specify the time when an event started. End time is optional. If you don't include it, the default end time is the current time. You can also limit the events returned to a specific status (ACTIVE or RESOLVED) or type (PERFORMANCE or AVAILABILITY).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_internet_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInternetEventsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInternetEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_internet_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInternetEventsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInternetEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results. You receive this token from a previous call.<br>**Default**: <code>None</code> |
| <code>internet_event_max_results</code> | <code>int \| None</code> | The number of query results that you want to return with this call.<br>**Default**: <code>None</code> |
| <code>start_time</code> | <code>str \| None</code> | The start time of the time window that you want to get a list of internet events for.<br>**Default**: <code>None</code> |
| <code>end_time</code> | <code>str \| None</code> | The end time of the time window that you want to get a list of internet events for.<br>**Default**: <code>None</code> |
| <code>event_status</code> | <code>str \| None</code> | The status of an internet event.<br>**Default**: <code>None</code> |
| <code>event_type</code> | <code>str \| None</code> | The type of network impairment.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListInternetEventsOutput](amazon_cloudwatch/models/list_internet_events_output.py), [ListInternetEventsErrorBody](amazon_cloudwatch/errors/list_internet_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInternetEventsOutput](amazon_cloudwatch/models/list_internet_events_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInternetEventsErrorBody](amazon_cloudwatch/errors/list_internet_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_links(*, body: ListLinksRequest | ListLinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLinksOutput, ListLinksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation in a source account to return a list of links to monitoring account sinks that this source account has. To find a list of links for one monitoring account sink, use ListAttachedLinks from within the monitoring account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_links()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLinksOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLinksErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_links()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLinksOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLinksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListLinksRequest](amazon_cloudwatch/models/list_links_request.py) \| [ListLinksRequestDict](amazon_cloudwatch/models/list_links_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListLinksOutput](amazon_cloudwatch/models/list_links_output.py), [ListLinksErrorBody](amazon_cloudwatch/errors/list_links_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLinksOutput](amazon_cloudwatch/models/list_links_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLinksErrorBody](amazon_cloudwatch/errors/list_links_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_log_pattern_sets(x_amz_target: XAmzTargetListLogPatternSetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLogPatternSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the log pattern sets in the specific application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_log_pattern_sets(
    XAmzTargetListLogPatternSets.EC2_WINDOWS_BARLEY_SERVICE_LIST_LOG_PATTERN_SETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogPatternSetsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_log_pattern_sets(
    XAmzTargetListLogPatternSets.EC2_WINDOWS_BARLEY_SERVICE_LIST_LOG_PATTERN_SETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogPatternSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLogPatternSetsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_log_pattern_sets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListLogPatternSetsErrorBody](amazon_cloudwatch/errors/list_log_pattern_sets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLogPatternSetsErrorBody](amazon_cloudwatch/errors/list_log_pattern_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_service_dependencies(start_time: str, end_time: str, *, max_results: int | None = None, next_token: str | None = None, body: ServiceDependenciesRequest | ServiceDependenciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListServiceDependenciesOutput, ListServiceDependenciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of service dependencies of the service that you specify. A dependency is an infrastructure component that an operation of this service connects with. Dependencies can include Amazon Web Services services, Amazon Web Services resources, and third-party services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_service_dependencies("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceDependenciesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceDependenciesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_service_dependencies(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceDependenciesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceDependenciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_time</code> | <code>str</code> | The start of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded to the nearest hour. |
| <code>end_time</code> | <code>str</code> | The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: 1698778057 Your requested end time will be rounded to the nearest hour. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Include this value, if it was returned by the previous operation, to get the next set of service dependencies.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ServiceDependenciesRequest](amazon_cloudwatch/models/service_dependencies_request.py) \| [ServiceDependenciesRequestDict](amazon_cloudwatch/models/service_dependencies_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListServiceDependenciesOutput](amazon_cloudwatch/models/list_service_dependencies_output.py), [ListServiceDependenciesErrorBody](amazon_cloudwatch/errors/list_service_dependencies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListServiceDependenciesOutput](amazon_cloudwatch/models/list_service_dependencies_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListServiceDependenciesErrorBody](amazon_cloudwatch/errors/list_service_dependencies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_service_dependents(start_time: str, end_time: str, *, max_results: int | None = None, next_token: str | None = None, body: ServiceDependentsRequest | ServiceDependentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListServiceDependentsOutput, ListServiceDependentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of dependents that invoked the specified service during the provided time range. Dependents include other services, CloudWatch Synthetics canaries, and clients that are instrumented with CloudWatch RUM app monitors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_service_dependents("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceDependentsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceDependentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_service_dependents(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceDependentsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceDependentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_time</code> | <code>str</code> | The start of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded to the nearest hour. |
| <code>end_time</code> | <code>str</code> | The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded to the nearest hour. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Include this value, if it was returned by the previous operation, to get the next set of service dependents.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ServiceDependentsRequest](amazon_cloudwatch/models/service_dependents_request.py) \| [ServiceDependentsRequestDict](amazon_cloudwatch/models/service_dependents_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListServiceDependentsOutput](amazon_cloudwatch/models/list_service_dependents_output.py), [ListServiceDependentsErrorBody](amazon_cloudwatch/errors/list_service_dependents_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListServiceDependentsOutput](amazon_cloudwatch/models/list_service_dependents_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListServiceDependentsErrorBody](amazon_cloudwatch/errors/list_service_dependents_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_service_level_objective_exclusion_windows(id_: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListServiceLevelObjectiveExclusionWindowsOutput, ListServiceLevelObjectiveExclusionWindowsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all exclusion windows configured for a specific SLO.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_service_level_objective_exclusion_windows("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceLevelObjectiveExclusionWindowsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceLevelObjectiveExclusionWindowsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_service_level_objective_exclusion_windows(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceLevelObjectiveExclusionWindowsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceLevelObjectiveExclusionWindowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the SLO to list exclusion windows for. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Include this value, if it was returned by the previous operation, to get the next set of service level objectives.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListServiceLevelObjectiveExclusionWindowsOutput](amazon_cloudwatch/models/list_service_level_objective_exclusion_windows_output.py), [ListServiceLevelObjectiveExclusionWindowsErrorBody](amazon_cloudwatch/errors/list_service_level_objective_exclusion_windows_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListServiceLevelObjectiveExclusionWindowsOutput](amazon_cloudwatch/models/list_service_level_objective_exclusion_windows_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListServiceLevelObjectiveExclusionWindowsErrorBody](amazon_cloudwatch/errors/list_service_level_objective_exclusion_windows_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_service_level_objectives(*, operation_name: str | None = None, max_results: int | None = None, next_token: str | None = None, include_linked_accounts: bool | None = None, slo_owner_aws_account_id: str | None = None, body: SlosRequest | SlosRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListServiceLevelObjectivesOutput, ListServiceLevelObjectivesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of SLOs created in this account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_service_level_objectives()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceLevelObjectivesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceLevelObjectivesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_service_level_objectives()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceLevelObjectivesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceLevelObjectivesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>operation_name</code> | <code>str \| None</code> | The name of the operation that this SLO is associated with.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Include this value, if it was returned by the previous operation, to get the next set of service level objectives.<br>**Default**: <code>None</code> |
| <code>include_linked_accounts</code> | <code>bool \| None</code> | If you are using this operation in a monitoring account, specify true to include SLO from source accounts in the returned data. When you are monitoring an account, you can use Amazon Web Services account ID in KeyAttribute filter for service source account and SloOwnerawsaccountID for SLO source account with IncludeLinkedAccounts to filter the returned data to only a single source account.<br>**Default**: <code>None</code> |
| <code>slo_owner_aws_account_id</code> | <code>str \| None</code> | SLO's Amazon Web Services account ID.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SlosRequest](amazon_cloudwatch/models/slos_request.py) \| [SlosRequestDict](amazon_cloudwatch/models/slos_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListServiceLevelObjectivesOutput](amazon_cloudwatch/models/list_service_level_objectives_output.py), [ListServiceLevelObjectivesErrorBody](amazon_cloudwatch/errors/list_service_level_objectives_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListServiceLevelObjectivesOutput](amazon_cloudwatch/models/list_service_level_objectives_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListServiceLevelObjectivesErrorBody](amazon_cloudwatch/errors/list_service_level_objectives_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_service_operations(start_time: str, end_time: str, *, max_results: int | None = None, next_token: str | None = None, body: ServiceOperationsRequest | ServiceOperationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListServiceOperationsOutput, ListServiceOperationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the operations of this service that have been discovered by Application Signals. Only the operations that were invoked during the specified time range are returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_service_operations("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceOperationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceOperationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_service_operations(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceOperationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceOperationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_time</code> | <code>str</code> | The start of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded to the nearest hour. |
| <code>end_time</code> | <code>str</code> | The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: 1698778057 Your requested end time will be rounded to the nearest hour. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Include this value, if it was returned by the previous operation, to get the next set of service operations.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ServiceOperationsRequest](amazon_cloudwatch/models/service_operations_request.py) \| [ServiceOperationsRequestDict](amazon_cloudwatch/models/service_operations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListServiceOperationsOutput](amazon_cloudwatch/models/list_service_operations_output.py), [ListServiceOperationsErrorBody](amazon_cloudwatch/errors/list_service_operations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListServiceOperationsOutput](amazon_cloudwatch/models/list_service_operations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListServiceOperationsErrorBody](amazon_cloudwatch/errors/list_service_operations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_service_states(*, body: ServiceStatesRequest | ServiceStatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListServiceStatesOutput, ListServiceStatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the last deployment and other change states of services. This API provides visibility into recent changes that may have affected service performance, helping with troubleshooting and change correlation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_service_states()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceStatesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceStatesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_service_states()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceStatesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceStatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ServiceStatesRequest](amazon_cloudwatch/models/service_states_request.py) \| [ServiceStatesRequestDict](amazon_cloudwatch/models/service_states_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListServiceStatesOutput](amazon_cloudwatch/models/list_service_states_output.py), [ListServiceStatesErrorBody](amazon_cloudwatch/errors/list_service_states_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListServiceStatesOutput](amazon_cloudwatch/models/list_service_states_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListServiceStatesErrorBody](amazon_cloudwatch/errors/list_service_states_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_services(start_time: str, end_time: str, *, max_results: int | None = None, next_token: str | None = None, include_linked_accounts: bool | None = None, aws_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListServicesOutput, ListServicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of services that have been discovered by Application Signals. A service represents a minimum logical and transactional unit that completes a business function. Services are discovered through Application Signals instrumentation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_services("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServicesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServicesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_services("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServicesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_time</code> | <code>str</code> | The start of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded to the nearest hour. |
| <code>end_time</code> | <code>str</code> | The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded to the nearest hour. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Include this value, if it was returned by the previous operation, to get the next set of services.<br>**Default**: <code>None</code> |
| <code>include_linked_accounts</code> | <code>bool \| None</code> | If you are using this operation in a monitoring account, specify true to include services from source accounts in the returned data.<br>**Default**: <code>None</code> |
| <code>aws_account_id</code> | <code>str \| None</code> | Amazon Web Services Account ID.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListServicesOutput](amazon_cloudwatch/models/list_services_output.py), [ListServicesErrorBody](amazon_cloudwatch/errors/list_services_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListServicesOutput](amazon_cloudwatch/models/list_services_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListServicesErrorBody](amazon_cloudwatch/errors/list_services_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sinks(*, body: ListSinksRequest | ListSinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSinksOutput, ListSinksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation in a monitoring account to return the list of sinks created in that account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_sinks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSinksOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSinksErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_sinks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSinksOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSinksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListSinksRequest](amazon_cloudwatch/models/list_sinks_request.py) \| [ListSinksRequestDict](amazon_cloudwatch/models/list_sinks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListSinksOutput](amazon_cloudwatch/models/list_sinks_output.py), [ListSinksErrorBody](amazon_cloudwatch/errors/list_sinks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSinksOutput](amazon_cloudwatch/models/list_sinks_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSinksErrorBody](amazon_cloudwatch/errors/list_sinks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_log_group(x_amz_target: XAmzTargetListTagsLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsLogGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The ListTagsLogGroup operation is on the path to deprecation. We recommend that you use ListTagsForResource instead. Lists the tags for the specified log group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_log_group(
    XAmzTargetListTagsLogGroup.LOGS_20140328_LIST_TAGS_LOG_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsLogGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_log_group(
    XAmzTargetListTagsLogGroup.LOGS_20140328_LIST_TAGS_LOG_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsLogGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsLogGroupOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_tags_log_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListTagsLogGroupErrorBody](amazon_cloudwatch/errors/list_tags_log_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsLogGroupErrorBody](amazon_cloudwatch/errors/list_tags_log_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_bearer_token_authentication(x_amz_target: XAmzTargetPutBearerTokenAuthenticationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutBearerTokenAuthenticationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables or disables bearer token authentication for the specified log group. When enabled on a log group, bearer token authentication is enabled on operations until it is explicitly disabled. For information about the parameters that are common to all actions, see Common Parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_bearer_token_authentication(
    XAmzTargetPutBearerTokenAuthentication.LOGS_20140328_PUT_BEARER_TOKEN_AUTHENTICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutBearerTokenAuthenticationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_bearer_token_authentication(
    XAmzTargetPutBearerTokenAuthentication.LOGS_20140328_PUT_BEARER_TOKEN_AUTHENTICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutBearerTokenAuthenticationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutBearerTokenAuthenticationOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_bearer_token_authentication.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutBearerTokenAuthenticationErrorBody](amazon_cloudwatch/errors/put_bearer_token_authentication_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutBearerTokenAuthenticationErrorBody](amazon_cloudwatch/errors/put_bearer_token_authentication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_destination_policy(x_amz_target: XAmzTargetPutDestinationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutDestinationPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an access policy associated with an existing destination. An access policy is an IAM policy document that is used to authorize claims to register a subscription filter against a given destination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_destination_policy(
    XAmzTargetPutDestinationPolicy.LOGS_20140328_PUT_DESTINATION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDestinationPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_destination_policy(
    XAmzTargetPutDestinationPolicy.LOGS_20140328_PUT_DESTINATION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDestinationPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutDestinationPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_destination_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutDestinationPolicyErrorBody](amazon_cloudwatch/errors/put_destination_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutDestinationPolicyErrorBody](amazon_cloudwatch/errors/put_destination_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_grouping_configuration(*, body: GroupingConfigurationRequest | GroupingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutGroupingConfigurationOutput, PutGroupingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the grouping configuration for this account. This operation allows you to define custom grouping attributes that determine how services are logically grouped based on telemetry attributes, Amazon Web Services tags, or predefined mappings. These grouping attributes can then be used to organize and filter services in the Application Signals console and APIs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_grouping_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutGroupingConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutGroupingConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_grouping_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutGroupingConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutGroupingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GroupingConfigurationRequest](amazon_cloudwatch/models/grouping_configuration_request.py) \| [GroupingConfigurationRequestDict](amazon_cloudwatch/models/grouping_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[PutGroupingConfigurationOutput](amazon_cloudwatch/models/put_grouping_configuration_output.py), [PutGroupingConfigurationErrorBody](amazon_cloudwatch/errors/put_grouping_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutGroupingConfigurationOutput](amazon_cloudwatch/models/put_grouping_configuration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutGroupingConfigurationErrorBody](amazon_cloudwatch/errors/put_grouping_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[ApplicationSignalsAccessDeniedException](amazon_cloudwatch/models/application_signals_access_denied_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_log_events(x_amz_target: XAmzTargetPutLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutLogEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads a batch of log events to the specified log stream. The sequence token is now ignored in PutLogEvents actions. PutLogEvents actions are always accepted and never return InvalidSequenceTokenException or DataAlreadyAcceptedException even if the sequence token is not valid. You can use parallel PutLogEvents actions on the same log stream. The batch of events must satisfy the following constraints: The maximum batch size is 1,048,576 bytes. This size is calculated as the sum of all event messages in UTF-8, plus 26 bytes for each log event. Events more than 2 hours in the future are rejected while processing remaining valid events. Events older than 14 days or preceding the log group's retention period are rejected while processing remaining valid events. The log events in the batch must be in chronological order by their timestamp. The timestamp is the time that the event occurred, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. (In Amazon Web Services Tools for PowerShell and the Amazon Web Services SDK for .NET, the timestamp is specified in .NET format: yyyy-mm-ddThh:mm:ss. For example, 2017-09-15T13:45:30.) A batch of log events in a single request mu

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_log_events(XAmzTargetPutLogEvents.LOGS_20140328_PUT_LOG_EVENTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLogEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_log_events(
    XAmzTargetPutLogEvents.LOGS_20140328_PUT_LOG_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLogEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutLogEventsOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_log_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutLogEventsErrorBody](amazon_cloudwatch/errors/put_log_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutLogEventsErrorBody](amazon_cloudwatch/errors/put_log_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_log_group_deletion_protection(x_amz_target: XAmzTargetPutLogGroupDeletionProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutLogGroupDeletionProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables or disables deletion protection for the specified log group. When enabled on a log group, deletion protection blocks all deletion operations until it is explicitly disabled. For information about the parameters that are common to all actions, see Common Parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_log_group_deletion_protection(
    XAmzTargetPutLogGroupDeletionProtection.LOGS_20140328_PUT_LOG_GROUP_DELETION_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLogGroupDeletionProtectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_log_group_deletion_protection(
    XAmzTargetPutLogGroupDeletionProtection.LOGS_20140328_PUT_LOG_GROUP_DELETION_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLogGroupDeletionProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutLogGroupDeletionProtectionOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_log_group_deletion_protection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutLogGroupDeletionProtectionErrorBody](amazon_cloudwatch/errors/put_log_group_deletion_protection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutLogGroupDeletionProtectionErrorBody](amazon_cloudwatch/errors/put_log_group_deletion_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_retention_policy(x_amz_target: XAmzTargetPutRetentionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRetentionPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the retention of the specified log group. With a retention policy, you can configure the number of days for which to retain log events in the specified log group. Account-level retention policies created with PutAccountPolicy override the retention that you set with PutRetentionPolicy. If an account-level retention policy applies to the log group, this operation succeeds and CloudWatch Logs saves the retention period that you specify, but the retention period from the account-level policy continues to determine when log events in the log group expire. DescribeLogGroups returns the retention period from the policy in retentionInDays and the name of the policy in retentionPolicyName. The retention period that you set with this operation takes effect if the account-level policy no longer applies to the log group. CloudWatch Logs doesn't immediately delete log events when they reach their retention setting. It typically takes up to 72 hours after that before log events are deleted, but in rare situations might take longer. To illustrate, imagine that you change a log group to have a longer retention setting when it contains log events that are past the expiration date, but haven't

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_retention_policy(
    XAmzTargetPutRetentionPolicy.LOGS_20140328_PUT_RETENTION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRetentionPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_retention_policy(
    XAmzTargetPutRetentionPolicy.LOGS_20140328_PUT_RETENTION_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRetentionPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRetentionPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_retention_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutRetentionPolicyErrorBody](amazon_cloudwatch/errors/put_retention_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRetentionPolicyErrorBody](amazon_cloudwatch/errors/put_retention_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_rum_events2(id_: str, *, body: AppmonitorsRequest | AppmonitorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PutRumEvents2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code snippet that RUM generates for you to add to your application includes PutRumEvents operations to send this data to RUM. Each PutRumEvents operation can send a batch of events from one user session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_rum_events2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRumEvents2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_rum_events2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRumEvents2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the app monitor that is sending this data. |
| <code>body</code> | <code>[AppmonitorsRequest](amazon_cloudwatch/models/appmonitors_request.py) \| [AppmonitorsRequestDict](amazon_cloudwatch/models/appmonitors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [PutRumEvents2ErrorBody](amazon_cloudwatch/errors/put_rum_events2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PutRumEvents2ErrorBody](amazon_cloudwatch/errors/put_rum_events2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_sink_policy(*, body: PutSinkPolicyRequest | PutSinkPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutSinkPolicyOutput, PutSinkPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the resource policy that grants permissions to source accounts to link to the monitoring account sink. When you create a sink policy, you can grant permissions to all accounts in an organization or to individual accounts. You can also use a sink policy to limit the types of data that is shared. The six types of services with their respective resource types that you can allow or deny are: Metrics - Specify with AWS::CloudWatch::Metric Log groups - Specify with AWS::Logs::LogGroup Traces - Specify with AWS::XRay::Trace Application Insights - Applications - Specify with AWS::ApplicationInsights::Application Internet Monitor - Specify with AWS::InternetMonitor::Monitor Application Signals - Specify with AWS::ApplicationSignals::Service and AWS::ApplicationSignals::ServiceLevelObjective See the examples in this section to see how to specify permitted source accounts and data types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_sink_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutSinkPolicyOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSinkPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_sink_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutSinkPolicyOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSinkPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutSinkPolicyRequest](amazon_cloudwatch/models/put_sink_policy_request.py) \| [PutSinkPolicyRequestDict](amazon_cloudwatch/models/put_sink_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[PutSinkPolicyOutput](amazon_cloudwatch/models/put_sink_policy_output.py), [PutSinkPolicyErrorBody](amazon_cloudwatch/errors/put_sink_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutSinkPolicyOutput](amazon_cloudwatch/models/put_sink_policy_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutSinkPolicyErrorBody](amazon_cloudwatch/errors/put_sink_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_storage_tier_policy(x_amz_target: XAmzTargetPutStorageTierPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutStorageTierPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the storage tier policy for the account. When you set the storage tier to INTELLIGENT_TIERING, the service automatically moves log data to the most cost-effective storage tier based on access frequency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_storage_tier_policy(
    XAmzTargetPutStorageTierPolicy.LOGS_20140328_PUT_STORAGE_TIER_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutStorageTierPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_storage_tier_policy(
    XAmzTargetPutStorageTierPolicy.LOGS_20140328_PUT_STORAGE_TIER_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutStorageTierPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutStorageTierPolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_storage_tier_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutStorageTierPolicyErrorBody](amazon_cloudwatch/errors/put_storage_tier_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutStorageTierPolicyErrorBody](amazon_cloudwatch/errors/put_storage_tier_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def report_instrumentation_configuration_status(*, body: ReportInstrumentationConfigurationStatusRequest | ReportInstrumentationConfigurationStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ReportInstrumentationConfigurationStatusResponse, ReportInstrumentationConfigurationStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reports the status of one or more instrumentation configurations from SDK instances. Use this to record when configurations become ready, hit errors, become active, or are disabled by limits. Report READY, ERROR, and DISABLED when the status changes. Report ACTIVE periodically (for example, every minute) while instrumentation is running.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.report_instrumentation_configuration_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReportInstrumentationConfigurationStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReportInstrumentationConfigurationStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.report_instrumentation_configuration_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReportInstrumentationConfigurationStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReportInstrumentationConfigurationStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ReportInstrumentationConfigurationStatusRequest](amazon_cloudwatch/models/report_instrumentation_configuration_status_request.py) \| [ReportInstrumentationConfigurationStatusRequestDict](amazon_cloudwatch/models/report_instrumentation_configuration_status_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ReportInstrumentationConfigurationStatusResponse](amazon_cloudwatch/models/report_instrumentation_configuration_status_response.py), [ReportInstrumentationConfigurationStatusErrorBody](amazon_cloudwatch/errors/report_instrumentation_configuration_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ReportInstrumentationConfigurationStatusResponse](amazon_cloudwatch/models/report_instrumentation_configuration_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ReportInstrumentationConfigurationStatusErrorBody](amazon_cloudwatch/errors/report_instrumentation_configuration_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_canary(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StartCanaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to run a canary that has already been created. The frequency of the canary runs is determined by the value of the canary's Schedule. To see a canary's schedule, use GetCanary.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_canary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCanaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_canary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCanaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the canary that you want to run. To find canary names, use DescribeCanaries. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [StartCanaryErrorBody](amazon_cloudwatch/errors/start_canary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StartCanaryErrorBody](amazon_cloudwatch/errors/start_canary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_canary_dry_run(name: str, *, body: CanaryDryRunStartRequest | CanaryDryRunStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartCanaryDryRunResponse, StartCanaryDryRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to start a dry run for a canary that has already been created

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_canary_dry_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartCanaryDryRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCanaryDryRunErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_canary_dry_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartCanaryDryRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCanaryDryRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the canary that you want to dry run. To find canary names, use DescribeCanaries. |
| <code>body</code> | <code>[CanaryDryRunStartRequest](amazon_cloudwatch/models/canary_dry_run_start_request.py) \| [CanaryDryRunStartRequestDict](amazon_cloudwatch/models/canary_dry_run_start_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[StartCanaryDryRunResponse](amazon_cloudwatch/models/start_canary_dry_run_response.py), [StartCanaryDryRunErrorBody](amazon_cloudwatch/errors/start_canary_dry_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartCanaryDryRunResponse](amazon_cloudwatch/models/start_canary_dry_run_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartCanaryDryRunErrorBody](amazon_cloudwatch/errors/start_canary_dry_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 403 | <code>[SyntheticsAccessDeniedException](amazon_cloudwatch/models/synthetics_access_denied_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_discovery(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StartDiscoveryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables this Amazon Web Services account to be able to use CloudWatch Application Signals by creating the AWSServiceRoleForCloudWatchApplicationSignals service-linked role. This service- linked role has the following permissions: xray:GetServiceGraph logs:StartQuery logs:GetQueryResults cloudwatch:GetMetricData cloudwatch:ListMetrics tag:GetResources autoscaling:DescribeAutoScalingGroups A service-linked CloudTrail event channel is created to process CloudTrail events and return change event information. This includes last deployment time, userName, eventName, and other event metadata. After completing this step, you still need to instrument your Java and Python applications to send data to Application Signals. For more information, see Enabling Application Signals.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_discovery()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDiscoveryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_discovery()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDiscoveryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [StartDiscoveryErrorBody](amazon_cloudwatch/errors/start_discovery_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StartDiscoveryErrorBody](amazon_cloudwatch/errors/start_discovery_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[ApplicationSignalsAccessDeniedException](amazon_cloudwatch/models/application_signals_access_denied_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_live_tail(x_amz_target: XAmzTargetStartLiveTailOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartLiveTailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a Live Tail streaming session for one or more log groups. A Live Tail session returns a stream of log events that have been recently ingested in the log groups. For more information, see Use Live Tail to view logs in near real time. The response to this operation is a response stream, over which the server sends live log events and the client receives them. The following objects are sent over the stream: A single LiveTailSessionStart object is sent at the start of the session. Every second, a LiveTailSessionUpdate object is sent. Each of these objects contains an array of the actual log events. If no new log events were ingested in the past second, the LiveTailSessionUpdate object will contain an empty array. The array of log events contained in a LiveTailSessionUpdate can include as many as 500 log events. If the number of log events matching the request exceeds 500 per second, the log events are sampled down to 500 log events to be included in each LiveTailSessionUpdate object. If your client consumes the log events slower than the server produces them, CloudWatch Logs buffers up to 10 LiveTailSessionUpdate events or 5000 log events, after which it starts dropping the olde

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_live_tail(XAmzTargetStartLiveTail.LOGS_20140328_START_LIVE_TAIL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartLiveTailErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_live_tail(
    XAmzTargetStartLiveTail.LOGS_20140328_START_LIVE_TAIL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartLiveTailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartLiveTailOrStr](amazon_cloudwatch/models/enums/x_amz_target_start_live_tail.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [StartLiveTailErrorBody](amazon_cloudwatch/errors/start_live_tail_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartLiveTailErrorBody](amazon_cloudwatch/errors/start_live_tail_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_query(x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log groups or data sources and time range to query and the query string to use. You can query up to 10 data sources in a single query. For more information, see CloudWatch Logs Insights Query Syntax. After you run a query using StartQuery, the query results are stored by CloudWatch Logs. You can use GetQueryResults to retrieve the results of a query, using the queryId that StartQuery returns. Interactive queries started with StartQuery share concurrency limits with automated scheduled query executions. Both types of queries count toward the same regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent slots for interactive queries. To specify the log groups to query, a StartQuery operation must include one of the following: Either exactly one of the following parameters: logGroupName, logGroupNames, or logGroupIdentifiers Or the queryString must include a SOURCE command to select log groups for the query. The SOURCE command can select log groups based on log group name prefix, account ID, and log class, or select data sources us

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_query(XAmzTargetStartQuery.LOGS_20140328_START_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQueryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_query(XAmzTargetStartQuery.LOGS_20140328_START_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartQueryOrStr](amazon_cloudwatch/models/enums/x_amz_target_start_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [StartQueryErrorBody](amazon_cloudwatch/errors/start_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartQueryErrorBody](amazon_cloudwatch/errors/start_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_query_amazon_cloud_watch_operations_api(monitor_name: str, *, body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartQueryOutput, StartQueryAmazonCloudWatchOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query interface. Specify a time period for the data that you want returned by using StartTime and EndTime. You filter the query results to return by providing parameters that you specify with FilterParameters. For more information about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query interface in the Amazon CloudWatch Internet Monitor User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_query_amazon_cloud_watch_operations_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQueryAmazonCloudWatchOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_query_amazon_cloud_watch_operations_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQueryAmazonCloudWatchOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor to query. |
| <code>body</code> | <code>[V20210603MonitorsQueriesRequest](amazon_cloudwatch/models/v20210603_monitors_queries_request.py) \| [V20210603MonitorsQueriesRequestDict](amazon_cloudwatch/models/v20210603_monitors_queries_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[StartQueryOutput](amazon_cloudwatch/models/start_query_output.py), [StartQueryAmazonCloudWatchOperationsApiErrorBody](amazon_cloudwatch/errors/start_query_amazon_cloud_watch_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartQueryOutput](amazon_cloudwatch/models/start_query_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartQueryAmazonCloudWatchOperationsApiErrorBody](amazon_cloudwatch/errors/start_query_amazon_cloud_watch_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_canary(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StopCanaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the canary to prevent all future runs. If the canary is currently running,the run that is in progress completes on its own, publishes metrics, and uploads artifacts, but it is not recorded in Synthetics as a completed run. You can use StartCanary to start it running again with the canary’s current schedule at any point in the future.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_canary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopCanaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_canary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopCanaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the canary that you want to stop. To find the names of your canaries, use ListCanaries. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [StopCanaryErrorBody](amazon_cloudwatch/errors/stop_canary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StopCanaryErrorBody](amazon_cloudwatch/errors/stop_canary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SyntheticsValidationException](amazon_cloudwatch/models/synthetics_validation_exception.py)</code> |
| 404 | <code>[SyntheticsResourceNotFoundException](amazon_cloudwatch/models/synthetics_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_cloudwatch/models/conflict_exception.py)</code> |
| 500 | <code>[SyntheticsInternalServerException](amazon_cloudwatch/models/synthetics_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_query(x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation returns an error indicating that the specified query is not running. This operation can be used to cancel both interactive queries and individual scheduled query executions. When used with scheduled queries, StopQuery cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_query(XAmzTargetStopQuery.LOGS_20140328_STOP_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopQueryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_query(XAmzTargetStopQuery.LOGS_20140328_STOP_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopQueryOrStr](amazon_cloudwatch/models/enums/x_amz_target_stop_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [StopQueryErrorBody](amazon_cloudwatch/errors/stop_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopQueryErrorBody](amazon_cloudwatch/errors/stop_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_query_amazon_cloud_watch_operations_api(monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StopQueryAmazonCloudWatchOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stop a query that is progress for a specific monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_query_amazon_cloud_watch_operations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopQueryAmazonCloudWatchOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_query_amazon_cloud_watch_operations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopQueryAmazonCloudWatchOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor. |
| <code>query_id</code> | <code>str</code> | The ID of the query that you want to stop. A QueryId is an internally-generated identifier for a specific query. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [StopQueryAmazonCloudWatchOperationsApiErrorBody](amazon_cloudwatch/errors/stop_query_amazon_cloud_watch_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StopQueryAmazonCloudWatchOperationsApiErrorBody](amazon_cloudwatch/errors/stop_query_amazon_cloud_watch_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_anomaly(x_amz_target: XAmzTargetUpdateAnomalyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAnomalyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to suppress anomaly detection for a specified anomaly or pattern. If you suppress an anomaly, CloudWatch Logs won't report new occurrences of that anomaly and won't update that anomaly with new data. If you suppress a pattern, CloudWatch Logs won't report any anomalies related to that pattern. You must specify either anomalyId or patternId, but you can't specify both parameters in the same operation. If you have previously used this operation to suppress detection of a pattern or anomaly, you can use it again to cause CloudWatch Logs to end the suppression. To do this, use this operation and specify the anomaly or pattern to stop suppressing, and omit the suppressionType and suppressionPeriod parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_anomaly(XAmzTargetUpdateAnomaly.LOGS_20140328_UPDATE_ANOMALY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnomalyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_anomaly(
    XAmzTargetUpdateAnomaly.LOGS_20140328_UPDATE_ANOMALY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnomalyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAnomalyOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_anomaly.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateAnomalyErrorBody](amazon_cloudwatch/errors/update_anomaly_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAnomalyErrorBody](amazon_cloudwatch/errors/update_anomaly_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_component_configuration(x_amz_target: XAmzTargetUpdateComponentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateComponentConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the monitoring configurations for the component. The configuration input parameter is an escaped JSON of the configuration and should match the schema of what is returned by DescribeComponentConfigurationRecommendation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_component_configuration(
    XAmzTargetUpdateComponentConfiguration.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_COMPONENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateComponentConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_component_configuration(
    XAmzTargetUpdateComponentConfiguration.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_COMPONENT_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateComponentConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateComponentConfigurationOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_component_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateComponentConfigurationErrorBody](amazon_cloudwatch/errors/update_component_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateComponentConfigurationErrorBody](amazon_cloudwatch/errors/update_component_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_delivery_configuration(x_amz_target: XAmzTargetUpdateDeliveryConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDeliveryConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to update the configuration of a delivery to change either the S3 path pattern or the format of the delivered logs. You can't use this operation to change the source or destination of the delivery.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_delivery_configuration(
    XAmzTargetUpdateDeliveryConfiguration.LOGS_20140328_UPDATE_DELIVERY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeliveryConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_delivery_configuration(
    XAmzTargetUpdateDeliveryConfiguration.LOGS_20140328_UPDATE_DELIVERY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeliveryConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDeliveryConfigurationOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_delivery_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateDeliveryConfigurationErrorBody](amazon_cloudwatch/errors/update_delivery_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDeliveryConfigurationErrorBody](amazon_cloudwatch/errors/update_delivery_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_link(*, body: UpdateLinkRequest | UpdateLinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateLinkOutput, UpdateLinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to change what types of data are shared from a source account to its linked monitoring account sink. You can't change the sink or change the monitoring account with this operation. When you update a link, you can optionally specify filters that specify which metric namespaces and which log groups are shared from the source account to the monitoring account. To update the list of tags associated with the sink, use TagResource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateLinkOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLinkErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateLinkOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateLinkRequest](amazon_cloudwatch/models/update_link_request.py) \| [UpdateLinkRequestDict](amazon_cloudwatch/models/update_link_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[UpdateLinkOutput](amazon_cloudwatch/models/update_link_output.py), [UpdateLinkErrorBody](amazon_cloudwatch/errors/update_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateLinkOutput](amazon_cloudwatch/models/update_link_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateLinkErrorBody](amazon_cloudwatch/errors/update_link_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OamInvalidParameterException](amazon_cloudwatch/models/oam_invalid_parameter_exception.py)</code> |
| 404 | <code>[OamResourceNotFoundException](amazon_cloudwatch/models/oam_resource_not_found_exception.py)</code> |
| 500 | <code>[OamInternalServiceFault](amazon_cloudwatch/models/oam_internal_service_fault.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PolicyApi

> Source: [PolicyApi](amazon_cloudwatch/apis/policy_api.py)

<details>
<summary><code>def delete_resource_policy(name: str, *, policy_revision_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteResourcePolicyResponse, DeleteResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association of a resource-based policy from an app monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy_api.with_raw_response.delete_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.policy_api.with_raw_response.delete_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The app monitor that you want to remove the resource policy from. |
| <code>policy_revision_id</code> | <code>str \| None</code> | Specifies a specific policy revision to delete. Provide a PolicyRevisionId to ensure an atomic delete operation. If the revision ID that you provide doesn't match the latest policy revision ID, the request will be rejected with an InvalidPolicyRevisionIdException error.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[DeleteResourcePolicyResponse](amazon_cloudwatch/models/delete_resource_policy_response.py), [DeleteResourcePolicyErrorBody](amazon_cloudwatch/errors/delete_resource_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteResourcePolicyResponse](amazon_cloudwatch/models/delete_resource_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteResourcePolicyErrorBody](amazon_cloudwatch/errors/delete_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidPolicyRevisionIdException](amazon_cloudwatch/models/invalid_policy_revision_id_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[PolicyNotFoundException](amazon_cloudwatch/models/policy_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_policy(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to retrieve information about a resource-based policy that is attached to an app monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy_api.with_raw_response.get_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.policy_api.with_raw_response.get_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the app monitor that is associated with the resource-based policy that you want to view. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetResourcePolicyResponse](amazon_cloudwatch/models/get_resource_policy_response.py), [GetResourcePolicyErrorBody](amazon_cloudwatch/errors/get_resource_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetResourcePolicyResponse](amazon_cloudwatch/models/get_resource_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetResourcePolicyErrorBody](amazon_cloudwatch/errors/get_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RumValidationException](amazon_cloudwatch/models/rum_validation_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[PolicyNotFoundException](amazon_cloudwatch/models/policy_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_policy(name: str, *, body: AppmonitorPolicyRequest | AppmonitorPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RumPutResourcePolicyResponse, PutResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to assign a resource-based policy to a CloudWatch RUM app monitor to control access to it. Each app monitor can have one resource-based policy. The maximum size of the policy is 4 KB. To learn more about using resource policies with RUM, see Using resource-based policies with CloudWatch RUM.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy_api.with_raw_response.put_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RumPutResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.policy_api.with_raw_response.put_resource_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RumPutResourcePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the app monitor that you want to apply this resource-based policy to. To find the names of your app monitors, you can use the ListAppMonitors operation. |
| <code>body</code> | <code>[AppmonitorPolicyRequest](amazon_cloudwatch/models/appmonitor_policy_request.py) \| [AppmonitorPolicyRequestDict](amazon_cloudwatch/models/appmonitor_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[RumPutResourcePolicyResponse](amazon_cloudwatch/models/rum_put_resource_policy_response.py), [PutResourcePolicyErrorBody](amazon_cloudwatch/errors/put_resource_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RumPutResourcePolicyResponse](amazon_cloudwatch/models/rum_put_resource_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutResourcePolicyErrorBody](amazon_cloudwatch/errors/put_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidPolicyRevisionIdException](amazon_cloudwatch/models/invalid_policy_revision_id_exception.py)</code> |
| 403 | <code>[RumAccessDeniedException](amazon_cloudwatch/models/rum_access_denied_exception.py)</code> |
| 404 | <code>[RumResourceNotFoundException](amazon_cloudwatch/models/rum_resource_not_found_exception.py)</code> |
| 409 | <code>[RumConflictException](amazon_cloudwatch/models/rum_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_cloudwatch/models/throttling_exception.py)</code> |
| 500 | <code>[RumInternalServerException](amazon_cloudwatch/models/rum_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProblemApi

> Source: [ProblemApi](amazon_cloudwatch/apis/problem_api.py)

<details>
<summary><code>def describe_problem(x_amz_target: XAmzTargetAmazonCloudWatchProblemApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeProblemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes an application problem.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.problem_api.with_raw_response.describe_problem(
    XAmzTargetAmazonCloudWatchProblemApi.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_PROBLEM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProblemErrorBody
```

**Async**

```python
result = await async_client.problem_api.with_raw_response.describe_problem(
    XAmzTargetAmazonCloudWatchProblemApi.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_PROBLEM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProblemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchProblemApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_problem_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeProblemErrorBody](amazon_cloudwatch/errors/describe_problem_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeProblemErrorBody](amazon_cloudwatch/errors/describe_problem_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_problems(x_amz_target: XAmzTargetListProblemsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListProblemsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the problems with your application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.problem_api.with_raw_response.list_problems(
    XAmzTargetListProblems.EC2_WINDOWS_BARLEY_SERVICE_LIST_PROBLEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProblemsErrorBody
```

**Async**

```python
result = await async_client.problem_api.with_raw_response.list_problems(
    XAmzTargetListProblems.EC2_WINDOWS_BARLEY_SERVICE_LIST_PROBLEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProblemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListProblemsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_problems.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListProblemsErrorBody](amazon_cloudwatch/errors/list_problems_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListProblemsErrorBody](amazon_cloudwatch/errors/list_problems_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_problem(x_amz_target: XAmzTargetUpdateProblemOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProblemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the visibility of the problem or specifies the problem as RESOLVED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.problem_api.with_raw_response.update_problem(
    XAmzTargetUpdateProblem.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_PROBLEM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProblemErrorBody
```

**Async**

```python
result = await async_client.problem_api.with_raw_response.update_problem(
    XAmzTargetUpdateProblem.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_PROBLEM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProblemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProblemOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_problem.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateProblemErrorBody](amazon_cloudwatch/errors/update_problem_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProblemErrorBody](amazon_cloudwatch/errors/update_problem_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Query

> Source: [Query](amazon_cloudwatch/apis/query.py)

<details>
<summary><code>def describe_queries(x_amz_target: XAmzTargetAmazonCloudWatchQueryApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeQueriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of CloudWatch Logs Insights queries that are scheduled, running, or have been run recently in this account. You can request all queries or limit it to queries of a specific log group or queries with a certain status. This operation includes both interactive queries started directly by users and automated queries executed by scheduled query configurations. Scheduled query executions appear in the results alongside manually initiated queries, providing visibility into all query activity in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query.with_raw_response.describe_queries(
    XAmzTargetAmazonCloudWatchQueryApi.LOGS_20140328_DESCRIBE_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeQueriesErrorBody
```

**Async**

```python
result = await async_client.query.with_raw_response.describe_queries(
    XAmzTargetAmazonCloudWatchQueryApi.LOGS_20140328_DESCRIBE_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeQueriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchQueryApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_query_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeQueriesErrorBody](amazon_cloudwatch/errors/describe_queries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeQueriesErrorBody](amazon_cloudwatch/errors/describe_queries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_query2(x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartQuery2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log groups or data sources and time range to query and the query string to use. You can query up to 10 data sources in a single query. For more information, see CloudWatch Logs Insights Query Syntax. After you run a query using StartQuery, the query results are stored by CloudWatch Logs. You can use GetQueryResults to retrieve the results of a query, using the queryId that StartQuery returns. Interactive queries started with StartQuery share concurrency limits with automated scheduled query executions. Both types of queries count toward the same regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent slots for interactive queries. To specify the log groups to query, a StartQuery operation must include one of the following: Either exactly one of the following parameters: logGroupName, logGroupNames, or logGroupIdentifiers Or the queryString must include a SOURCE command to select log groups for the query. The SOURCE command can select log groups based on log group name prefix, account ID, and log class, or select data sources us

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query.with_raw_response.start_query2(XAmzTargetStartQuery.LOGS_20140328_START_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQuery2ErrorBody
```

**Async**

```python
result = await async_client.query.with_raw_response.start_query2(XAmzTargetStartQuery.LOGS_20140328_START_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQuery2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartQueryOrStr](amazon_cloudwatch/models/enums/x_amz_target_start_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [StartQuery2ErrorBody](amazon_cloudwatch/errors/start_query2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartQuery2ErrorBody](amazon_cloudwatch/errors/start_query2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_query_amazon_cloud_watch_query_api(monitor_name: str, *, body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartQueryOutput, StartQueryAmazonCloudWatchQueryApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query interface. Specify a time period for the data that you want returned by using StartTime and EndTime. You filter the query results to return by providing parameters that you specify with FilterParameters. For more information about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query interface in the Amazon CloudWatch Internet Monitor User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query.with_raw_response.start_query_amazon_cloud_watch_query_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQueryAmazonCloudWatchQueryApiErrorBody
```

**Async**

```python
result = await async_client.query.with_raw_response.start_query_amazon_cloud_watch_query_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartQueryAmazonCloudWatchQueryApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor to query. |
| <code>body</code> | <code>[V20210603MonitorsQueriesRequest](amazon_cloudwatch/models/v20210603_monitors_queries_request.py) \| [V20210603MonitorsQueriesRequestDict](amazon_cloudwatch/models/v20210603_monitors_queries_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[StartQueryOutput](amazon_cloudwatch/models/start_query_output.py), [StartQueryAmazonCloudWatchQueryApiErrorBody](amazon_cloudwatch/errors/start_query_amazon_cloud_watch_query_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartQueryOutput](amazon_cloudwatch/models/start_query_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartQueryAmazonCloudWatchQueryApiErrorBody](amazon_cloudwatch/errors/start_query_amazon_cloud_watch_query_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_query2(x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopQuery2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation returns an error indicating that the specified query is not running. This operation can be used to cancel both interactive queries and individual scheduled query executions. When used with scheduled queries, StopQuery cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query.with_raw_response.stop_query2(XAmzTargetStopQuery.LOGS_20140328_STOP_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopQuery2ErrorBody
```

**Async**

```python
result = await async_client.query.with_raw_response.stop_query2(XAmzTargetStopQuery.LOGS_20140328_STOP_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopQuery2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopQueryOrStr](amazon_cloudwatch/models/enums/x_amz_target_stop_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [StopQuery2ErrorBody](amazon_cloudwatch/errors/stop_query2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopQuery2ErrorBody](amazon_cloudwatch/errors/stop_query2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_query_amazon_cloud_watch_query_api(monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StopQueryAmazonCloudWatchQueryApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stop a query that is progress for a specific monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query.with_raw_response.stop_query_amazon_cloud_watch_query_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopQueryAmazonCloudWatchQueryApiErrorBody
```

**Async**

```python
result = await async_client.query.with_raw_response.stop_query_amazon_cloud_watch_query_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopQueryAmazonCloudWatchQueryApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_name</code> | <code>str</code> | The name of the monitor. |
| <code>query_id</code> | <code>str</code> | The ID of the query that you want to stop. A QueryId is an internally-generated identifier for a specific query. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [StopQueryAmazonCloudWatchQueryApiErrorBody](amazon_cloudwatch/errors/stop_query_amazon_cloud_watch_query_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StopQueryAmazonCloudWatchQueryApiErrorBody](amazon_cloudwatch/errors/stop_query_amazon_cloud_watch_query_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_cloudwatch/models/access_denied_exception.py)</code> |
| 429 | <code>[InternetmonitorThrottlingException](amazon_cloudwatch/models/internetmonitor_throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_cloudwatch/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## QueryDefinitionApi

> Source: [QueryDefinitionApi](amazon_cloudwatch/apis/query_definition_api.py)

<details>
<summary><code>def delete_query_definition(x_amz_target: XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteQueryDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a saved CloudWatch Logs Insights query definition. A query definition contains details about a saved CloudWatch Logs Insights query. Each DeleteQueryDefinition operation can delete one query definition. You must have the logs:DeleteQueryDefinition permission to be able to perform this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_definition_api.with_raw_response.delete_query_definition(
    XAmzTargetAmazonCloudWatchQueryDefinitionApi.LOGS_20140328_DELETE_QUERY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteQueryDefinitionErrorBody
```

**Async**

```python
result = await async_client.query_definition_api.with_raw_response.delete_query_definition(
    XAmzTargetAmazonCloudWatchQueryDefinitionApi.LOGS_20140328_DELETE_QUERY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteQueryDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_query_definition_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteQueryDefinitionErrorBody](amazon_cloudwatch/errors/delete_query_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteQueryDefinitionErrorBody](amazon_cloudwatch/errors/delete_query_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_query_definitions(x_amz_target: XAmzTargetDescribeQueryDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeQueryDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation returns a paginated list of your saved CloudWatch Logs Insights query definitions. You can retrieve query definitions from the current account or from a source account that is linked to the current account. You can use the queryDefinitionNamePrefix parameter to limit the results to only the query definitions that have names that start with a certain string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_definition_api.with_raw_response.describe_query_definitions(
    XAmzTargetDescribeQueryDefinitions.LOGS_20140328_DESCRIBE_QUERY_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeQueryDefinitionsErrorBody
```

**Async**

```python
result = await async_client.query_definition_api.with_raw_response.describe_query_definitions(
    XAmzTargetDescribeQueryDefinitions.LOGS_20140328_DESCRIBE_QUERY_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeQueryDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeQueryDefinitionsOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_query_definitions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeQueryDefinitionsErrorBody](amazon_cloudwatch/errors/describe_query_definitions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeQueryDefinitionsErrorBody](amazon_cloudwatch/errors/describe_query_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_query_definition(x_amz_target: XAmzTargetPutQueryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutQueryDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a query definition for CloudWatch Logs Insights. For more information, see Analyzing Log Data with CloudWatch Logs Insights. To update a query definition, specify its queryDefinitionId in your request. The values of name, queryString, and logGroupNames are changed to the values that you specify in your update operation. No current values are retained from the current query definition. For example, imagine updating a current query definition that includes log groups. If you don't specify the logGroupNames parameter in your update operation, the query definition changes to contain no log groups. You must have the logs:PutQueryDefinition permission to be able to perform this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_definition_api.with_raw_response.put_query_definition(
    XAmzTargetPutQueryDefinition.LOGS_20140328_PUT_QUERY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutQueryDefinitionErrorBody
```

**Async**

```python
result = await async_client.query_definition_api.with_raw_response.put_query_definition(
    XAmzTargetPutQueryDefinition.LOGS_20140328_PUT_QUERY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutQueryDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutQueryDefinitionOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_query_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutQueryDefinitionErrorBody](amazon_cloudwatch/errors/put_query_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutQueryDefinitionErrorBody](amazon_cloudwatch/errors/put_query_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResourceMetricsConfigurationApi

> Source: [ResourceMetricsConfigurationApi](amazon_cloudwatch/apis/resource_metrics_configuration_api.py)

<details>
<summary><code>def create_resource_metrics_configuration(x_amz_target: XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateResourceMetricsConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a resource metrics configuration for an Amazon Web Services resource. After you create a configuration, Amazon CloudWatch collects detailed metrics for that resource. Each Amazon Web Services resource can have only one resource metrics configuration. If a configuration already exists for the specified resource ARN, this operation returns a ConflictException. To modify an existing configuration, use UpdateResourceMetricsConfiguration. If the Amazon Web Services resource that you specify in ResourceArn does not exist, this operation returns a ResourceNotFoundException. Verify that the resource ARN is correct and that the resource exists before you retry the request. To create a resource metrics configuration, you must have the cloudwatch:CreateResourceMetricsConfiguration permission. For information about scoping this permission to specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_metrics_configuration_api.with_raw_response.create_resource_metrics_configuration(
    XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApi.GRANITE_SERVICE_VERSION20100801_CREATE_RESOURCE_METRICS_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceMetricsConfigurationErrorBody
```

**Async**

```python
result = await async_client.resource_metrics_configuration_api.with_raw_response.create_resource_metrics_configuration(
    XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApi.GRANITE_SERVICE_VERSION20100801_CREATE_RESOURCE_METRICS_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceMetricsConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_resource_metrics_configuration_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateResourceMetricsConfigurationErrorBody](amazon_cloudwatch/errors/create_resource_metrics_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateResourceMetricsConfigurationErrorBody](amazon_cloudwatch/errors/create_resource_metrics_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resource_metrics_configuration(x_amz_target: XAmzTargetDeleteResourceMetricsConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourceMetricsConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the resource metrics configuration for an Amazon Web Services resource. After you delete the configuration, Amazon CloudWatch stops collecting detailed metrics for the resource. Metric data that Amazon CloudWatch already collected for the resource is not deleted. This operation returns a ResourceNotFoundException if no resource metrics configuration exists for the specified resource ARN. Verify that the resource ARN is correct. To delete a resource metrics configuration, you must have the cloudwatch:DeleteResourceMetricsConfiguration permission. For information about scoping this permission to specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_metrics_configuration_api.with_raw_response.delete_resource_metrics_configuration(
    XAmzTargetDeleteResourceMetricsConfiguration.GRANITE_SERVICE_VERSION20100801_DELETE_RESOURCE_METRICS_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceMetricsConfigurationErrorBody
```

**Async**

```python
result = await async_client.resource_metrics_configuration_api.with_raw_response.delete_resource_metrics_configuration(
    XAmzTargetDeleteResourceMetricsConfiguration.GRANITE_SERVICE_VERSION20100801_DELETE_RESOURCE_METRICS_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceMetricsConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteResourceMetricsConfigurationOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_resource_metrics_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteResourceMetricsConfigurationErrorBody](amazon_cloudwatch/errors/delete_resource_metrics_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourceMetricsConfigurationErrorBody](amazon_cloudwatch/errors/delete_resource_metrics_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_metrics_configuration(x_amz_target: XAmzTargetGetResourceMetricsConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResourceMetricsConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the current resource metrics configuration for an Amazon Web Services resource. The response includes the resource ARN, any metric selections, and the times at which the configuration was created and last updated. This operation returns a ResourceNotFoundException if no resource metrics configuration exists for the specified resource ARN. To create a configuration, use CreateResourceMetricsConfiguration. To retrieve a resource metrics configuration, you must have the cloudwatch:GetResourceMetricsConfiguration permission. For information about scoping this permission to specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_metrics_configuration_api.with_raw_response.get_resource_metrics_configuration(
    XAmzTargetGetResourceMetricsConfiguration.GRANITE_SERVICE_VERSION20100801_GET_RESOURCE_METRICS_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceMetricsConfigurationErrorBody
```

**Async**

```python
result = await async_client.resource_metrics_configuration_api.with_raw_response.get_resource_metrics_configuration(
    XAmzTargetGetResourceMetricsConfiguration.GRANITE_SERVICE_VERSION20100801_GET_RESOURCE_METRICS_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceMetricsConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetResourceMetricsConfigurationOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_resource_metrics_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetResourceMetricsConfigurationErrorBody](amazon_cloudwatch/errors/get_resource_metrics_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResourceMetricsConfigurationErrorBody](amazon_cloudwatch/errors/get_resource_metrics_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_resource_metrics_configuration(x_amz_target: XAmzTargetUpdateResourceMetricsConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateResourceMetricsConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the resource metrics configuration for an Amazon Web Services resource. The MetricSelections value that you provide replaces any existing metric selections for the resource; it is not merged with them. If you omit MetricSelections, Amazon CloudWatch removes any existing metric selection filter and collects all available detailed metrics for the resource. This operation returns a ResourceNotFoundException if no resource metrics configuration exists for the specified resource ARN. To create a configuration, use CreateResourceMetricsConfiguration. To update a resource metrics configuration, you must have the cloudwatch:UpdateResourceMetricsConfiguration permission. For information about scoping this permission to specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_metrics_configuration_api.with_raw_response.update_resource_metrics_configuration(
    XAmzTargetUpdateResourceMetricsConfiguration.GRANITE_SERVICE_VERSION20100801_UPDATE_RESOURCE_METRICS_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceMetricsConfigurationErrorBody
```

**Async**

```python
result = await async_client.resource_metrics_configuration_api.with_raw_response.update_resource_metrics_configuration(
    XAmzTargetUpdateResourceMetricsConfiguration.GRANITE_SERVICE_VERSION20100801_UPDATE_RESOURCE_METRICS_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceMetricsConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateResourceMetricsConfigurationOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_resource_metrics_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateResourceMetricsConfigurationErrorBody](amazon_cloudwatch/errors/update_resource_metrics_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateResourceMetricsConfigurationErrorBody](amazon_cloudwatch/errors/update_resource_metrics_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResourcePolicyApi

> Source: [ResourcePolicyApi](amazon_cloudwatch/apis/resource_policy_api.py)

<details>
<summary><code>def delete_resource_policy2(x_amz_target: XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourcePolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a resource policy from this account. This revokes the access of the identities in that policy to put log events to this account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policy_api.with_raw_response.delete_resource_policy2(
    XAmzTargetAmazonCloudWatchResourcePolicyApi.LOGS_20140328_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicy2ErrorBody
```

**Async**

```python
result = await async_client.resource_policy_api.with_raw_response.delete_resource_policy2(
    XAmzTargetAmazonCloudWatchResourcePolicyApi.LOGS_20140328_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_resource_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteResourcePolicy2ErrorBody](amazon_cloudwatch/errors/delete_resource_policy2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourcePolicy2ErrorBody](amazon_cloudwatch/errors/delete_resource_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_resource_policies(x_amz_target: XAmzTargetDescribeResourcePoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeResourcePoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the resource policies in this account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policy_api.with_raw_response.describe_resource_policies(
    XAmzTargetDescribeResourcePolicies.LOGS_20140328_DESCRIBE_RESOURCE_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourcePoliciesErrorBody
```

**Async**

```python
result = await async_client.resource_policy_api.with_raw_response.describe_resource_policies(
    XAmzTargetDescribeResourcePolicies.LOGS_20140328_DESCRIBE_RESOURCE_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourcePoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeResourcePoliciesOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_resource_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeResourcePoliciesErrorBody](amazon_cloudwatch/errors/describe_resource_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeResourcePoliciesErrorBody](amazon_cloudwatch/errors/describe_resource_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_policy2(x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutResourcePolicy2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a resource policy allowing other Amazon Web Services services to put log events to this account, such as Amazon Route 53. This API has the following restrictions: Supported actions - Policy only supports logs:PutLogEvents and logs:CreateLogStream actions Supported principals - Policy only applies when operations are invoked by Amazon Web Services service principals (not IAM users, roles, or cross-account principals) Policy limits - An account can have a maximum of 10 policies without resourceARN and one per LogGroup resourceARN Resource policies with actions invoked by non-Amazon Web Services service principals (such as IAM users, roles, or other Amazon Web Services accounts) will not be enforced. For access control involving these principals, use the IAM policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policy_api.with_raw_response.put_resource_policy2(
    XAmzTargetPutResourcePolicy.LOGS_20140328_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicy2ErrorBody
```

**Async**

```python
result = await async_client.resource_policy_api.with_raw_response.put_resource_policy2(
    XAmzTargetPutResourcePolicy.LOGS_20140328_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicy2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutResourcePolicyOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutResourcePolicy2ErrorBody](amazon_cloudwatch/errors/put_resource_policy2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutResourcePolicy2ErrorBody](amazon_cloudwatch/errors/put_resource_policy2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ScheduledQuery

> Source: [ScheduledQuery](amazon_cloudwatch/apis/scheduled_query.py)

<details>
<summary><code>def create_scheduled_query(x_amz_target: XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateScheduledQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a scheduled query that runs CloudWatch Logs Insights queries at regular intervals. Scheduled queries enable proactive monitoring by automatically executing queries to detect patterns and anomalies in your log data. Query results can be delivered to Amazon S3 for analysis or further processing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_query.with_raw_response.create_scheduled_query(
    XAmzTargetAmazonCloudWatchScheduledQueryApi.LOGS_20140328_CREATE_SCHEDULED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateScheduledQueryErrorBody
```

**Async**

```python
result = await async_client.scheduled_query.with_raw_response.create_scheduled_query(
    XAmzTargetAmazonCloudWatchScheduledQueryApi.LOGS_20140328_CREATE_SCHEDULED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateScheduledQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_scheduled_query_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [CreateScheduledQueryErrorBody](amazon_cloudwatch/errors/create_scheduled_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateScheduledQueryErrorBody](amazon_cloudwatch/errors/create_scheduled_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_scheduled_query(x_amz_target: XAmzTargetDeleteScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteScheduledQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a scheduled query and stops all future executions. This operation also removes any configured actions and associated resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_query.with_raw_response.delete_scheduled_query(
    XAmzTargetDeleteScheduledQuery.LOGS_20140328_DELETE_SCHEDULED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScheduledQueryErrorBody
```

**Async**

```python
result = await async_client.scheduled_query.with_raw_response.delete_scheduled_query(
    XAmzTargetDeleteScheduledQuery.LOGS_20140328_DELETE_SCHEDULED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScheduledQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteScheduledQueryOrStr](amazon_cloudwatch/models/enums/x_amz_target_delete_scheduled_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteScheduledQueryErrorBody](amazon_cloudwatch/errors/delete_scheduled_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteScheduledQueryErrorBody](amazon_cloudwatch/errors/delete_scheduled_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_scheduled_query(x_amz_target: XAmzTargetGetScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetScheduledQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about a specific scheduled query, including its configuration, execution status, and metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_query.with_raw_response.get_scheduled_query(
    XAmzTargetGetScheduledQuery.LOGS_20140328_GET_SCHEDULED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScheduledQueryErrorBody
```

**Async**

```python
result = await async_client.scheduled_query.with_raw_response.get_scheduled_query(
    XAmzTargetGetScheduledQuery.LOGS_20140328_GET_SCHEDULED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScheduledQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetScheduledQueryOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_scheduled_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetScheduledQueryErrorBody](amazon_cloudwatch/errors/get_scheduled_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetScheduledQueryErrorBody](amazon_cloudwatch/errors/get_scheduled_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_scheduled_queries(x_amz_target: XAmzTargetListScheduledQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListScheduledQueriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all scheduled queries in your account and region. You can filter results by state to show only enabled or disabled queries.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_query.with_raw_response.list_scheduled_queries(
    XAmzTargetListScheduledQueries.LOGS_20140328_LIST_SCHEDULED_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListScheduledQueriesErrorBody
```

**Async**

```python
result = await async_client.scheduled_query.with_raw_response.list_scheduled_queries(
    XAmzTargetListScheduledQueries.LOGS_20140328_LIST_SCHEDULED_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListScheduledQueriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListScheduledQueriesOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_scheduled_queries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListScheduledQueriesErrorBody](amazon_cloudwatch/errors/list_scheduled_queries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListScheduledQueriesErrorBody](amazon_cloudwatch/errors/list_scheduled_queries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_scheduled_query(x_amz_target: XAmzTargetUpdateScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateScheduledQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing scheduled query with new configuration. This operation uses PUT semantics, allowing modification of query parameters, schedule, and destinations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_query.with_raw_response.update_scheduled_query(
    XAmzTargetUpdateScheduledQuery.LOGS_20140328_UPDATE_SCHEDULED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScheduledQueryErrorBody
```

**Async**

```python
result = await async_client.scheduled_query.with_raw_response.update_scheduled_query(
    XAmzTargetUpdateScheduledQuery.LOGS_20140328_UPDATE_SCHEDULED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScheduledQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateScheduledQueryOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_scheduled_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateScheduledQueryErrorBody](amazon_cloudwatch/errors/update_scheduled_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateScheduledQueryErrorBody](amazon_cloudwatch/errors/update_scheduled_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Slo

> Source: [Slo](amazon_cloudwatch/apis/slo.py)

<details>
<summary><code>def create_service_level_objective(*, body: SloRequest | SloRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateServiceLevelObjectiveOutput, CreateServiceLevelObjectiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a service level objective (SLO), which can help you ensure that your critical business operations are meeting customer expectations. Use SLOs to set and track specific target levels for the reliability and availability of your applications and services. SLOs use service level indicators (SLIs) to calculate whether the application is performing at the level that you want. Create an SLO to set a target for a service or operation’s availability or latency. CloudWatch measures this target frequently you can find whether it has been breached. The target performance quality that is defined for an SLO is the attainment goal. You can set SLO targets for your applications that are discovered by Application Signals, using critical metrics such as latency and availability. You can also set SLOs against any CloudWatch metric or math expression that produces a time series. You can't create an SLO for a service operation that was discovered by Application Signals until after that operation has reported standard metrics to Application Signals. When you create an SLO, you specify whether it is a period-based SLO or a request-based SLO. Each type of SLO has a different way of evaluating you

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.slo.with_raw_response.create_service_level_objective()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateServiceLevelObjectiveOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceLevelObjectiveErrorBody
```

**Async**

```python
result = await async_client.slo.with_raw_response.create_service_level_objective()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateServiceLevelObjectiveOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceLevelObjectiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SloRequest](amazon_cloudwatch/models/slo_request.py) \| [SloRequestDict](amazon_cloudwatch/models/slo_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[CreateServiceLevelObjectiveOutput](amazon_cloudwatch/models/create_service_level_objective_output.py), [CreateServiceLevelObjectiveErrorBody](amazon_cloudwatch/errors/create_service_level_objective_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateServiceLevelObjectiveOutput](amazon_cloudwatch/models/create_service_level_objective_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateServiceLevelObjectiveErrorBody](amazon_cloudwatch/errors/create_service_level_objective_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 402 | <code>[ApplicationSignalsServiceQuotaExceededException](amazon_cloudwatch/models/application_signals_service_quota_exceeded_exception.py)</code> |
| 403 | <code>[ApplicationSignalsAccessDeniedException](amazon_cloudwatch/models/application_signals_access_denied_exception.py)</code> |
| 409 | <code>[ApplicationSignalsConflictException](amazon_cloudwatch/models/application_signals_conflict_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_service_level_objective(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteServiceLevelObjectiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified service level objective.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.slo.with_raw_response.delete_service_level_objective("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceLevelObjectiveErrorBody
```

**Async**

```python
result = await async_client.slo.with_raw_response.delete_service_level_objective("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceLevelObjectiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ARN or name of the service level objective to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteServiceLevelObjectiveErrorBody](amazon_cloudwatch/errors/delete_service_level_objective_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteServiceLevelObjectiveErrorBody](amazon_cloudwatch/errors/delete_service_level_objective_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service_level_objective(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetServiceLevelObjectiveOutput, GetServiceLevelObjectiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one SLO created in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.slo.with_raw_response.get_service_level_objective("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetServiceLevelObjectiveOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceLevelObjectiveErrorBody
```

**Async**

```python
result = await async_client.slo.with_raw_response.get_service_level_objective("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetServiceLevelObjectiveOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceLevelObjectiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ARN or name of the SLO that you want to retrieve information about. You can find the ARNs of SLOs by using the ListServiceLevelObjectives operation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[GetServiceLevelObjectiveOutput](amazon_cloudwatch/models/get_service_level_objective_output.py), [GetServiceLevelObjectiveErrorBody](amazon_cloudwatch/errors/get_service_level_objective_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetServiceLevelObjectiveOutput](amazon_cloudwatch/models/get_service_level_objective_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetServiceLevelObjectiveErrorBody](amazon_cloudwatch/errors/get_service_level_objective_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_service_level_objectives2(*, operation_name: str | None = None, max_results: int | None = None, next_token: str | None = None, include_linked_accounts: bool | None = None, slo_owner_aws_account_id: str | None = None, body: SlosRequest | SlosRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListServiceLevelObjectivesOutput, ListServiceLevelObjectives2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of SLOs created in this account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.slo.with_raw_response.list_service_level_objectives2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceLevelObjectivesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceLevelObjectives2ErrorBody
```

**Async**

```python
result = await async_client.slo.with_raw_response.list_service_level_objectives2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListServiceLevelObjectivesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceLevelObjectives2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>operation_name</code> | <code>str \| None</code> | The name of the operation that this SLO is associated with.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in one operation. If you omit this parameter, the default of 50 is used.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Include this value, if it was returned by the previous operation, to get the next set of service level objectives.<br>**Default**: <code>None</code> |
| <code>include_linked_accounts</code> | <code>bool \| None</code> | If you are using this operation in a monitoring account, specify true to include SLO from source accounts in the returned data. When you are monitoring an account, you can use Amazon Web Services account ID in KeyAttribute filter for service source account and SloOwnerawsaccountID for SLO source account with IncludeLinkedAccounts to filter the returned data to only a single source account.<br>**Default**: <code>None</code> |
| <code>slo_owner_aws_account_id</code> | <code>str \| None</code> | SLO's Amazon Web Services account ID.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SlosRequest](amazon_cloudwatch/models/slos_request.py) \| [SlosRequestDict](amazon_cloudwatch/models/slos_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[ListServiceLevelObjectivesOutput](amazon_cloudwatch/models/list_service_level_objectives_output.py), [ListServiceLevelObjectives2ErrorBody](amazon_cloudwatch/errors/list_service_level_objectives2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListServiceLevelObjectivesOutput](amazon_cloudwatch/models/list_service_level_objectives_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListServiceLevelObjectives2ErrorBody](amazon_cloudwatch/errors/list_service_level_objectives2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_service_level_objective(id_: str, *, body: SloRequestUpdateServiceLevelObjective | SloRequestUpdateServiceLevelObjectiveDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateServiceLevelObjectiveOutput, UpdateServiceLevelObjectiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing service level objective (SLO). If you omit parameters, the previous values of those parameters are retained. You cannot change from a period-based SLO to a request-based SLO, or change from a request-based SLO to a period-based SLO.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.slo.with_raw_response.update_service_level_objective("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateServiceLevelObjectiveOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceLevelObjectiveErrorBody
```

**Async**

```python
result = await async_client.slo.with_raw_response.update_service_level_objective("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateServiceLevelObjectiveOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceLevelObjectiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The Amazon Resource Name (ARN) or name of the service level objective that you want to update. |
| <code>body</code> | <code>[SloRequestUpdateServiceLevelObjective](amazon_cloudwatch/models/slo_request_update_service_level_objective.py) \| [SloRequestUpdateServiceLevelObjectiveDict](amazon_cloudwatch/models/slo_request_update_service_level_objective.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;[UpdateServiceLevelObjectiveOutput](amazon_cloudwatch/models/update_service_level_objective_output.py), [UpdateServiceLevelObjectiveErrorBody](amazon_cloudwatch/errors/update_service_level_objective_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateServiceLevelObjectiveOutput](amazon_cloudwatch/models/update_service_level_objective_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateServiceLevelObjectiveErrorBody](amazon_cloudwatch/errors/update_service_level_objective_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_cloudwatch/models/validation_exception.py)</code> |
| 404 | <code>[ApplicationSignalsResourceNotFoundException](amazon_cloudwatch/models/application_signals_resource_not_found_exception.py)</code> |
| 429 | <code>[ApplicationSignalsThrottlingException](amazon_cloudwatch/models/application_signals_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SourceApi

> Source: [SourceApi](amazon_cloudwatch/apis/source_api.py)

<details>
<summary><code>def associate_source_to_s3_table_integration(x_amz_target: XAmzTargetAmazonCloudWatchSourceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateSourceToS3TableIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a data source with an S3 Table Integration for query access in the 'logs' namespace. This enables querying log data using analytics engines that support Iceberg such as Amazon Athena, Amazon Redshift, and Apache Spark.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.source_api.with_raw_response.associate_source_to_s3_table_integration(
    XAmzTargetAmazonCloudWatchSourceApi.LOGS_20140328_ASSOCIATE_SOURCE_TO_S3_TABLE_INTEGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateSourceToS3TableIntegrationErrorBody
```

**Async**

```python
result = await async_client.source_api.with_raw_response.associate_source_to_s3_table_integration(
    XAmzTargetAmazonCloudWatchSourceApi.LOGS_20140328_ASSOCIATE_SOURCE_TO_S3_TABLE_INTEGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateSourceToS3TableIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchSourceApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_source_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [AssociateSourceToS3TableIntegrationErrorBody](amazon_cloudwatch/errors/associate_source_to_s3_table_integration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateSourceToS3TableIntegrationErrorBody](amazon_cloudwatch/errors/associate_source_to_s3_table_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_source_from_s3_table_integration(x_amz_target: XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateSourceFromS3TableIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a data source from an S3 Table Integration, removing query access and deleting all associated data from the integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.source_api.with_raw_response.disassociate_source_from_s3_table_integration(
    XAmzTargetDisassociateSourceFromS3TableIntegration.LOGS_20140328_DISASSOCIATE_SOURCE_FROM_S3_TABLE_INTEGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateSourceFromS3TableIntegrationErrorBody
```

**Async**

```python
result = await async_client.source_api.with_raw_response.disassociate_source_from_s3_table_integration(
    XAmzTargetDisassociateSourceFromS3TableIntegration.LOGS_20140328_DISASSOCIATE_SOURCE_FROM_S3_TABLE_INTEGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateSourceFromS3TableIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr](amazon_cloudwatch/models/enums/x_amz_target_disassociate_source_from_s3_table_integration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DisassociateSourceFromS3TableIntegrationErrorBody](amazon_cloudwatch/errors/disassociate_source_from_s3_table_integration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateSourceFromS3TableIntegrationErrorBody](amazon_cloudwatch/errors/disassociate_source_from_s3_table_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sources_for_s3_table_integration(x_amz_target: XAmzTargetListSourcesForS3TableIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSourcesForS3TableIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of data source associations for a specified S3 Table Integration, showing which data sources are currently associated for query access.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.source_api.with_raw_response.list_sources_for_s3_table_integration(
    XAmzTargetListSourcesForS3TableIntegration.LOGS_20140328_LIST_SOURCES_FOR_S3_TABLE_INTEGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSourcesForS3TableIntegrationErrorBody
```

**Async**

```python
result = await async_client.source_api.with_raw_response.list_sources_for_s3_table_integration(
    XAmzTargetListSourcesForS3TableIntegration.LOGS_20140328_LIST_SOURCES_FOR_S3_TABLE_INTEGRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSourcesForS3TableIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSourcesForS3TableIntegrationOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_sources_for_s3_table_integration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListSourcesForS3TableIntegrationErrorBody](amazon_cloudwatch/errors/list_sources_for_s3_table_integration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSourcesForS3TableIntegrationErrorBody](amazon_cloudwatch/errors/list_sources_for_s3_table_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SubscriptionFilterApi

> Source: [SubscriptionFilterApi](amazon_cloudwatch/apis/subscription_filter_api.py)

<details>
<summary><code>def delete_subscription_filter(x_amz_target: XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSubscriptionFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified subscription filter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_filter_api.with_raw_response.delete_subscription_filter(
    XAmzTargetAmazonCloudWatchSubscriptionFilterApi.LOGS_20140328_DELETE_SUBSCRIPTION_FILTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriptionFilterErrorBody
```

**Async**

```python
result = await async_client.subscription_filter_api.with_raw_response.delete_subscription_filter(
    XAmzTargetAmazonCloudWatchSubscriptionFilterApi.LOGS_20140328_DELETE_SUBSCRIPTION_FILTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriptionFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_subscription_filter_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteSubscriptionFilterErrorBody](amazon_cloudwatch/errors/delete_subscription_filter_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSubscriptionFilterErrorBody](amazon_cloudwatch/errors/delete_subscription_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_subscription_filters(x_amz_target: XAmzTargetDescribeSubscriptionFiltersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSubscriptionFiltersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the subscription filters for the specified log group. You can list all the subscription filters or filter the results by prefix. The results are ASCII-sorted by filter name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_filter_api.with_raw_response.describe_subscription_filters(
    XAmzTargetDescribeSubscriptionFilters.LOGS_20140328_DESCRIBE_SUBSCRIPTION_FILTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSubscriptionFiltersErrorBody
```

**Async**

```python
result = await async_client.subscription_filter_api.with_raw_response.describe_subscription_filters(
    XAmzTargetDescribeSubscriptionFilters.LOGS_20140328_DESCRIBE_SUBSCRIPTION_FILTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSubscriptionFiltersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeSubscriptionFiltersOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_subscription_filters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeSubscriptionFiltersErrorBody](amazon_cloudwatch/errors/describe_subscription_filters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSubscriptionFiltersErrorBody](amazon_cloudwatch/errors/describe_subscription_filters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_subscription_filter(x_amz_target: XAmzTargetPutSubscriptionFilterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutSubscriptionFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a subscription filter and associates it with the specified log group. With subscription filters, you can subscribe to a real-time stream of log events ingested through PutLogEvents and have them delivered to a specific destination. When log events are sent to the receiving service, they are Base64 encoded and compressed with the GZIP format. The following destinations are supported for subscription filters: An Amazon Kinesis data stream belonging to the same account as the subscription filter, for same-account delivery. A logical destination created with PutDestination that belongs to a different account, for cross-account delivery. We currently support Kinesis Data Streams and Firehose as logical destinations. An Amazon Kinesis Data Firehose delivery stream that belongs to the same account as the subscription filter, for same-account delivery. An Lambda function that belongs to the same account as the subscription filter, for same-account delivery. Each log group can have up to two subscription filters associated with it. If you are updating an existing filter, you must specify the correct name in filterName. Using regular expressions in filter patterns is suppo

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_filter_api.with_raw_response.put_subscription_filter(
    XAmzTargetPutSubscriptionFilter.LOGS_20140328_PUT_SUBSCRIPTION_FILTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSubscriptionFilterErrorBody
```

**Async**

```python
result = await async_client.subscription_filter_api.with_raw_response.put_subscription_filter(
    XAmzTargetPutSubscriptionFilter.LOGS_20140328_PUT_SUBSCRIPTION_FILTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSubscriptionFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutSubscriptionFilterOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_subscription_filter.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutSubscriptionFilterErrorBody](amazon_cloudwatch/errors/put_subscription_filter_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutSubscriptionFilterErrorBody](amazon_cloudwatch/errors/put_subscription_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SyslogConfigurationApi

> Source: [SyslogConfigurationApi](amazon_cloudwatch/apis/syslog_configuration_api.py)

<details>
<summary><code>def delete_syslog_configuration(x_amz_target: XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSyslogConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a syslog configuration for a log group. After deletion, syslog data is no longer ingested through the specified VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.syslog_configuration_api.with_raw_response.delete_syslog_configuration(
    XAmzTargetAmazonCloudWatchSyslogConfigurationApi.LOGS_20140328_DELETE_SYSLOG_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSyslogConfigurationErrorBody
```

**Async**

```python
result = await async_client.syslog_configuration_api.with_raw_response.delete_syslog_configuration(
    XAmzTargetAmazonCloudWatchSyslogConfigurationApi.LOGS_20140328_DELETE_SYSLOG_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSyslogConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_syslog_configuration_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteSyslogConfigurationErrorBody](amazon_cloudwatch/errors/delete_syslog_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSyslogConfigurationErrorBody](amazon_cloudwatch/errors/delete_syslog_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_syslog_configurations(x_amz_target: XAmzTargetListSyslogConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSyslogConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of syslog configurations. You can optionally filter the results by log group or VPC endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.syslog_configuration_api.with_raw_response.list_syslog_configurations(
    XAmzTargetListSyslogConfigurations.LOGS_20140328_LIST_SYSLOG_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSyslogConfigurationsErrorBody
```

**Async**

```python
result = await async_client.syslog_configuration_api.with_raw_response.list_syslog_configurations(
    XAmzTargetListSyslogConfigurations.LOGS_20140328_LIST_SYSLOG_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSyslogConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSyslogConfigurationsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_syslog_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListSyslogConfigurationsErrorBody](amazon_cloudwatch/errors/list_syslog_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSyslogConfigurationsErrorBody](amazon_cloudwatch/errors/list_syslog_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_syslog_configuration(x_amz_target: XAmzTargetPutSyslogConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutSyslogConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a syslog configuration for a log group. This enables ingestion of syslog data through the specified VPC endpoint into the log group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.syslog_configuration_api.with_raw_response.put_syslog_configuration(
    XAmzTargetPutSyslogConfiguration.LOGS_20140328_PUT_SYSLOG_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSyslogConfigurationErrorBody
```

**Async**

```python
result = await async_client.syslog_configuration_api.with_raw_response.put_syslog_configuration(
    XAmzTargetPutSyslogConfiguration.LOGS_20140328_PUT_SYSLOG_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSyslogConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutSyslogConfigurationOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_syslog_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutSyslogConfigurationErrorBody](amazon_cloudwatch/errors/put_syslog_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutSyslogConfigurationErrorBody](amazon_cloudwatch/errors/put_syslog_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Transformer

> Source: [Transformer](amazon_cloudwatch/apis/transformer.py)

<details>
<summary><code>def delete_transformer(x_amz_target: XAmzTargetAmazonCloudWatchTransformerApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTransformerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the log transformer for the specified log group. As soon as you do this, the transformation of incoming log events according to that transformer stops. If this account has an account-level transformer that applies to this log group, the log group begins using that account-level transformer when this log-group level transformer is deleted. After you delete a transformer, be sure to edit any metric filters or subscription filters that relied on the transformed versions of the log events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformer.with_raw_response.delete_transformer(
    XAmzTargetAmazonCloudWatchTransformerApi.LOGS_20140328_DELETE_TRANSFORMER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTransformerErrorBody
```

**Async**

```python
result = await async_client.transformer.with_raw_response.delete_transformer(
    XAmzTargetAmazonCloudWatchTransformerApi.LOGS_20140328_DELETE_TRANSFORMER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTransformerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchTransformerApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_transformer_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DeleteTransformerErrorBody](amazon_cloudwatch/errors/delete_transformer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTransformerErrorBody](amazon_cloudwatch/errors/delete_transformer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_transformer(x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTransformerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the information about the log transformer associated with this log group. This operation returns data only for transformers created at the log group level. To get information for an account-level transformer, use DescribeAccountPolicies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformer.with_raw_response.get_transformer(XAmzTargetGetTransformer.LOGS_20140328_GET_TRANSFORMER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransformerErrorBody
```

**Async**

```python
result = await async_client.transformer.with_raw_response.get_transformer(
    XAmzTargetGetTransformer.LOGS_20140328_GET_TRANSFORMER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransformerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTransformerOrStr](amazon_cloudwatch/models/enums/x_amz_target_get_transformer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [GetTransformerErrorBody](amazon_cloudwatch/errors/get_transformer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTransformerErrorBody](amazon_cloudwatch/errors/get_transformer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_transformer(x_amz_target: XAmzTargetPutTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutTransformerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a log transformer for a single log group. You use log transformers to transform log events into a different format, making them easier for you to process and analyze. You can also transform logs from different sources into standardized formats that contains relevant, source-specific information. After you have created a transformer, CloudWatch Logs performs the transformations at the time of log ingestion. You can then refer to the transformed versions of the logs during operations such as querying with CloudWatch Logs Insights or creating metric filters or subscription filers. You can also use a transformer to copy metadata from metadata keys into the log events themselves. This metadata can include log group name, log stream name, account ID and Region. A transformer for a log group is a series of processors, where each processor applies one type of transformation to the log events ingested into this log group. The processors work one after another, in the order that you list them, like a pipeline. For more information about the available processors to use in a transformer, see Processors that you can use. Having log events in standardized format enables visibi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformer.with_raw_response.put_transformer(XAmzTargetPutTransformer.LOGS_20140328_PUT_TRANSFORMER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTransformerErrorBody
```

**Async**

```python
result = await async_client.transformer.with_raw_response.put_transformer(
    XAmzTargetPutTransformer.LOGS_20140328_PUT_TRANSFORMER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTransformerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutTransformerOrStr](amazon_cloudwatch/models/enums/x_amz_target_put_transformer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [PutTransformerErrorBody](amazon_cloudwatch/errors/put_transformer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutTransformerErrorBody](amazon_cloudwatch/errors/put_transformer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_transformer(x_amz_target: XAmzTargetTestTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestTransformerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to test a log transformer. You enter the transformer configuration and a set of log events to test with. The operation responds with an array that includes the original log events and the transformed versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformer.with_raw_response.test_transformer(XAmzTargetTestTransformer.LOGS_20140328_TEST_TRANSFORMER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestTransformerErrorBody
```

**Async**

```python
result = await async_client.transformer.with_raw_response.test_transformer(
    XAmzTargetTestTransformer.LOGS_20140328_TEST_TRANSFORMER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestTransformerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTestTransformerOrStr](amazon_cloudwatch/models/enums/x_amz_target_test_transformer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [TestTransformerErrorBody](amazon_cloudwatch/errors/test_transformer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestTransformerErrorBody](amazon_cloudwatch/errors/test_transformer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WorkloadApi

> Source: [WorkloadApi](amazon_cloudwatch/apis/workload_api.py)

<details>
<summary><code>def add_workload(x_amz_target: XAmzTargetAmazonCloudWatchWorkloadApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a workload to a component. Each component can have at most five workloads.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_api.with_raw_response.add_workload(
    XAmzTargetAmazonCloudWatchWorkloadApi.EC2_WINDOWS_BARLEY_SERVICE_ADD_WORKLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddWorkloadErrorBody
```

**Async**

```python
result = await async_client.workload_api.with_raw_response.add_workload(
    XAmzTargetAmazonCloudWatchWorkloadApi.EC2_WINDOWS_BARLEY_SERVICE_ADD_WORKLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudWatchWorkloadApiOrStr](amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_workload_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [AddWorkloadErrorBody](amazon_cloudwatch/errors/add_workload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddWorkloadErrorBody](amazon_cloudwatch/errors/add_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_workload(x_amz_target: XAmzTargetDescribeWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a workload and its configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_api.with_raw_response.describe_workload(
    XAmzTargetDescribeWorkload.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_WORKLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeWorkloadErrorBody
```

**Async**

```python
result = await async_client.workload_api.with_raw_response.describe_workload(
    XAmzTargetDescribeWorkload.EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_WORKLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeWorkloadOrStr](amazon_cloudwatch/models/enums/x_amz_target_describe_workload.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [DescribeWorkloadErrorBody](amazon_cloudwatch/errors/describe_workload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeWorkloadErrorBody](amazon_cloudwatch/errors/describe_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workloads(x_amz_target: XAmzTargetListWorkloadsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListWorkloadsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the workloads that are configured on a given component.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_api.with_raw_response.list_workloads(
    XAmzTargetListWorkloads.EC2_WINDOWS_BARLEY_SERVICE_LIST_WORKLOADS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkloadsErrorBody
```

**Async**

```python
result = await async_client.workload_api.with_raw_response.list_workloads(
    XAmzTargetListWorkloads.EC2_WINDOWS_BARLEY_SERVICE_LIST_WORKLOADS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkloadsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListWorkloadsOrStr](amazon_cloudwatch/models/enums/x_amz_target_list_workloads.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [ListWorkloadsErrorBody](amazon_cloudwatch/errors/list_workloads_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListWorkloadsErrorBody](amazon_cloudwatch/errors/list_workloads_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_workload(x_amz_target: XAmzTargetRemoveWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove workload from a component.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_api.with_raw_response.remove_workload(
    XAmzTargetRemoveWorkload.EC2_WINDOWS_BARLEY_SERVICE_REMOVE_WORKLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveWorkloadErrorBody
```

**Async**

```python
result = await async_client.workload_api.with_raw_response.remove_workload(
    XAmzTargetRemoveWorkload.EC2_WINDOWS_BARLEY_SERVICE_REMOVE_WORKLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveWorkloadOrStr](amazon_cloudwatch/models/enums/x_amz_target_remove_workload.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [RemoveWorkloadErrorBody](amazon_cloudwatch/errors/remove_workload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveWorkloadErrorBody](amazon_cloudwatch/errors/remove_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_workload(x_amz_target: XAmzTargetUpdateWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateWorkloadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a workload to a component. Each component can have at most five workloads.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_api.with_raw_response.update_workload(
    XAmzTargetUpdateWorkload.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_WORKLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkloadErrorBody
```

**Async**

```python
result = await async_client.workload_api.with_raw_response.update_workload(
    XAmzTargetUpdateWorkload.EC2_WINDOWS_BARLEY_SERVICE_UPDATE_WORKLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkloadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateWorkloadOrStr](amazon_cloudwatch/models/enums/x_amz_target_update_workload.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudwatch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudwatch/core/results.py)&#91;None, [UpdateWorkloadErrorBody](amazon_cloudwatch/errors/update_workload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateWorkloadErrorBody](amazon_cloudwatch/errors/update_workload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudwatch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

