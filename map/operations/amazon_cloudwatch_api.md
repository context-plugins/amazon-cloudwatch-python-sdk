<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonCloudwatchApi — operations

Accessor: `client.amazon_cloudwatch_api` · Source: `amazon_cloudwatch/apis/amazon_cloudwatch_api.py` · 28 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_cloudwatch_api.associate_dataset_kms_key

- **Route**: `POST /#AssociateDatasetKmsKey`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def associate_dataset_kms_key(x_amz_target: XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateDatasetKmsKeyErrorBody]`
- **Error**: `AssociateDatasetKmsKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_amazon_cloudwatch_api_api.py` |
| `AssociateDatasetKmsKeyErrorBody` | `amazon_cloudwatch/errors/associate_dataset_kms_key_error.py` |

### client.amazon_cloudwatch_api.describe_alarm_contributors

- **Route**: `POST /#DescribeAlarmContributors`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def describe_alarm_contributors(x_amz_target: XAmzTargetDescribeAlarmContributorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAlarmContributorsErrorBody]`
- **Error**: `DescribeAlarmContributorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAlarmContributorsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_alarm_contributors.py` |
| `DescribeAlarmContributorsErrorBody` | `amazon_cloudwatch/errors/describe_alarm_contributors_error.py` |

### client.amazon_cloudwatch_api.describe_alarm_history

- **Route**: `POST /#DescribeAlarmHistory`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def describe_alarm_history(x_amz_target: XAmzTargetDescribeAlarmHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAlarmHistoryErrorBody]`
- **Error**: `DescribeAlarmHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAlarmHistoryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_alarm_history.py` |
| `DescribeAlarmHistoryErrorBody` | `amazon_cloudwatch/errors/describe_alarm_history_error.py` |

### client.amazon_cloudwatch_api.disable_alarm_actions

- **Route**: `POST /#DisableAlarmActions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def disable_alarm_actions(x_amz_target: XAmzTargetDisableAlarmActionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDisableAlarmActionsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_disable_alarm_actions.py` |

### client.amazon_cloudwatch_api.disassociate_dataset_kms_key

- **Route**: `POST /#DisassociateDatasetKmsKey`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def disassociate_dataset_kms_key(x_amz_target: XAmzTargetDisassociateDatasetKmsKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateDatasetKmsKeyErrorBody]`
- **Error**: `DisassociateDatasetKmsKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateDatasetKmsKeyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_disassociate_dataset_kms_key.py` |
| `DisassociateDatasetKmsKeyErrorBody` | `amazon_cloudwatch/errors/disassociate_dataset_kms_key_error.py` |

### client.amazon_cloudwatch_api.enable_alarm_actions

- **Route**: `POST /#EnableAlarmActions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def enable_alarm_actions(x_amz_target: XAmzTargetEnableAlarmActionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetEnableAlarmActionsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_enable_alarm_actions.py` |

### client.amazon_cloudwatch_api.get_dataset

- **Route**: `POST /#GetDataset`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_dataset(x_amz_target: XAmzTargetGetDatasetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDatasetErrorBody]`
- **Error**: `GetDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDatasetOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_dataset.py` |
| `GetDatasetErrorBody` | `amazon_cloudwatch/errors/get_dataset_error.py` |

### client.amazon_cloudwatch_api.get_insight_rule_report

- **Route**: `POST /#GetInsightRuleReport`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_insight_rule_report(x_amz_target: XAmzTargetGetInsightRuleReportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInsightRuleReportErrorBody]`
- **Error**: `GetInsightRuleReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInsightRuleReportOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_insight_rule_report.py` |
| `GetInsightRuleReportErrorBody` | `amazon_cloudwatch/errors/get_insight_rule_report_error.py` |

### client.amazon_cloudwatch_api.get_metric_data

- **Route**: `POST /#GetMetricData`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_metric_data(x_amz_target: XAmzTargetGetMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetMetricDataErrorBody]`
- **Error**: `GetMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetMetricDataOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_metric_data.py` |
| `GetMetricDataErrorBody` | `amazon_cloudwatch/errors/get_metric_data_error.py` |

### client.amazon_cloudwatch_api.get_metric_statistics

- **Route**: `POST /#GetMetricStatistics`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_metric_statistics(x_amz_target: XAmzTargetGetMetricStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetMetricStatisticsErrorBody]`
- **Error**: `GetMetricStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetMetricStatisticsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_metric_statistics.py` |
| `GetMetricStatisticsErrorBody` | `amazon_cloudwatch/errors/get_metric_statistics_error.py` |

### client.amazon_cloudwatch_api.get_metric_widget_image

- **Route**: `POST /#GetMetricWidgetImage`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def get_metric_widget_image(x_amz_target: XAmzTargetGetMetricWidgetImageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetGetMetricWidgetImageOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_metric_widget_image.py` |

### client.amazon_cloudwatch_api.list_managed_insight_rules

- **Route**: `POST /#ListManagedInsightRules`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def list_managed_insight_rules(x_amz_target: XAmzTargetListManagedInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListManagedInsightRulesErrorBody]`
- **Error**: `ListManagedInsightRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListManagedInsightRulesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_managed_insight_rules.py` |
| `ListManagedInsightRulesErrorBody` | `amazon_cloudwatch/errors/list_managed_insight_rules_error.py` |

### client.amazon_cloudwatch_api.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_cloudwatch/errors/list_tags_for_resource_error.py` |

### client.amazon_cloudwatch_api.list_tags_for_resource1

- **Route**: `GET /tags`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_tags_for_resource1(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `ResourceArn`
- **Returns (parsed)**: `ApplicationSignalsListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ApplicationSignalsListTagsForResourceResponse, ListTagsForResource1ErrorBody]`
- **Error**: `ListTagsForResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationSignalsListTagsForResourceResponse` | `amazon_cloudwatch/models/application_signals_list_tags_for_resource_response.py` |
| `ListTagsForResource1ErrorBody` | `amazon_cloudwatch/errors/list_tags_for_resource1_error.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.amazon_cloudwatch_api.list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api

- **Route**: `GET /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `SyntheticsListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[SyntheticsListTagsForResourceResponse, ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]`
- **Error**: `ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SyntheticsListTagsForResourceResponse` | `amazon_cloudwatch/models/synthetics_list_tags_for_resource_response.py` |
| `ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody` | `amazon_cloudwatch/errors/list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error.py` |
| `BadRequestException` | `amazon_cloudwatch/models/bad_request_exception.py` |
| `NotFoundException` | `amazon_cloudwatch/models/not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `TooManyRequestsException` | `amazon_cloudwatch/models/too_many_requests_exception.py` |
| `InternalFailureException` | `amazon_cloudwatch/models/internal_failure_exception.py` |

### client.amazon_cloudwatch_api.put_composite_alarm

- **Route**: `POST /#PutCompositeAlarm`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_composite_alarm(x_amz_target: XAmzTargetPutCompositeAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutCompositeAlarmErrorBody]`
- **Error**: `PutCompositeAlarmErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutCompositeAlarmOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_composite_alarm.py` |
| `PutCompositeAlarmErrorBody` | `amazon_cloudwatch/errors/put_composite_alarm_error.py` |

### client.amazon_cloudwatch_api.put_log_alarm

- **Route**: `POST /#PutLogAlarm`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_log_alarm(x_amz_target: XAmzTargetPutLogAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutLogAlarmErrorBody]`
- **Error**: `PutLogAlarmErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutLogAlarmOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_log_alarm.py` |
| `PutLogAlarmErrorBody` | `amazon_cloudwatch/errors/put_log_alarm_error.py` |

### client.amazon_cloudwatch_api.put_managed_insight_rules

- **Route**: `POST /#PutManagedInsightRules`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_managed_insight_rules(x_amz_target: XAmzTargetPutManagedInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutManagedInsightRulesErrorBody]`
- **Error**: `PutManagedInsightRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutManagedInsightRulesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_managed_insight_rules.py` |
| `PutManagedInsightRulesErrorBody` | `amazon_cloudwatch/errors/put_managed_insight_rules_error.py` |

### client.amazon_cloudwatch_api.put_metric_alarm2

- **Route**: `POST /#PutMetricAlarm`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_metric_alarm2(x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutMetricAlarm2ErrorBody]`
- **Error**: `PutMetricAlarm2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutMetricAlarmOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_metric_alarm.py` |
| `PutMetricAlarm2ErrorBody` | `amazon_cloudwatch/errors/put_metric_alarm2_error.py` |

### client.amazon_cloudwatch_api.put_metric_data

- **Route**: `POST /#PutMetricData`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def put_metric_data(x_amz_target: XAmzTargetPutMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutMetricDataErrorBody]`
- **Error**: `PutMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutMetricDataOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_metric_data.py` |
| `PutMetricDataErrorBody` | `amazon_cloudwatch/errors/put_metric_data_error.py` |

### client.amazon_cloudwatch_api.set_alarm_state

- **Route**: `POST /#SetAlarmState`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def set_alarm_state(x_amz_target: XAmzTargetSetAlarmStateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetAlarmStateErrorBody]`
- **Error**: `SetAlarmStateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetAlarmStateOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_set_alarm_state.py` |
| `SetAlarmStateErrorBody` | `amazon_cloudwatch/errors/set_alarm_state_error.py` |

### client.amazon_cloudwatch_api.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_cloudwatch/errors/tag_resource_error.py` |

### client.amazon_cloudwatch_api.tag_resource1

- **Route**: `PUT /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def tag_resource1(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResource1ErrorBody]`
- **Error**: `TagResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `TooManyTagsException` [400] · `OamResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_cloudwatch/models/tags_request.py` |
| `TagsRequestDict` | `amazon_cloudwatch/models/tags_request.py` |
| `TagResource1ErrorBody` | `amazon_cloudwatch/errors/tag_resource1_error.py` |
| `TooManyTagsException` | `amazon_cloudwatch/models/too_many_tags_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |

### client.amazon_cloudwatch_api.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api

- **Route**: `POST /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]`
- **Error**: `TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_cloudwatch/models/tags_request.py` |
| `TagsRequestDict` | `amazon_cloudwatch/models/tags_request.py` |
| `TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody` | `amazon_cloudwatch/errors/tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error.py` |
| `BadRequestException` | `amazon_cloudwatch/models/bad_request_exception.py` |
| `NotFoundException` | `amazon_cloudwatch/models/not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `TooManyRequestsException` | `amazon_cloudwatch/models/too_many_requests_exception.py` |
| `InternalFailureException` | `amazon_cloudwatch/models/internal_failure_exception.py` |

### client.amazon_cloudwatch_api.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs

- **Route**: `POST /tag-resource`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs(*, body: TagResourceRequest | TagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody]`
- **Error**: `TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody` — **Case A (typed)**
- **Error arms**: `ApplicationSignalsServiceQuotaExceededException` [402] · `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagResourceRequest` | `amazon_cloudwatch/models/tag_resource_request.py` |
| `TagResourceRequestDict` | `amazon_cloudwatch/models/tag_resource_request.py` |
| `TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody` | `amazon_cloudwatch/errors/tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error.py` |
| `ApplicationSignalsServiceQuotaExceededException` | `amazon_cloudwatch/models/application_signals_service_quota_exceeded_exception.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.amazon_cloudwatch_api.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_alarm_mute_rule_api`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_cloudwatch/errors/untag_resource_error.py` |

### client.amazon_cloudwatch_api.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api

- **Route**: `DELETE /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `ResourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]`
- **Error**: `UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody` | `amazon_cloudwatch/errors/untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error.py` |
| `BadRequestException` | `amazon_cloudwatch/models/bad_request_exception.py` |
| `NotFoundException` | `amazon_cloudwatch/models/not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `TooManyRequestsException` | `amazon_cloudwatch/models/too_many_requests_exception.py` |
| `InternalFailureException` | `amazon_cloudwatch/models/internal_failure_exception.py` |

### client.amazon_cloudwatch_api.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post

- **Route**: `POST /untag-resource`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post(*, body: UntagResourceRequest | UntagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody]`
- **Error**: `UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody` — **Case A (typed)**
- **Error arms**: `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceRequest` | `amazon_cloudwatch/models/untag_resource_request.py` |
| `UntagResourceRequestDict` | `amazon_cloudwatch/models/untag_resource_request.py` |
| `UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody` | `amazon_cloudwatch/errors/untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

