<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_cloudwatch/apis/operations.py` · 94 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.associate_kms_key

- **Route**: `POST /#AssociateKmsKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_kms_key(x_amz_target: XAmzTargetAssociateKmsKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateKmsKeyErrorBody]`
- **Error**: `AssociateKmsKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateKmsKeyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_associate_kms_key.py` |
| `AssociateKmsKeyErrorBody` | `amazon_cloudwatch/errors/associate_kms_key_error.py` |

### client.operations.associate_resource

- **Route**: `PATCH /group/{GroupIdentifier}/associate`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_resource(group_identifier: str, *, body: GroupAssociateRequest | GroupAssociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_identifier`
- **Params**: `group_identifier` — path `GroupIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateResourceErrorBody]`
- **Error**: `AssociateResourceErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsServiceQuotaExceededException` [402] · `SyntheticsResourceNotFoundException` [404] · `ConflictException` [409] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupAssociateRequest` | `amazon_cloudwatch/models/group_associate_request.py` |
| `GroupAssociateRequestDict` | `amazon_cloudwatch/models/group_associate_request.py` |
| `AssociateResourceErrorBody` | `amazon_cloudwatch/errors/associate_resource_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsServiceQuotaExceededException` | `amazon_cloudwatch/models/synthetics_service_quota_exceeded_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.batch_delete_instrumentation_configurations

- **Route**: `POST /batch-delete-instrumentation-configurations`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def batch_delete_instrumentation_configurations(*, body: BatchDeleteInstrumentationConfigurationsRequest | BatchDeleteInstrumentationConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchDeleteInstrumentationConfigurationsResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteInstrumentationConfigurationsResponse, BatchDeleteInstrumentationConfigurationsErrorBody]`
- **Error**: `BatchDeleteInstrumentationConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchDeleteInstrumentationConfigurationsRequest` | `amazon_cloudwatch/models/batch_delete_instrumentation_configurations_request.py` |
| `BatchDeleteInstrumentationConfigurationsRequestDict` | `amazon_cloudwatch/models/batch_delete_instrumentation_configurations_request.py` |
| `BatchDeleteInstrumentationConfigurationsResponse` | `amazon_cloudwatch/models/batch_delete_instrumentation_configurations_response.py` |
| `BatchDeleteInstrumentationConfigurationsErrorBody` | `amazon_cloudwatch/errors/batch_delete_instrumentation_configurations_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.batch_get_service_level_objective_budget_report

- **Route**: `POST /budget-report`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def batch_get_service_level_objective_budget_report(*, body: BudgetReportRequest | BudgetReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetServiceLevelObjectiveBudgetReportOutput`
- **Returns (raw)**: `ApiResult[BatchGetServiceLevelObjectiveBudgetReportOutput, BatchGetServiceLevelObjectiveBudgetReportErrorBody]`
- **Error**: `BatchGetServiceLevelObjectiveBudgetReportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BudgetReportRequest` | `amazon_cloudwatch/models/budget_report_request.py` |
| `BudgetReportRequestDict` | `amazon_cloudwatch/models/budget_report_request.py` |
| `BatchGetServiceLevelObjectiveBudgetReportOutput` | `amazon_cloudwatch/models/batch_get_service_level_objective_budget_report_output.py` |
| `BatchGetServiceLevelObjectiveBudgetReportErrorBody` | `amazon_cloudwatch/errors/batch_get_service_level_objective_budget_report_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.batch_update_exclusion_windows

- **Route**: `PATCH /exclusion-windows`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def batch_update_exclusion_windows(*, body: ExclusionWindowsRequest | ExclusionWindowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchUpdateExclusionWindowsOutput`
- **Returns (raw)**: `ApiResult[BatchUpdateExclusionWindowsOutput, BatchUpdateExclusionWindowsErrorBody]`
- **Error**: `BatchUpdateExclusionWindowsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExclusionWindowsRequest` | `amazon_cloudwatch/models/exclusion_windows_request.py` |
| `ExclusionWindowsRequestDict` | `amazon_cloudwatch/models/exclusion_windows_request.py` |
| `BatchUpdateExclusionWindowsOutput` | `amazon_cloudwatch/models/batch_update_exclusion_windows_output.py` |
| `BatchUpdateExclusionWindowsErrorBody` | `amazon_cloudwatch/errors/batch_update_exclusion_windows_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.create_instrumentation_configuration

- **Route**: `POST /create-instrumentation-configuration`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def create_instrumentation_configuration(*, body: CreateInstrumentationConfigurationRequest | CreateInstrumentationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateInstrumentationConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateInstrumentationConfigurationResponse, CreateInstrumentationConfigurationErrorBody]`
- **Error**: `CreateInstrumentationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsServiceQuotaExceededException` [402] · `ApplicationSignalsConflictException` [409] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateInstrumentationConfigurationRequest` | `amazon_cloudwatch/models/create_instrumentation_configuration_request.py` |
| `CreateInstrumentationConfigurationRequestDict` | `amazon_cloudwatch/models/create_instrumentation_configuration_request.py` |
| `CreateInstrumentationConfigurationResponse` | `amazon_cloudwatch/models/create_instrumentation_configuration_response.py` |
| `CreateInstrumentationConfigurationErrorBody` | `amazon_cloudwatch/errors/create_instrumentation_configuration_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsServiceQuotaExceededException` | `amazon_cloudwatch/models/application_signals_service_quota_exceeded_exception.py` |
| `ApplicationSignalsConflictException` | `amazon_cloudwatch/models/application_signals_conflict_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.create_link

- **Route**: `POST /CreateLink`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def create_link(*, body: CreateLinkRequest | CreateLinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateLinkOutput`
- **Returns (raw)**: `ApiResult[CreateLinkOutput, CreateLinkErrorBody]`
- **Error**: `CreateLinkErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamConflictException` [409] · `OamServiceQuotaExceededException` [429] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateLinkRequest` | `amazon_cloudwatch/models/create_link_request.py` |
| `CreateLinkRequestDict` | `amazon_cloudwatch/models/create_link_request.py` |
| `CreateLinkOutput` | `amazon_cloudwatch/models/create_link_output.py` |
| `CreateLinkErrorBody` | `amazon_cloudwatch/errors/create_link_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamConflictException` | `amazon_cloudwatch/models/oam_conflict_exception.py` |
| `OamServiceQuotaExceededException` | `amazon_cloudwatch/models/oam_service_quota_exceeded_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.create_sink

- **Route**: `POST /CreateSink`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def create_sink(*, body: CreateSinkRequest | CreateSinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSinkOutput`
- **Returns (raw)**: `ApiResult[CreateSinkOutput, CreateSinkErrorBody]`
- **Error**: `CreateSinkErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamConflictException` [409] · `OamServiceQuotaExceededException` [429] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateSinkRequest` | `amazon_cloudwatch/models/create_sink_request.py` |
| `CreateSinkRequestDict` | `amazon_cloudwatch/models/create_sink_request.py` |
| `CreateSinkOutput` | `amazon_cloudwatch/models/create_sink_output.py` |
| `CreateSinkErrorBody` | `amazon_cloudwatch/errors/create_sink_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamConflictException` | `amazon_cloudwatch/models/oam_conflict_exception.py` |
| `OamServiceQuotaExceededException` | `amazon_cloudwatch/models/oam_service_quota_exceeded_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.delete_grouping_configuration

- **Route**: `DELETE /grouping-configuration`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def delete_grouping_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteGroupingConfigurationErrorBody]`
- **Error**: `DeleteGroupingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsAccessDeniedException` [403] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGroupingConfigurationErrorBody` | `amazon_cloudwatch/errors/delete_grouping_configuration_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsAccessDeniedException` | `amazon_cloudwatch/models/application_signals_access_denied_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.delete_instrumentation_configuration

- **Route**: `POST /delete-instrumentation-configuration`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def delete_instrumentation_configuration(*, body: DeleteInstrumentationConfigurationRequest | DeleteInstrumentationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteInstrumentationConfigurationResponse`
- **Returns (raw)**: `ApiResult[DeleteInstrumentationConfigurationResponse, DeleteInstrumentationConfigurationErrorBody]`
- **Error**: `DeleteInstrumentationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteInstrumentationConfigurationRequest` | `amazon_cloudwatch/models/delete_instrumentation_configuration_request.py` |
| `DeleteInstrumentationConfigurationRequestDict` | `amazon_cloudwatch/models/delete_instrumentation_configuration_request.py` |
| `DeleteInstrumentationConfigurationResponse` | `amazon_cloudwatch/models/delete_instrumentation_configuration_response.py` |
| `DeleteInstrumentationConfigurationErrorBody` | `amazon_cloudwatch/errors/delete_instrumentation_configuration_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.delete_link

- **Route**: `POST /DeleteLink`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_link(*, body: DeleteLinkRequest | DeleteLinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteLinkErrorBody]`
- **Error**: `DeleteLinkErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamResourceNotFoundException` [404] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLinkRequest` | `amazon_cloudwatch/models/delete_link_request.py` |
| `DeleteLinkRequestDict` | `amazon_cloudwatch/models/delete_link_request.py` |
| `DeleteLinkErrorBody` | `amazon_cloudwatch/errors/delete_link_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.delete_retention_policy

- **Route**: `POST /#DeleteRetentionPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_retention_policy(x_amz_target: XAmzTargetDeleteRetentionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRetentionPolicyErrorBody]`
- **Error**: `DeleteRetentionPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRetentionPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_delete_retention_policy.py` |
| `DeleteRetentionPolicyErrorBody` | `amazon_cloudwatch/errors/delete_retention_policy_error.py` |

### client.operations.delete_sink

- **Route**: `POST /DeleteSink`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_sink(*, body: DeleteSinkRequest | DeleteSinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSinkErrorBody]`
- **Error**: `DeleteSinkErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamResourceNotFoundException` [404] · `OamConflictException` [409] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSinkRequest` | `amazon_cloudwatch/models/delete_sink_request.py` |
| `DeleteSinkRequestDict` | `amazon_cloudwatch/models/delete_sink_request.py` |
| `DeleteSinkErrorBody` | `amazon_cloudwatch/errors/delete_sink_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |
| `OamConflictException` | `amazon_cloudwatch/models/oam_conflict_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.describe_canaries2

- **Route**: `POST /canaries`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_canaries2(*, body: CanariesRequest | CanariesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeCanariesResponse`
- **Returns (raw)**: `ApiResult[DescribeCanariesResponse, DescribeCanaries2ErrorBody]`
- **Error**: `DescribeCanaries2ErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CanariesRequest` | `amazon_cloudwatch/models/canaries_request.py` |
| `CanariesRequestDict` | `amazon_cloudwatch/models/canaries_request.py` |
| `DescribeCanariesResponse` | `amazon_cloudwatch/models/describe_canaries_response.py` |
| `DescribeCanaries2ErrorBody` | `amazon_cloudwatch/errors/describe_canaries2_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.describe_canaries_last_run2

- **Route**: `POST /canaries/last-run`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_canaries_last_run2(*, body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeCanariesLastRunResponse`
- **Returns (raw)**: `ApiResult[DescribeCanariesLastRunResponse, DescribeCanariesLastRun2ErrorBody]`
- **Error**: `DescribeCanariesLastRun2ErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CanariesLastRunRequest` | `amazon_cloudwatch/models/canaries_last_run_request.py` |
| `CanariesLastRunRequestDict` | `amazon_cloudwatch/models/canaries_last_run_request.py` |
| `DescribeCanariesLastRunResponse` | `amazon_cloudwatch/models/describe_canaries_last_run_response.py` |
| `DescribeCanariesLastRun2ErrorBody` | `amazon_cloudwatch/errors/describe_canaries_last_run2_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.describe_component_configuration

- **Route**: `POST /#DescribeComponentConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def describe_component_configuration(x_amz_target: XAmzTargetDescribeComponentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeComponentConfigurationErrorBody]`
- **Error**: `DescribeComponentConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeComponentConfigurationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_component_configuration.py` |
| `DescribeComponentConfigurationErrorBody` | `amazon_cloudwatch/errors/describe_component_configuration_error.py` |

### client.operations.describe_component_configuration_recommendation

- **Route**: `POST /#DescribeComponentConfigurationRecommendation`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def describe_component_configuration_recommendation(x_amz_target: XAmzTargetDescribeComponentConfigurationRecommendationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeComponentConfigurationRecommendationErrorBody]`
- **Error**: `DescribeComponentConfigurationRecommendationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeComponentConfigurationRecommendationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_component_configuration_recommendation.py` |
| `DescribeComponentConfigurationRecommendationErrorBody` | `amazon_cloudwatch/errors/describe_component_configuration_recommendation_error.py` |

### client.operations.describe_configuration_templates

- **Route**: `POST /#DescribeConfigurationTemplates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_configuration_templates(x_amz_target: XAmzTargetDescribeConfigurationTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConfigurationTemplatesErrorBody]`
- **Error**: `DescribeConfigurationTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConfigurationTemplatesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_configuration_templates.py` |
| `DescribeConfigurationTemplatesErrorBody` | `amazon_cloudwatch/errors/describe_configuration_templates_error.py` |

### client.operations.describe_field_indexes

- **Route**: `POST /#DescribeFieldIndexes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_field_indexes(x_amz_target: XAmzTargetDescribeFieldIndexesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFieldIndexesErrorBody]`
- **Error**: `DescribeFieldIndexesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFieldIndexesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_field_indexes.py` |
| `DescribeFieldIndexesErrorBody` | `amazon_cloudwatch/errors/describe_field_indexes_error.py` |

### client.operations.describe_import_task_batches

- **Route**: `POST /#DescribeImportTaskBatches`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_import_task_batches(x_amz_target: XAmzTargetDescribeImportTaskBatchesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeImportTaskBatchesErrorBody]`
- **Error**: `DescribeImportTaskBatchesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeImportTaskBatchesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_import_task_batches.py` |
| `DescribeImportTaskBatchesErrorBody` | `amazon_cloudwatch/errors/describe_import_task_batches_error.py` |

### client.operations.describe_observation

- **Route**: `POST /#DescribeObservation`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def describe_observation(x_amz_target: XAmzTargetDescribeObservationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeObservationErrorBody]`
- **Error**: `DescribeObservationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeObservationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_observation.py` |
| `DescribeObservationErrorBody` | `amazon_cloudwatch/errors/describe_observation_error.py` |

### client.operations.describe_problem_observations

- **Route**: `POST /#DescribeProblemObservations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def describe_problem_observations(x_amz_target: XAmzTargetDescribeProblemObservationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeProblemObservationsErrorBody]`
- **Error**: `DescribeProblemObservationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeProblemObservationsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_describe_problem_observations.py` |
| `DescribeProblemObservationsErrorBody` | `amazon_cloudwatch/errors/describe_problem_observations_error.py` |

### client.operations.describe_runtime_versions

- **Route**: `POST /runtime-versions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_runtime_versions(*, body: RuntimeVersionsRequest | RuntimeVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeRuntimeVersionsResponse`
- **Returns (raw)**: `ApiResult[DescribeRuntimeVersionsResponse, DescribeRuntimeVersionsErrorBody]`
- **Error**: `DescribeRuntimeVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RuntimeVersionsRequest` | `amazon_cloudwatch/models/runtime_versions_request.py` |
| `RuntimeVersionsRequestDict` | `amazon_cloudwatch/models/runtime_versions_request.py` |
| `DescribeRuntimeVersionsResponse` | `amazon_cloudwatch/models/describe_runtime_versions_response.py` |
| `DescribeRuntimeVersionsErrorBody` | `amazon_cloudwatch/errors/describe_runtime_versions_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.disassociate_kms_key

- **Route**: `POST /#DisassociateKmsKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_kms_key(x_amz_target: XAmzTargetDisassociateKmsKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateKmsKeyErrorBody]`
- **Error**: `DisassociateKmsKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateKmsKeyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_disassociate_kms_key.py` |
| `DisassociateKmsKeyErrorBody` | `amazon_cloudwatch/errors/disassociate_kms_key_error.py` |

### client.operations.disassociate_resource

- **Route**: `PATCH /group/{GroupIdentifier}/disassociate`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def disassociate_resource(group_identifier: str, *, body: GroupDisassociateRequest | GroupDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_identifier`
- **Params**: `group_identifier` — path `GroupIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateResourceErrorBody]`
- **Error**: `DisassociateResourceErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsResourceNotFoundException` [404] · `ConflictException` [409] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupDisassociateRequest` | `amazon_cloudwatch/models/group_disassociate_request.py` |
| `GroupDisassociateRequestDict` | `amazon_cloudwatch/models/group_disassociate_request.py` |
| `DisassociateResourceErrorBody` | `amazon_cloudwatch/errors/disassociate_resource_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.filter_log_events

- **Route**: `POST /#FilterLogEvents`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def filter_log_events(x_amz_target: XAmzTargetAmazonCloudWatchOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, FilterLogEventsErrorBody]`
- **Error**: `FilterLogEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudWatchOperationsApiOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_amazon_cloud_watch_operations_api.py` |
| `FilterLogEventsErrorBody` | `amazon_cloudwatch/errors/filter_log_events_error.py` |

### client.operations.get_app_monitor_data

- **Route**: `POST /appmonitor/{Name}/data`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def get_app_monitor_data(name: str, *, body: AppmonitorDataRequest | AppmonitorDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `GetAppMonitorDataResponse`
- **Returns (raw)**: `ApiResult[GetAppMonitorDataResponse, GetAppMonitorDataErrorBody]`
- **Error**: `GetAppMonitorDataErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppmonitorDataRequest` | `amazon_cloudwatch/models/appmonitor_data_request.py` |
| `AppmonitorDataRequestDict` | `amazon_cloudwatch/models/appmonitor_data_request.py` |
| `GetAppMonitorDataResponse` | `amazon_cloudwatch/models/get_app_monitor_data_response.py` |
| `GetAppMonitorDataErrorBody` | `amazon_cloudwatch/errors/get_app_monitor_data_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.operations.get_canary_runs

- **Route**: `POST /canary/{Name}/runs`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_canary_runs(name: str, *, body: CanaryRunsRequest | CanaryRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `GetCanaryRunsResponse`
- **Returns (raw)**: `ApiResult[GetCanaryRunsResponse, GetCanaryRunsErrorBody]`
- **Error**: `GetCanaryRunsErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsResourceNotFoundException` [404] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CanaryRunsRequest` | `amazon_cloudwatch/models/canary_runs_request.py` |
| `CanaryRunsRequestDict` | `amazon_cloudwatch/models/canary_runs_request.py` |
| `GetCanaryRunsResponse` | `amazon_cloudwatch/models/get_canary_runs_response.py` |
| `GetCanaryRunsErrorBody` | `amazon_cloudwatch/errors/get_canary_runs_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.get_health_event

- **Route**: `GET /v20210603/Monitors/{MonitorName}/HealthEvents/{EventId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def get_health_event(monitor_name: str, event_id: str, *, linked_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`, `event_id`
- **Params**: `monitor_name` — path `MonitorName` · `event_id` — path `EventId` · `linked_account_id` — query `LinkedAccountId`
- **Returns (parsed)**: `GetHealthEventOutput`
- **Returns (raw)**: `ApiResult[GetHealthEventOutput, GetHealthEventErrorBody]`
- **Error**: `GetHealthEventErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetHealthEventOutput` | `amazon_cloudwatch/models/get_health_event_output.py` |
| `GetHealthEventErrorBody` | `amazon_cloudwatch/errors/get_health_event_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.operations.get_instrumentation_configuration

- **Route**: `POST /get-instrumentation-configuration`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def get_instrumentation_configuration(*, body: GetInstrumentationConfigurationRequest | GetInstrumentationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetInstrumentationConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetInstrumentationConfigurationResponse, GetInstrumentationConfigurationErrorBody]`
- **Error**: `GetInstrumentationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInstrumentationConfigurationRequest` | `amazon_cloudwatch/models/get_instrumentation_configuration_request.py` |
| `GetInstrumentationConfigurationRequestDict` | `amazon_cloudwatch/models/get_instrumentation_configuration_request.py` |
| `GetInstrumentationConfigurationResponse` | `amazon_cloudwatch/models/get_instrumentation_configuration_response.py` |
| `GetInstrumentationConfigurationErrorBody` | `amazon_cloudwatch/errors/get_instrumentation_configuration_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.get_instrumentation_configuration_status

- **Route**: `POST /get-instrumentation-configuration-status`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def get_instrumentation_configuration_status(*, body: GetInstrumentationConfigurationStatusRequest | GetInstrumentationConfigurationStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetInstrumentationConfigurationStatusResponse`
- **Returns (raw)**: `ApiResult[GetInstrumentationConfigurationStatusResponse, GetInstrumentationConfigurationStatusErrorBody]`
- **Error**: `GetInstrumentationConfigurationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInstrumentationConfigurationStatusRequest` | `amazon_cloudwatch/models/get_instrumentation_configuration_status_request.py` |
| `GetInstrumentationConfigurationStatusRequestDict` | `amazon_cloudwatch/models/get_instrumentation_configuration_status_request.py` |
| `GetInstrumentationConfigurationStatusResponse` | `amazon_cloudwatch/models/get_instrumentation_configuration_status_response.py` |
| `GetInstrumentationConfigurationStatusErrorBody` | `amazon_cloudwatch/errors/get_instrumentation_configuration_status_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.get_internet_event

- **Route**: `GET /v20210603/InternetEvents/{EventId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def get_internet_event(event_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `event_id` — path `EventId`
- **Returns (parsed)**: `GetInternetEventOutput`
- **Returns (raw)**: `ApiResult[GetInternetEventOutput, GetInternetEventErrorBody]`
- **Error**: `GetInternetEventErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInternetEventOutput` | `amazon_cloudwatch/models/get_internet_event_output.py` |
| `GetInternetEventErrorBody` | `amazon_cloudwatch/errors/get_internet_event_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.operations.get_link

- **Route**: `POST /GetLink`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_link(*, body: GetLinkRequest | GetLinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetLinkOutput`
- **Returns (raw)**: `ApiResult[GetLinkOutput, GetLinkErrorBody]`
- **Error**: `GetLinkErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamResourceNotFoundException` [404] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLinkRequest` | `amazon_cloudwatch/models/get_link_request.py` |
| `GetLinkRequestDict` | `amazon_cloudwatch/models/get_link_request.py` |
| `GetLinkOutput` | `amazon_cloudwatch/models/get_link_output.py` |
| `GetLinkErrorBody` | `amazon_cloudwatch/errors/get_link_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.get_log_events

- **Route**: `POST /#GetLogEvents`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_log_events(x_amz_target: XAmzTargetGetLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLogEventsErrorBody]`
- **Error**: `GetLogEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLogEventsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_log_events.py` |
| `GetLogEventsErrorBody` | `amazon_cloudwatch/errors/get_log_events_error.py` |

### client.operations.get_log_fields

- **Route**: `POST /#GetLogFields`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_log_fields(x_amz_target: XAmzTargetGetLogFieldsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLogFieldsErrorBody]`
- **Error**: `GetLogFieldsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLogFieldsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_log_fields.py` |
| `GetLogFieldsErrorBody` | `amazon_cloudwatch/errors/get_log_fields_error.py` |

### client.operations.get_log_group_fields

- **Route**: `POST /#GetLogGroupFields`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_log_group_fields(x_amz_target: XAmzTargetGetLogGroupFieldsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLogGroupFieldsErrorBody]`
- **Error**: `GetLogGroupFieldsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLogGroupFieldsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_log_group_fields.py` |
| `GetLogGroupFieldsErrorBody` | `amazon_cloudwatch/errors/get_log_group_fields_error.py` |

### client.operations.get_log_object

- **Route**: `POST /#GetLogObject`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_log_object(x_amz_target: XAmzTargetGetLogObjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLogObjectErrorBody]`
- **Error**: `GetLogObjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLogObjectOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_log_object.py` |
| `GetLogObjectErrorBody` | `amazon_cloudwatch/errors/get_log_object_error.py` |

### client.operations.get_log_record

- **Route**: `POST /#GetLogRecord`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_log_record(x_amz_target: XAmzTargetGetLogRecordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLogRecordErrorBody]`
- **Error**: `GetLogRecordErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLogRecordOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_log_record.py` |
| `GetLogRecordErrorBody` | `amazon_cloudwatch/errors/get_log_record_error.py` |

### client.operations.get_query_results

- **Route**: `POST /#GetQueryResults`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_query_results(x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetQueryResultsErrorBody]`
- **Error**: `GetQueryResultsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetQueryResultsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_query_results.py` |
| `GetQueryResultsErrorBody` | `amazon_cloudwatch/errors/get_query_results_error.py` |

### client.operations.get_query_results_amazon_cloud_watch_operations_api

- **Route**: `GET /v20210603/Monitors/{MonitorName}/Queries/{QueryId}/Results`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def get_query_results_amazon_cloud_watch_operations_api(monitor_name: str, query_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`, `query_id`
- **Params**: `monitor_name` — path `MonitorName` · `query_id` — path `QueryId` · `next_token` — query `NextToken` · `max_results` — query `MaxResults`
- **Returns (parsed)**: `GetQueryResultsOutput`
- **Returns (raw)**: `ApiResult[GetQueryResultsOutput, GetQueryResultsAmazonCloudWatchOperationsApiErrorBody]`
- **Error**: `GetQueryResultsAmazonCloudWatchOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetQueryResultsOutput` | `amazon_cloudwatch/models/get_query_results_output.py` |
| `GetQueryResultsAmazonCloudWatchOperationsApiErrorBody` | `amazon_cloudwatch/errors/get_query_results_amazon_cloud_watch_operations_api_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.operations.get_query_status

- **Route**: `GET /v20210603/Monitors/{MonitorName}/Queries/{QueryId}/Status`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def get_query_status(monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`, `query_id`
- **Params**: `monitor_name` — path `MonitorName` · `query_id` — path `QueryId`
- **Returns (parsed)**: `GetQueryStatusOutput`
- **Returns (raw)**: `ApiResult[GetQueryStatusOutput, GetQueryStatusErrorBody]`
- **Error**: `GetQueryStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetQueryStatusOutput` | `amazon_cloudwatch/models/get_query_status_output.py` |
| `GetQueryStatusErrorBody` | `amazon_cloudwatch/errors/get_query_status_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.operations.get_scheduled_query_history

- **Route**: `POST /#GetScheduledQueryHistory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_scheduled_query_history(x_amz_target: XAmzTargetGetScheduledQueryHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetScheduledQueryHistoryErrorBody]`
- **Error**: `GetScheduledQueryHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetScheduledQueryHistoryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_scheduled_query_history.py` |
| `GetScheduledQueryHistoryErrorBody` | `amazon_cloudwatch/errors/get_scheduled_query_history_error.py` |

### client.operations.get_service

- **Route**: `POST /service`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def get_service(start_time: str, end_time: str, *, body: ServiceRequest | ServiceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `StartTime` · `end_time` — query `EndTime` · `body` — JSON body
- **Returns (parsed)**: `GetServiceOutput`
- **Returns (raw)**: `ApiResult[GetServiceOutput, GetServiceErrorBody]`
- **Error**: `GetServiceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ServiceRequest` | `amazon_cloudwatch/models/service_request.py` |
| `ServiceRequestDict` | `amazon_cloudwatch/models/service_request.py` |
| `GetServiceOutput` | `amazon_cloudwatch/models/get_service_output.py` |
| `GetServiceErrorBody` | `amazon_cloudwatch/errors/get_service_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.get_sink

- **Route**: `POST /GetSink`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_sink(*, body: GetSinkRequest | GetSinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetSinkOutput`
- **Returns (raw)**: `ApiResult[GetSinkOutput, GetSinkErrorBody]`
- **Error**: `GetSinkErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamResourceNotFoundException` [404] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSinkRequest` | `amazon_cloudwatch/models/get_sink_request.py` |
| `GetSinkRequestDict` | `amazon_cloudwatch/models/get_sink_request.py` |
| `GetSinkOutput` | `amazon_cloudwatch/models/get_sink_output.py` |
| `GetSinkErrorBody` | `amazon_cloudwatch/errors/get_sink_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.get_sink_policy

- **Route**: `POST /GetSinkPolicy`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_sink_policy(*, body: GetSinkPolicyRequest | GetSinkPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetSinkPolicyOutput`
- **Returns (raw)**: `ApiResult[GetSinkPolicyOutput, GetSinkPolicyErrorBody]`
- **Error**: `GetSinkPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamResourceNotFoundException` [404] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSinkPolicyRequest` | `amazon_cloudwatch/models/get_sink_policy_request.py` |
| `GetSinkPolicyRequestDict` | `amazon_cloudwatch/models/get_sink_policy_request.py` |
| `GetSinkPolicyOutput` | `amazon_cloudwatch/models/get_sink_policy_output.py` |
| `GetSinkPolicyErrorBody` | `amazon_cloudwatch/errors/get_sink_policy_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.get_storage_tier_policy

- **Route**: `POST /#GetStorageTierPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_storage_tier_policy(x_amz_target: XAmzTargetGetStorageTierPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetStorageTierPolicyErrorBody]`
- **Error**: `GetStorageTierPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetStorageTierPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_get_storage_tier_policy.py` |
| `GetStorageTierPolicyErrorBody` | `amazon_cloudwatch/errors/get_storage_tier_policy_error.py` |

### client.operations.list_aggregate_log_group_summaries

- **Route**: `POST /#ListAggregateLogGroupSummaries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_aggregate_log_group_summaries(x_amz_target: XAmzTargetListAggregateLogGroupSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAggregateLogGroupSummariesErrorBody]`
- **Error**: `ListAggregateLogGroupSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAggregateLogGroupSummariesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_aggregate_log_group_summaries.py` |
| `ListAggregateLogGroupSummariesErrorBody` | `amazon_cloudwatch/errors/list_aggregate_log_group_summaries_error.py` |

### client.operations.list_anomalies

- **Route**: `POST /#ListAnomalies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_anomalies(x_amz_target: XAmzTargetListAnomaliesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAnomaliesErrorBody]`
- **Error**: `ListAnomaliesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAnomaliesOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_anomalies.py` |
| `ListAnomaliesErrorBody` | `amazon_cloudwatch/errors/list_anomalies_error.py` |

### client.operations.list_app_monitors2

- **Route**: `POST /appmonitors`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def list_app_monitors2(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAppMonitorsResponse`
- **Returns (raw)**: `ApiResult[ListAppMonitorsResponse, ListAppMonitors2ErrorBody]`
- **Error**: `ListAppMonitors2ErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAppMonitorsResponse` | `amazon_cloudwatch/models/list_app_monitors_response.py` |
| `ListAppMonitors2ErrorBody` | `amazon_cloudwatch/errors/list_app_monitors2_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.operations.list_associated_groups2

- **Route**: `POST /resource/{ResourceArn}/groups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_associated_groups2(resource_arn: str, *, body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `ListAssociatedGroupsResponse`
- **Returns (raw)**: `ApiResult[ListAssociatedGroupsResponse, ListAssociatedGroups2ErrorBody]`
- **Error**: `ListAssociatedGroups2ErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsResourceNotFoundException` [404] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceGroupsRequest` | `amazon_cloudwatch/models/resource_groups_request.py` |
| `ResourceGroupsRequestDict` | `amazon_cloudwatch/models/resource_groups_request.py` |
| `ListAssociatedGroupsResponse` | `amazon_cloudwatch/models/list_associated_groups_response.py` |
| `ListAssociatedGroups2ErrorBody` | `amazon_cloudwatch/errors/list_associated_groups2_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.list_attached_links

- **Route**: `POST /ListAttachedLinks`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_attached_links(*, body: ListAttachedLinksRequest | ListAttachedLinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListAttachedLinksOutput`
- **Returns (raw)**: `ApiResult[ListAttachedLinksOutput, ListAttachedLinksErrorBody]`
- **Error**: `ListAttachedLinksErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamResourceNotFoundException` [404] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAttachedLinksRequest` | `amazon_cloudwatch/models/list_attached_links_request.py` |
| `ListAttachedLinksRequestDict` | `amazon_cloudwatch/models/list_attached_links_request.py` |
| `ListAttachedLinksOutput` | `amazon_cloudwatch/models/list_attached_links_output.py` |
| `ListAttachedLinksErrorBody` | `amazon_cloudwatch/errors/list_attached_links_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.list_audit_findings

- **Route**: `POST /auditFindings`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_audit_findings(start_time: str, end_time: str, *, body: AuditFindingsRequest | AuditFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `StartTime` · `end_time` — query `EndTime` · `body` — JSON body
- **Returns (parsed)**: `ListAuditFindingsOutput`
- **Returns (raw)**: `ApiResult[ListAuditFindingsOutput, ListAuditFindingsErrorBody]`
- **Error**: `ListAuditFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditFindingsRequest` | `amazon_cloudwatch/models/audit_findings_request.py` |
| `AuditFindingsRequestDict` | `amazon_cloudwatch/models/audit_findings_request.py` |
| `ListAuditFindingsOutput` | `amazon_cloudwatch/models/list_audit_findings_output.py` |
| `ListAuditFindingsErrorBody` | `amazon_cloudwatch/errors/list_audit_findings_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_configuration_history

- **Route**: `POST /#ListConfigurationHistory`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def list_configuration_history(x_amz_target: XAmzTargetListConfigurationHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListConfigurationHistoryErrorBody]`
- **Error**: `ListConfigurationHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListConfigurationHistoryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_configuration_history.py` |
| `ListConfigurationHistoryErrorBody` | `amazon_cloudwatch/errors/list_configuration_history_error.py` |

### client.operations.list_entity_events

- **Route**: `POST /events`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_entity_events(*, max_results: int | None = None, next_token: str | None = None, body: EventsRequest | EventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken` · `body` — JSON body
- **Returns (parsed)**: `ListEntityEventsOutput`
- **Returns (raw)**: `ApiResult[ListEntityEventsOutput, ListEntityEventsErrorBody]`
- **Error**: `ListEntityEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventsRequest` | `amazon_cloudwatch/models/events_request.py` |
| `EventsRequestDict` | `amazon_cloudwatch/models/events_request.py` |
| `ListEntityEventsOutput` | `amazon_cloudwatch/models/list_entity_events_output.py` |
| `ListEntityEventsErrorBody` | `amazon_cloudwatch/errors/list_entity_events_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_group_resources

- **Route**: `POST /group/{GroupIdentifier}/resources`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_group_resources(group_identifier: str, *, body: GroupResourcesRequest | GroupResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_identifier`
- **Params**: `group_identifier` — path `GroupIdentifier` · `body` — JSON body
- **Returns (parsed)**: `ListGroupResourcesResponse`
- **Returns (raw)**: `ApiResult[ListGroupResourcesResponse, ListGroupResourcesErrorBody]`
- **Error**: `ListGroupResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsResourceNotFoundException` [404] · `ConflictException` [409] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupResourcesRequest` | `amazon_cloudwatch/models/group_resources_request.py` |
| `GroupResourcesRequestDict` | `amazon_cloudwatch/models/group_resources_request.py` |
| `ListGroupResourcesResponse` | `amazon_cloudwatch/models/list_group_resources_response.py` |
| `ListGroupResourcesErrorBody` | `amazon_cloudwatch/errors/list_group_resources_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.list_grouping_attribute_definitions

- **Route**: `POST /grouping-attribute-definitions`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_grouping_attribute_definitions(*, next_token: str | None = None, aws_account_id: str | None = None, include_linked_accounts: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `NextToken` · `aws_account_id` — query `AwsAccountId` · `include_linked_accounts` — query `IncludeLinkedAccounts`
- **Returns (parsed)**: `ListGroupingAttributeDefinitionsOutput`
- **Returns (raw)**: `ApiResult[ListGroupingAttributeDefinitionsOutput, ListGroupingAttributeDefinitionsErrorBody]`
- **Error**: `ListGroupingAttributeDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsAccessDeniedException` [403] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGroupingAttributeDefinitionsOutput` | `amazon_cloudwatch/models/list_grouping_attribute_definitions_output.py` |
| `ListGroupingAttributeDefinitionsErrorBody` | `amazon_cloudwatch/errors/list_grouping_attribute_definitions_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsAccessDeniedException` | `amazon_cloudwatch/models/application_signals_access_denied_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_groups2

- **Route**: `POST /groups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_groups2(*, body: GroupsRequest | GroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListGroupsResponse`
- **Returns (raw)**: `ApiResult[ListGroupsResponse, ListGroups2ErrorBody]`
- **Error**: `ListGroups2ErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsRequest` | `amazon_cloudwatch/models/groups_request.py` |
| `GroupsRequestDict` | `amazon_cloudwatch/models/groups_request.py` |
| `ListGroupsResponse` | `amazon_cloudwatch/models/list_groups_response.py` |
| `ListGroups2ErrorBody` | `amazon_cloudwatch/errors/list_groups2_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.list_health_events

- **Route**: `GET /v20210603/Monitors/{MonitorName}/HealthEvents`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def list_health_events(monitor_name: str, *, start_time: str | None = None, end_time: str | None = None, next_token: str | None = None, max_results: int | None = None, event_status: str | None = None, linked_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`
- **Params**: `monitor_name` — path `MonitorName` · `start_time` — query `StartTime` · `end_time` — query `EndTime` · `next_token` — query `NextToken` · `max_results` — query `MaxResults` · `event_status` — query `EventStatus` · `linked_account_id` — query `LinkedAccountId`
- **Returns (parsed)**: `ListHealthEventsOutput`
- **Returns (raw)**: `ApiResult[ListHealthEventsOutput, ListHealthEventsErrorBody]`
- **Error**: `ListHealthEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListHealthEventsOutput` | `amazon_cloudwatch/models/list_health_events_output.py` |
| `ListHealthEventsErrorBody` | `amazon_cloudwatch/errors/list_health_events_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.operations.list_instrumentation_configurations

- **Route**: `POST /list-instrumentation-configurations`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_instrumentation_configurations(*, body: ListInstrumentationConfigurationsRequest | ListInstrumentationConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `InstrumentationConfigurationsPage`
- **Returns (raw)**: `ApiResult[InstrumentationConfigurationsPage, ListInstrumentationConfigurationsErrorBody]`
- **Error**: `ListInstrumentationConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListInstrumentationConfigurationsRequest` | `amazon_cloudwatch/models/list_instrumentation_configurations_request.py` |
| `ListInstrumentationConfigurationsRequestDict` | `amazon_cloudwatch/models/list_instrumentation_configurations_request.py` |
| `InstrumentationConfigurationsPage` | `amazon_cloudwatch/models/instrumentation_configurations_page.py` |
| `ListInstrumentationConfigurationsErrorBody` | `amazon_cloudwatch/errors/list_instrumentation_configurations_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_internet_events

- **Route**: `GET /v20210603/InternetEvents`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def list_internet_events(*, next_token: str | None = None, internet_event_max_results: int | None = None, start_time: str | None = None, end_time: str | None = None, event_status: str | None = None, event_type: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `NextToken` · `internet_event_max_results` — query `InternetEventMaxResults` · `start_time` — query `StartTime` · `end_time` — query `EndTime` · `event_status` — query `EventStatus` · `event_type` — query `EventType`
- **Returns (parsed)**: `ListInternetEventsOutput`
- **Returns (raw)**: `ApiResult[ListInternetEventsOutput, ListInternetEventsErrorBody]`
- **Error**: `ListInternetEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListInternetEventsOutput` | `amazon_cloudwatch/models/list_internet_events_output.py` |
| `ListInternetEventsErrorBody` | `amazon_cloudwatch/errors/list_internet_events_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.operations.list_links

- **Route**: `POST /ListLinks`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_links(*, body: ListLinksRequest | ListLinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListLinksOutput`
- **Returns (raw)**: `ApiResult[ListLinksOutput, ListLinksErrorBody]`
- **Error**: `ListLinksErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamResourceNotFoundException` [404] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLinksRequest` | `amazon_cloudwatch/models/list_links_request.py` |
| `ListLinksRequestDict` | `amazon_cloudwatch/models/list_links_request.py` |
| `ListLinksOutput` | `amazon_cloudwatch/models/list_links_output.py` |
| `ListLinksErrorBody` | `amazon_cloudwatch/errors/list_links_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.list_log_pattern_sets

- **Route**: `POST /#ListLogPatternSets`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def list_log_pattern_sets(x_amz_target: XAmzTargetListLogPatternSetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLogPatternSetsErrorBody]`
- **Error**: `ListLogPatternSetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLogPatternSetsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_log_pattern_sets.py` |
| `ListLogPatternSetsErrorBody` | `amazon_cloudwatch/errors/list_log_pattern_sets_error.py` |

### client.operations.list_service_dependencies

- **Route**: `POST /service-dependencies`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_service_dependencies(start_time: str, end_time: str, *, max_results: int | None = None, next_token: str | None = None, body: ServiceDependenciesRequest | ServiceDependenciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `StartTime` · `end_time` — query `EndTime` · `max_results` — query `MaxResults` · `next_token` — query `NextToken` · `body` — JSON body
- **Returns (parsed)**: `ListServiceDependenciesOutput`
- **Returns (raw)**: `ApiResult[ListServiceDependenciesOutput, ListServiceDependenciesErrorBody]`
- **Error**: `ListServiceDependenciesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ServiceDependenciesRequest` | `amazon_cloudwatch/models/service_dependencies_request.py` |
| `ServiceDependenciesRequestDict` | `amazon_cloudwatch/models/service_dependencies_request.py` |
| `ListServiceDependenciesOutput` | `amazon_cloudwatch/models/list_service_dependencies_output.py` |
| `ListServiceDependenciesErrorBody` | `amazon_cloudwatch/errors/list_service_dependencies_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_service_dependents

- **Route**: `POST /service-dependents`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_service_dependents(start_time: str, end_time: str, *, max_results: int | None = None, next_token: str | None = None, body: ServiceDependentsRequest | ServiceDependentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `StartTime` · `end_time` — query `EndTime` · `max_results` — query `MaxResults` · `next_token` — query `NextToken` · `body` — JSON body
- **Returns (parsed)**: `ListServiceDependentsOutput`
- **Returns (raw)**: `ApiResult[ListServiceDependentsOutput, ListServiceDependentsErrorBody]`
- **Error**: `ListServiceDependentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ServiceDependentsRequest` | `amazon_cloudwatch/models/service_dependents_request.py` |
| `ServiceDependentsRequestDict` | `amazon_cloudwatch/models/service_dependents_request.py` |
| `ListServiceDependentsOutput` | `amazon_cloudwatch/models/list_service_dependents_output.py` |
| `ListServiceDependentsErrorBody` | `amazon_cloudwatch/errors/list_service_dependents_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_service_level_objective_exclusion_windows

- **Route**: `GET /slo/{Id}/exclusion-windows`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_service_level_objective_exclusion_windows(id_: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListServiceLevelObjectiveExclusionWindowsOutput`
- **Returns (raw)**: `ApiResult[ListServiceLevelObjectiveExclusionWindowsOutput, ListServiceLevelObjectiveExclusionWindowsErrorBody]`
- **Error**: `ListServiceLevelObjectiveExclusionWindowsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsResourceNotFoundException` [404] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListServiceLevelObjectiveExclusionWindowsOutput` | `amazon_cloudwatch/models/list_service_level_objective_exclusion_windows_output.py` |
| `ListServiceLevelObjectiveExclusionWindowsErrorBody` | `amazon_cloudwatch/errors/list_service_level_objective_exclusion_windows_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsResourceNotFoundException` | `amazon_cloudwatch/models/application_signals_resource_not_found_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_service_level_objectives

- **Route**: `POST /slos`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_service_level_objectives(*, operation_name: str | None = None, max_results: int | None = None, next_token: str | None = None, include_linked_accounts: bool | None = None, slo_owner_aws_account_id: str | None = None, body: SlosRequest | SlosRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `operation_name` — query `OperationName` · `max_results` — query `MaxResults` · `next_token` — query `NextToken` · `include_linked_accounts` — query `IncludeLinkedAccounts` · `slo_owner_aws_account_id` — query `SloOwnerAwsAccountId` · `body` — JSON body
- **Returns (parsed)**: `ListServiceLevelObjectivesOutput`
- **Returns (raw)**: `ApiResult[ListServiceLevelObjectivesOutput, ListServiceLevelObjectivesErrorBody]`
- **Error**: `ListServiceLevelObjectivesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SlosRequest` | `amazon_cloudwatch/models/slos_request.py` |
| `SlosRequestDict` | `amazon_cloudwatch/models/slos_request.py` |
| `ListServiceLevelObjectivesOutput` | `amazon_cloudwatch/models/list_service_level_objectives_output.py` |
| `ListServiceLevelObjectivesErrorBody` | `amazon_cloudwatch/errors/list_service_level_objectives_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_service_operations

- **Route**: `POST /service-operations`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_service_operations(start_time: str, end_time: str, *, max_results: int | None = None, next_token: str | None = None, body: ServiceOperationsRequest | ServiceOperationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `StartTime` · `end_time` — query `EndTime` · `max_results` — query `MaxResults` · `next_token` — query `NextToken` · `body` — JSON body
- **Returns (parsed)**: `ListServiceOperationsOutput`
- **Returns (raw)**: `ApiResult[ListServiceOperationsOutput, ListServiceOperationsErrorBody]`
- **Error**: `ListServiceOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ServiceOperationsRequest` | `amazon_cloudwatch/models/service_operations_request.py` |
| `ServiceOperationsRequestDict` | `amazon_cloudwatch/models/service_operations_request.py` |
| `ListServiceOperationsOutput` | `amazon_cloudwatch/models/list_service_operations_output.py` |
| `ListServiceOperationsErrorBody` | `amazon_cloudwatch/errors/list_service_operations_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_service_states

- **Route**: `POST /service/states`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_service_states(*, body: ServiceStatesRequest | ServiceStatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListServiceStatesOutput`
- **Returns (raw)**: `ApiResult[ListServiceStatesOutput, ListServiceStatesErrorBody]`
- **Error**: `ListServiceStatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ServiceStatesRequest` | `amazon_cloudwatch/models/service_states_request.py` |
| `ServiceStatesRequestDict` | `amazon_cloudwatch/models/service_states_request.py` |
| `ListServiceStatesOutput` | `amazon_cloudwatch/models/list_service_states_output.py` |
| `ListServiceStatesErrorBody` | `amazon_cloudwatch/errors/list_service_states_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_services

- **Route**: `GET /services`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_services(start_time: str, end_time: str, *, max_results: int | None = None, next_token: str | None = None, include_linked_accounts: bool | None = None, aws_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `StartTime` · `end_time` — query `EndTime` · `max_results` — query `MaxResults` · `next_token` — query `NextToken` · `include_linked_accounts` — query `IncludeLinkedAccounts` · `aws_account_id` — query `AwsAccountId`
- **Returns (parsed)**: `ListServicesOutput`
- **Returns (raw)**: `ApiResult[ListServicesOutput, ListServicesErrorBody]`
- **Error**: `ListServicesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListServicesOutput` | `amazon_cloudwatch/models/list_services_output.py` |
| `ListServicesErrorBody` | `amazon_cloudwatch/errors/list_services_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.list_sinks

- **Route**: `POST /ListSinks`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_sinks(*, body: ListSinksRequest | ListSinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListSinksOutput`
- **Returns (raw)**: `ApiResult[ListSinksOutput, ListSinksErrorBody]`
- **Error**: `ListSinksErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamResourceNotFoundException` [404] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSinksRequest` | `amazon_cloudwatch/models/list_sinks_request.py` |
| `ListSinksRequestDict` | `amazon_cloudwatch/models/list_sinks_request.py` |
| `ListSinksOutput` | `amazon_cloudwatch/models/list_sinks_output.py` |
| `ListSinksErrorBody` | `amazon_cloudwatch/errors/list_sinks_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.list_tags_log_group

- **Route**: `POST /#ListTagsLogGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_log_group(x_amz_target: XAmzTargetListTagsLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsLogGroupErrorBody]`
- **Error**: `ListTagsLogGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsLogGroupOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_list_tags_log_group.py` |
| `ListTagsLogGroupErrorBody` | `amazon_cloudwatch/errors/list_tags_log_group_error.py` |

### client.operations.put_bearer_token_authentication

- **Route**: `POST /#PutBearerTokenAuthentication`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_bearer_token_authentication(x_amz_target: XAmzTargetPutBearerTokenAuthenticationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutBearerTokenAuthenticationErrorBody]`
- **Error**: `PutBearerTokenAuthenticationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutBearerTokenAuthenticationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_bearer_token_authentication.py` |
| `PutBearerTokenAuthenticationErrorBody` | `amazon_cloudwatch/errors/put_bearer_token_authentication_error.py` |

### client.operations.put_destination_policy

- **Route**: `POST /#PutDestinationPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_destination_policy(x_amz_target: XAmzTargetPutDestinationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutDestinationPolicyErrorBody]`
- **Error**: `PutDestinationPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutDestinationPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_destination_policy.py` |
| `PutDestinationPolicyErrorBody` | `amazon_cloudwatch/errors/put_destination_policy_error.py` |

### client.operations.put_grouping_configuration

- **Route**: `PUT /grouping-configuration`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def put_grouping_configuration(*, body: GroupingConfigurationRequest | GroupingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutGroupingConfigurationOutput`
- **Returns (raw)**: `ApiResult[PutGroupingConfigurationOutput, PutGroupingConfigurationErrorBody]`
- **Error**: `PutGroupingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsAccessDeniedException` [403] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupingConfigurationRequest` | `amazon_cloudwatch/models/grouping_configuration_request.py` |
| `GroupingConfigurationRequestDict` | `amazon_cloudwatch/models/grouping_configuration_request.py` |
| `PutGroupingConfigurationOutput` | `amazon_cloudwatch/models/put_grouping_configuration_output.py` |
| `PutGroupingConfigurationErrorBody` | `amazon_cloudwatch/errors/put_grouping_configuration_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsAccessDeniedException` | `amazon_cloudwatch/models/application_signals_access_denied_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.put_log_events

- **Route**: `POST /#PutLogEvents`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_log_events(x_amz_target: XAmzTargetPutLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutLogEventsErrorBody]`
- **Error**: `PutLogEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutLogEventsOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_log_events.py` |
| `PutLogEventsErrorBody` | `amazon_cloudwatch/errors/put_log_events_error.py` |

### client.operations.put_log_group_deletion_protection

- **Route**: `POST /#PutLogGroupDeletionProtection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_log_group_deletion_protection(x_amz_target: XAmzTargetPutLogGroupDeletionProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutLogGroupDeletionProtectionErrorBody]`
- **Error**: `PutLogGroupDeletionProtectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutLogGroupDeletionProtectionOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_log_group_deletion_protection.py` |
| `PutLogGroupDeletionProtectionErrorBody` | `amazon_cloudwatch/errors/put_log_group_deletion_protection_error.py` |

### client.operations.put_retention_policy

- **Route**: `POST /#PutRetentionPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_retention_policy(x_amz_target: XAmzTargetPutRetentionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRetentionPolicyErrorBody]`
- **Error**: `PutRetentionPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRetentionPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_retention_policy.py` |
| `PutRetentionPolicyErrorBody` | `amazon_cloudwatch/errors/put_retention_policy_error.py` |

### client.operations.put_rum_events2

- **Route**: `POST /appmonitors/{Id}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_appmonitor_api`
- **Signature**: `def put_rum_events2(id_: str, *, body: AppmonitorsRequest | AppmonitorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutRumEvents2ErrorBody]`
- **Error**: `PutRumEvents2ErrorBody` — **Case A (typed)**
- **Error arms**: `RumValidationException` [400] · `RumAccessDeniedException` [403] · `RumResourceNotFoundException` [404] · `ThrottlingException` [429] · `RumInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AppmonitorsRequest` | `amazon_cloudwatch/models/appmonitors_request.py` |
| `AppmonitorsRequestDict` | `amazon_cloudwatch/models/appmonitors_request.py` |
| `PutRumEvents2ErrorBody` | `amazon_cloudwatch/errors/put_rum_events2_error.py` |
| `RumValidationException` | `amazon_cloudwatch/models/rum_validation_exception.py` |
| `RumAccessDeniedException` | `amazon_cloudwatch/models/rum_access_denied_exception.py` |
| `RumResourceNotFoundException` | `amazon_cloudwatch/models/rum_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_cloudwatch/models/throttling_exception.py` |
| `RumInternalServerException` | `amazon_cloudwatch/models/rum_internal_server_exception.py` |

### client.operations.put_sink_policy

- **Route**: `POST /PutSinkPolicy`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def put_sink_policy(*, body: PutSinkPolicyRequest | PutSinkPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutSinkPolicyOutput`
- **Returns (raw)**: `ApiResult[PutSinkPolicyOutput, PutSinkPolicyErrorBody]`
- **Error**: `PutSinkPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamResourceNotFoundException` [404] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutSinkPolicyRequest` | `amazon_cloudwatch/models/put_sink_policy_request.py` |
| `PutSinkPolicyRequestDict` | `amazon_cloudwatch/models/put_sink_policy_request.py` |
| `PutSinkPolicyOutput` | `amazon_cloudwatch/models/put_sink_policy_output.py` |
| `PutSinkPolicyErrorBody` | `amazon_cloudwatch/errors/put_sink_policy_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

### client.operations.put_storage_tier_policy

- **Route**: `POST /#PutStorageTierPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_storage_tier_policy(x_amz_target: XAmzTargetPutStorageTierPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutStorageTierPolicyErrorBody]`
- **Error**: `PutStorageTierPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutStorageTierPolicyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_put_storage_tier_policy.py` |
| `PutStorageTierPolicyErrorBody` | `amazon_cloudwatch/errors/put_storage_tier_policy_error.py` |

### client.operations.report_instrumentation_configuration_status

- **Route**: `POST /report-instrumentation-configuration-status`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def report_instrumentation_configuration_status(*, body: ReportInstrumentationConfigurationStatusRequest | ReportInstrumentationConfigurationStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ReportInstrumentationConfigurationStatusResponse`
- **Returns (raw)**: `ApiResult[ReportInstrumentationConfigurationStatusResponse, ReportInstrumentationConfigurationStatusErrorBody]`
- **Error**: `ReportInstrumentationConfigurationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportInstrumentationConfigurationStatusRequest` | `amazon_cloudwatch/models/report_instrumentation_configuration_status_request.py` |
| `ReportInstrumentationConfigurationStatusRequestDict` | `amazon_cloudwatch/models/report_instrumentation_configuration_status_request.py` |
| `ReportInstrumentationConfigurationStatusResponse` | `amazon_cloudwatch/models/report_instrumentation_configuration_status_response.py` |
| `ReportInstrumentationConfigurationStatusErrorBody` | `amazon_cloudwatch/errors/report_instrumentation_configuration_status_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.start_canary

- **Route**: `POST /canary/{Name}/start`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_canary(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartCanaryErrorBody]`
- **Error**: `StartCanaryErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsResourceNotFoundException` [404] · `ConflictException` [409] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartCanaryErrorBody` | `amazon_cloudwatch/errors/start_canary_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.start_canary_dry_run

- **Route**: `POST /canary/{Name}/dry-run/start`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_canary_dry_run(name: str, *, body: CanaryDryRunStartRequest | CanaryDryRunStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `StartCanaryDryRunResponse`
- **Returns (raw)**: `ApiResult[StartCanaryDryRunResponse, StartCanaryDryRunErrorBody]`
- **Error**: `StartCanaryDryRunErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsAccessDeniedException` [403] · `SyntheticsResourceNotFoundException` [404] · `ConflictException` [409] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CanaryDryRunStartRequest` | `amazon_cloudwatch/models/canary_dry_run_start_request.py` |
| `CanaryDryRunStartRequestDict` | `amazon_cloudwatch/models/canary_dry_run_start_request.py` |
| `StartCanaryDryRunResponse` | `amazon_cloudwatch/models/start_canary_dry_run_response.py` |
| `StartCanaryDryRunErrorBody` | `amazon_cloudwatch/errors/start_canary_dry_run_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsAccessDeniedException` | `amazon_cloudwatch/models/synthetics_access_denied_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.start_discovery

- **Route**: `POST /start-discovery`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def start_discovery(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartDiscoveryErrorBody]`
- **Error**: `StartDiscoveryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ApplicationSignalsAccessDeniedException` [403] · `ApplicationSignalsThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartDiscoveryErrorBody` | `amazon_cloudwatch/errors/start_discovery_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `ApplicationSignalsAccessDeniedException` | `amazon_cloudwatch/models/application_signals_access_denied_exception.py` |
| `ApplicationSignalsThrottlingException` | `amazon_cloudwatch/models/application_signals_throttling_exception.py` |

### client.operations.start_live_tail

- **Route**: `POST /#StartLiveTail`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_live_tail(x_amz_target: XAmzTargetStartLiveTailOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartLiveTailErrorBody]`
- **Error**: `StartLiveTailErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartLiveTailOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_start_live_tail.py` |
| `StartLiveTailErrorBody` | `amazon_cloudwatch/errors/start_live_tail_error.py` |

### client.operations.start_query

- **Route**: `POST /#StartQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_query(x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartQueryErrorBody]`
- **Error**: `StartQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartQueryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_start_query.py` |
| `StartQueryErrorBody` | `amazon_cloudwatch/errors/start_query_error.py` |

### client.operations.start_query_amazon_cloud_watch_operations_api

- **Route**: `POST /v20210603/Monitors/{MonitorName}/Queries`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def start_query_amazon_cloud_watch_operations_api(monitor_name: str, *, body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`
- **Params**: `monitor_name` — path `MonitorName` · `body` — JSON body
- **Returns (parsed)**: `StartQueryOutput`
- **Returns (raw)**: `ApiResult[StartQueryOutput, StartQueryAmazonCloudWatchOperationsApiErrorBody]`
- **Error**: `StartQueryAmazonCloudWatchOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V20210603MonitorsQueriesRequest` | `amazon_cloudwatch/models/v20210603_monitors_queries_request.py` |
| `V20210603MonitorsQueriesRequestDict` | `amazon_cloudwatch/models/v20210603_monitors_queries_request.py` |
| `StartQueryOutput` | `amazon_cloudwatch/models/start_query_output.py` |
| `StartQueryAmazonCloudWatchOperationsApiErrorBody` | `amazon_cloudwatch/errors/start_query_amazon_cloud_watch_operations_api_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.operations.stop_canary

- **Route**: `POST /canary/{Name}/stop`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def stop_canary(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopCanaryErrorBody]`
- **Error**: `StopCanaryErrorBody` — **Case A (typed)**
- **Error arms**: `SyntheticsValidationException` [400] · `SyntheticsResourceNotFoundException` [404] · `ConflictException` [409] · `SyntheticsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopCanaryErrorBody` | `amazon_cloudwatch/errors/stop_canary_error.py` |
| `SyntheticsValidationException` | `amazon_cloudwatch/models/synthetics_validation_exception.py` |
| `SyntheticsResourceNotFoundException` | `amazon_cloudwatch/models/synthetics_resource_not_found_exception.py` |
| `ConflictException` | `amazon_cloudwatch/models/conflict_exception.py` |
| `SyntheticsInternalServerException` | `amazon_cloudwatch/models/synthetics_internal_server_exception.py` |

### client.operations.stop_query

- **Route**: `POST /#StopQuery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_query(x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopQueryErrorBody]`
- **Error**: `StopQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopQueryOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_stop_query.py` |
| `StopQueryErrorBody` | `amazon_cloudwatch/errors/stop_query_error.py` |

### client.operations.stop_query_amazon_cloud_watch_operations_api

- **Route**: `DELETE /v20210603/Monitors/{MonitorName}/Queries/{QueryId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_monitors_api`
- **Signature**: `def stop_query_amazon_cloud_watch_operations_api(monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `monitor_name`, `query_id`
- **Params**: `monitor_name` — path `MonitorName` · `query_id` — path `QueryId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopQueryAmazonCloudWatchOperationsApiErrorBody]`
- **Error**: `StopQueryAmazonCloudWatchOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternetmonitorThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopQueryAmazonCloudWatchOperationsApiErrorBody` | `amazon_cloudwatch/errors/stop_query_amazon_cloud_watch_operations_api_error.py` |
| `ValidationException` | `amazon_cloudwatch/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_cloudwatch/models/access_denied_exception.py` |
| `InternetmonitorThrottlingException` | `amazon_cloudwatch/models/internetmonitor_throttling_exception.py` |
| `InternalServerException` | `amazon_cloudwatch/models/internal_server_exception.py` |

### client.operations.update_anomaly

- **Route**: `POST /#UpdateAnomaly`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_anomaly(x_amz_target: XAmzTargetUpdateAnomalyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAnomalyErrorBody]`
- **Error**: `UpdateAnomalyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAnomalyOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_anomaly.py` |
| `UpdateAnomalyErrorBody` | `amazon_cloudwatch/errors/update_anomaly_error.py` |

### client.operations.update_component_configuration

- **Route**: `POST /#UpdateComponentConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_watch_application_api`
- **Signature**: `def update_component_configuration(x_amz_target: XAmzTargetUpdateComponentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateComponentConfigurationErrorBody]`
- **Error**: `UpdateComponentConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateComponentConfigurationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_component_configuration.py` |
| `UpdateComponentConfigurationErrorBody` | `amazon_cloudwatch/errors/update_component_configuration_error.py` |

### client.operations.update_delivery_configuration

- **Route**: `POST /#UpdateDeliveryConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_delivery_configuration(x_amz_target: XAmzTargetUpdateDeliveryConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDeliveryConfigurationErrorBody]`
- **Error**: `UpdateDeliveryConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDeliveryConfigurationOrStr` | `amazon_cloudwatch/models/enums/x_amz_target_update_delivery_configuration.py` |
| `UpdateDeliveryConfigurationErrorBody` | `amazon_cloudwatch/errors/update_delivery_configuration_error.py` |

### client.operations.update_link

- **Route**: `POST /UpdateLink`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def update_link(*, body: UpdateLinkRequest | UpdateLinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateLinkOutput`
- **Returns (raw)**: `ApiResult[UpdateLinkOutput, UpdateLinkErrorBody]`
- **Error**: `UpdateLinkErrorBody` — **Case A (typed)**
- **Error arms**: `OamInvalidParameterException` [400] · `OamResourceNotFoundException` [404] · `OamInternalServiceFault` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateLinkRequest` | `amazon_cloudwatch/models/update_link_request.py` |
| `UpdateLinkRequestDict` | `amazon_cloudwatch/models/update_link_request.py` |
| `UpdateLinkOutput` | `amazon_cloudwatch/models/update_link_output.py` |
| `UpdateLinkErrorBody` | `amazon_cloudwatch/errors/update_link_error.py` |
| `OamInvalidParameterException` | `amazon_cloudwatch/models/oam_invalid_parameter_exception.py` |
| `OamResourceNotFoundException` | `amazon_cloudwatch/models/oam_resource_not_found_exception.py` |
| `OamInternalServiceFault` | `amazon_cloudwatch/models/oam_internal_service_fault.py` |

