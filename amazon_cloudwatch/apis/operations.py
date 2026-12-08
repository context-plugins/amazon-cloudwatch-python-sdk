from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.associate_kms_key_error import AssociateKmsKeyErrorBody, associate_kms_key_error_mapper
from ..errors.associate_resource_error import AssociateResourceErrorBody, associate_resource_error_mapper
from ..errors.batch_delete_instrumentation_configurations_error import (
    BatchDeleteInstrumentationConfigurationsErrorBody,
    batch_delete_instrumentation_configurations_error_mapper,
)
from ..errors.batch_get_service_level_objective_budget_report_error import (
    BatchGetServiceLevelObjectiveBudgetReportErrorBody,
    batch_get_service_level_objective_budget_report_error_mapper,
)
from ..errors.batch_update_exclusion_windows_error import (
    BatchUpdateExclusionWindowsErrorBody,
    batch_update_exclusion_windows_error_mapper,
)
from ..errors.create_instrumentation_configuration_error import (
    CreateInstrumentationConfigurationErrorBody,
    create_instrumentation_configuration_error_mapper,
)
from ..errors.create_link_error import CreateLinkErrorBody, create_link_error_mapper
from ..errors.create_sink_error import CreateSinkErrorBody, create_sink_error_mapper
from ..errors.delete_grouping_configuration_error import (
    DeleteGroupingConfigurationErrorBody,
    delete_grouping_configuration_error_mapper,
)
from ..errors.delete_instrumentation_configuration_error import (
    DeleteInstrumentationConfigurationErrorBody,
    delete_instrumentation_configuration_error_mapper,
)
from ..errors.delete_link_error import DeleteLinkErrorBody, delete_link_error_mapper
from ..errors.delete_retention_policy_error import DeleteRetentionPolicyErrorBody, delete_retention_policy_error_mapper
from ..errors.delete_sink_error import DeleteSinkErrorBody, delete_sink_error_mapper
from ..errors.describe_canaries2_error import DescribeCanaries2ErrorBody, describe_canaries2_error_mapper
from ..errors.describe_canaries_last_run2_error import (
    DescribeCanariesLastRun2ErrorBody,
    describe_canaries_last_run2_error_mapper,
)
from ..errors.describe_component_configuration_error import (
    DescribeComponentConfigurationErrorBody,
    describe_component_configuration_error_mapper,
)
from ..errors.describe_component_configuration_recommendation_error import (
    DescribeComponentConfigurationRecommendationErrorBody,
    describe_component_configuration_recommendation_error_mapper,
)
from ..errors.describe_configuration_templates_error import (
    DescribeConfigurationTemplatesErrorBody,
    describe_configuration_templates_error_mapper,
)
from ..errors.describe_field_indexes_error import DescribeFieldIndexesErrorBody, describe_field_indexes_error_mapper
from ..errors.describe_import_task_batches_error import (
    DescribeImportTaskBatchesErrorBody,
    describe_import_task_batches_error_mapper,
)
from ..errors.describe_observation_error import DescribeObservationErrorBody, describe_observation_error_mapper
from ..errors.describe_problem_observations_error import (
    DescribeProblemObservationsErrorBody,
    describe_problem_observations_error_mapper,
)
from ..errors.describe_runtime_versions_error import (
    DescribeRuntimeVersionsErrorBody,
    describe_runtime_versions_error_mapper,
)
from ..errors.disassociate_kms_key_error import DisassociateKmsKeyErrorBody, disassociate_kms_key_error_mapper
from ..errors.disassociate_resource_error import DisassociateResourceErrorBody, disassociate_resource_error_mapper
from ..errors.filter_log_events_error import FilterLogEventsErrorBody, filter_log_events_error_mapper
from ..errors.get_app_monitor_data_error import GetAppMonitorDataErrorBody, get_app_monitor_data_error_mapper
from ..errors.get_canary_runs_error import GetCanaryRunsErrorBody, get_canary_runs_error_mapper
from ..errors.get_health_event_error import GetHealthEventErrorBody, get_health_event_error_mapper
from ..errors.get_instrumentation_configuration_error import (
    GetInstrumentationConfigurationErrorBody,
    get_instrumentation_configuration_error_mapper,
)
from ..errors.get_instrumentation_configuration_status_error import (
    GetInstrumentationConfigurationStatusErrorBody,
    get_instrumentation_configuration_status_error_mapper,
)
from ..errors.get_internet_event_error import GetInternetEventErrorBody, get_internet_event_error_mapper
from ..errors.get_link_error import GetLinkErrorBody, get_link_error_mapper
from ..errors.get_log_events_error import GetLogEventsErrorBody, get_log_events_error_mapper
from ..errors.get_log_fields_error import GetLogFieldsErrorBody, get_log_fields_error_mapper
from ..errors.get_log_group_fields_error import GetLogGroupFieldsErrorBody, get_log_group_fields_error_mapper
from ..errors.get_log_object_error import GetLogObjectErrorBody, get_log_object_error_mapper
from ..errors.get_log_record_error import GetLogRecordErrorBody, get_log_record_error_mapper
from ..errors.get_query_results_amazon_cloud_watch_operations_api_error import (
    GetQueryResultsAmazonCloudWatchOperationsApiErrorBody,
    get_query_results_amazon_cloud_watch_operations_api_error_mapper,
)
from ..errors.get_query_results_error import GetQueryResultsErrorBody, get_query_results_error_mapper
from ..errors.get_query_status_error import GetQueryStatusErrorBody, get_query_status_error_mapper
from ..errors.get_scheduled_query_history_error import (
    GetScheduledQueryHistoryErrorBody,
    get_scheduled_query_history_error_mapper,
)
from ..errors.get_service_error import GetServiceErrorBody, get_service_error_mapper
from ..errors.get_sink_error import GetSinkErrorBody, get_sink_error_mapper
from ..errors.get_sink_policy_error import GetSinkPolicyErrorBody, get_sink_policy_error_mapper
from ..errors.get_storage_tier_policy_error import GetStorageTierPolicyErrorBody, get_storage_tier_policy_error_mapper
from ..errors.list_aggregate_log_group_summaries_error import (
    ListAggregateLogGroupSummariesErrorBody,
    list_aggregate_log_group_summaries_error_mapper,
)
from ..errors.list_anomalies_error import ListAnomaliesErrorBody, list_anomalies_error_mapper
from ..errors.list_app_monitors2_error import ListAppMonitors2ErrorBody, list_app_monitors2_error_mapper
from ..errors.list_associated_groups2_error import ListAssociatedGroups2ErrorBody, list_associated_groups2_error_mapper
from ..errors.list_attached_links_error import ListAttachedLinksErrorBody, list_attached_links_error_mapper
from ..errors.list_audit_findings_error import ListAuditFindingsErrorBody, list_audit_findings_error_mapper
from ..errors.list_configuration_history_error import (
    ListConfigurationHistoryErrorBody,
    list_configuration_history_error_mapper,
)
from ..errors.list_entity_events_error import ListEntityEventsErrorBody, list_entity_events_error_mapper
from ..errors.list_group_resources_error import ListGroupResourcesErrorBody, list_group_resources_error_mapper
from ..errors.list_grouping_attribute_definitions_error import (
    ListGroupingAttributeDefinitionsErrorBody,
    list_grouping_attribute_definitions_error_mapper,
)
from ..errors.list_groups2_error import ListGroups2ErrorBody, list_groups2_error_mapper
from ..errors.list_health_events_error import ListHealthEventsErrorBody, list_health_events_error_mapper
from ..errors.list_instrumentation_configurations_error import (
    ListInstrumentationConfigurationsErrorBody,
    list_instrumentation_configurations_error_mapper,
)
from ..errors.list_internet_events_error import ListInternetEventsErrorBody, list_internet_events_error_mapper
from ..errors.list_links_error import ListLinksErrorBody, list_links_error_mapper
from ..errors.list_log_pattern_sets_error import ListLogPatternSetsErrorBody, list_log_pattern_sets_error_mapper
from ..errors.list_service_dependencies_error import (
    ListServiceDependenciesErrorBody,
    list_service_dependencies_error_mapper,
)
from ..errors.list_service_dependents_error import ListServiceDependentsErrorBody, list_service_dependents_error_mapper
from ..errors.list_service_level_objective_exclusion_windows_error import (
    ListServiceLevelObjectiveExclusionWindowsErrorBody,
    list_service_level_objective_exclusion_windows_error_mapper,
)
from ..errors.list_service_level_objectives_error import (
    ListServiceLevelObjectivesErrorBody,
    list_service_level_objectives_error_mapper,
)
from ..errors.list_service_operations_error import ListServiceOperationsErrorBody, list_service_operations_error_mapper
from ..errors.list_service_states_error import ListServiceStatesErrorBody, list_service_states_error_mapper
from ..errors.list_services_error import ListServicesErrorBody, list_services_error_mapper
from ..errors.list_sinks_error import ListSinksErrorBody, list_sinks_error_mapper
from ..errors.list_tags_log_group_error import ListTagsLogGroupErrorBody, list_tags_log_group_error_mapper
from ..errors.put_bearer_token_authentication_error import (
    PutBearerTokenAuthenticationErrorBody,
    put_bearer_token_authentication_error_mapper,
)
from ..errors.put_destination_policy_error import PutDestinationPolicyErrorBody, put_destination_policy_error_mapper
from ..errors.put_grouping_configuration_error import (
    PutGroupingConfigurationErrorBody,
    put_grouping_configuration_error_mapper,
)
from ..errors.put_log_events_error import PutLogEventsErrorBody, put_log_events_error_mapper
from ..errors.put_log_group_deletion_protection_error import (
    PutLogGroupDeletionProtectionErrorBody,
    put_log_group_deletion_protection_error_mapper,
)
from ..errors.put_retention_policy_error import PutRetentionPolicyErrorBody, put_retention_policy_error_mapper
from ..errors.put_rum_events2_error import PutRumEvents2ErrorBody, put_rum_events2_error_mapper
from ..errors.put_sink_policy_error import PutSinkPolicyErrorBody, put_sink_policy_error_mapper
from ..errors.put_storage_tier_policy_error import PutStorageTierPolicyErrorBody, put_storage_tier_policy_error_mapper
from ..errors.report_instrumentation_configuration_status_error import (
    ReportInstrumentationConfigurationStatusErrorBody,
    report_instrumentation_configuration_status_error_mapper,
)
from ..errors.start_canary_dry_run_error import StartCanaryDryRunErrorBody, start_canary_dry_run_error_mapper
from ..errors.start_canary_error import StartCanaryErrorBody, start_canary_error_mapper
from ..errors.start_discovery_error import StartDiscoveryErrorBody, start_discovery_error_mapper
from ..errors.start_live_tail_error import StartLiveTailErrorBody, start_live_tail_error_mapper
from ..errors.start_query_amazon_cloud_watch_operations_api_error import (
    StartQueryAmazonCloudWatchOperationsApiErrorBody,
    start_query_amazon_cloud_watch_operations_api_error_mapper,
)
from ..errors.start_query_error import StartQueryErrorBody, start_query_error_mapper
from ..errors.stop_canary_error import StopCanaryErrorBody, stop_canary_error_mapper
from ..errors.stop_query_amazon_cloud_watch_operations_api_error import (
    StopQueryAmazonCloudWatchOperationsApiErrorBody,
    stop_query_amazon_cloud_watch_operations_api_error_mapper,
)
from ..errors.stop_query_error import StopQueryErrorBody, stop_query_error_mapper
from ..errors.update_anomaly_error import UpdateAnomalyErrorBody, update_anomaly_error_mapper
from ..errors.update_component_configuration_error import (
    UpdateComponentConfigurationErrorBody,
    update_component_configuration_error_mapper,
)
from ..errors.update_delivery_configuration_error import (
    UpdateDeliveryConfigurationErrorBody,
    update_delivery_configuration_error_mapper,
)
from ..errors.update_link_error import UpdateLinkErrorBody, update_link_error_mapper
from ..models.appmonitor_data_request import AppmonitorDataRequest, AppmonitorDataRequestDict
from ..models.appmonitors_request import AppmonitorsRequest, AppmonitorsRequestDict
from ..models.audit_findings_request import AuditFindingsRequest, AuditFindingsRequestDict
from ..models.batch_delete_instrumentation_configurations_request import (
    BatchDeleteInstrumentationConfigurationsRequest,
    BatchDeleteInstrumentationConfigurationsRequestDict,
)
from ..models.batch_delete_instrumentation_configurations_response import (
    BatchDeleteInstrumentationConfigurationsResponse,
)
from ..models.batch_get_service_level_objective_budget_report_output import (
    BatchGetServiceLevelObjectiveBudgetReportOutput,
)
from ..models.batch_update_exclusion_windows_output import BatchUpdateExclusionWindowsOutput
from ..models.budget_report_request import BudgetReportRequest, BudgetReportRequestDict
from ..models.canaries_last_run_request import CanariesLastRunRequest, CanariesLastRunRequestDict
from ..models.canaries_request import CanariesRequest, CanariesRequestDict
from ..models.canary_dry_run_start_request import CanaryDryRunStartRequest, CanaryDryRunStartRequestDict
from ..models.canary_runs_request import CanaryRunsRequest, CanaryRunsRequestDict
from ..models.create_instrumentation_configuration_request import (
    CreateInstrumentationConfigurationRequest,
    CreateInstrumentationConfigurationRequestDict,
)
from ..models.create_instrumentation_configuration_response import CreateInstrumentationConfigurationResponse
from ..models.create_link_output import CreateLinkOutput
from ..models.create_link_request import CreateLinkRequest, CreateLinkRequestDict
from ..models.create_sink_output import CreateSinkOutput
from ..models.create_sink_request import CreateSinkRequest, CreateSinkRequestDict
from ..models.delete_instrumentation_configuration_request import (
    DeleteInstrumentationConfigurationRequest,
    DeleteInstrumentationConfigurationRequestDict,
)
from ..models.delete_instrumentation_configuration_response import DeleteInstrumentationConfigurationResponse
from ..models.delete_link_request import DeleteLinkRequest, DeleteLinkRequestDict
from ..models.delete_sink_request import DeleteSinkRequest, DeleteSinkRequestDict
from ..models.describe_canaries_last_run_response import DescribeCanariesLastRunResponse
from ..models.describe_canaries_response import DescribeCanariesResponse
from ..models.describe_runtime_versions_response import DescribeRuntimeVersionsResponse
from ..models.enums.x_amz_target_amazon_cloud_watch_operations_api import XAmzTargetAmazonCloudWatchOperationsApiOrStr
from ..models.enums.x_amz_target_associate_kms_key import XAmzTargetAssociateKmsKeyOrStr
from ..models.enums.x_amz_target_delete_retention_policy import XAmzTargetDeleteRetentionPolicyOrStr
from ..models.enums.x_amz_target_describe_component_configuration import XAmzTargetDescribeComponentConfigurationOrStr
from ..models.enums.x_amz_target_describe_component_configuration_recommendation import (
    XAmzTargetDescribeComponentConfigurationRecommendationOrStr,
)
from ..models.enums.x_amz_target_describe_configuration_templates import XAmzTargetDescribeConfigurationTemplatesOrStr
from ..models.enums.x_amz_target_describe_field_indexes import XAmzTargetDescribeFieldIndexesOrStr
from ..models.enums.x_amz_target_describe_import_task_batches import XAmzTargetDescribeImportTaskBatchesOrStr
from ..models.enums.x_amz_target_describe_observation import XAmzTargetDescribeObservationOrStr
from ..models.enums.x_amz_target_describe_problem_observations import XAmzTargetDescribeProblemObservationsOrStr
from ..models.enums.x_amz_target_disassociate_kms_key import XAmzTargetDisassociateKmsKeyOrStr
from ..models.enums.x_amz_target_get_log_events import XAmzTargetGetLogEventsOrStr
from ..models.enums.x_amz_target_get_log_fields import XAmzTargetGetLogFieldsOrStr
from ..models.enums.x_amz_target_get_log_group_fields import XAmzTargetGetLogGroupFieldsOrStr
from ..models.enums.x_amz_target_get_log_object import XAmzTargetGetLogObjectOrStr
from ..models.enums.x_amz_target_get_log_record import XAmzTargetGetLogRecordOrStr
from ..models.enums.x_amz_target_get_query_results import XAmzTargetGetQueryResultsOrStr
from ..models.enums.x_amz_target_get_scheduled_query_history import XAmzTargetGetScheduledQueryHistoryOrStr
from ..models.enums.x_amz_target_get_storage_tier_policy import XAmzTargetGetStorageTierPolicyOrStr
from ..models.enums.x_amz_target_list_aggregate_log_group_summaries import XAmzTargetListAggregateLogGroupSummariesOrStr
from ..models.enums.x_amz_target_list_anomalies import XAmzTargetListAnomaliesOrStr
from ..models.enums.x_amz_target_list_configuration_history import XAmzTargetListConfigurationHistoryOrStr
from ..models.enums.x_amz_target_list_log_pattern_sets import XAmzTargetListLogPatternSetsOrStr
from ..models.enums.x_amz_target_list_tags_log_group import XAmzTargetListTagsLogGroupOrStr
from ..models.enums.x_amz_target_put_bearer_token_authentication import XAmzTargetPutBearerTokenAuthenticationOrStr
from ..models.enums.x_amz_target_put_destination_policy import XAmzTargetPutDestinationPolicyOrStr
from ..models.enums.x_amz_target_put_log_events import XAmzTargetPutLogEventsOrStr
from ..models.enums.x_amz_target_put_log_group_deletion_protection import XAmzTargetPutLogGroupDeletionProtectionOrStr
from ..models.enums.x_amz_target_put_retention_policy import XAmzTargetPutRetentionPolicyOrStr
from ..models.enums.x_amz_target_put_storage_tier_policy import XAmzTargetPutStorageTierPolicyOrStr
from ..models.enums.x_amz_target_start_live_tail import XAmzTargetStartLiveTailOrStr
from ..models.enums.x_amz_target_start_query import XAmzTargetStartQueryOrStr
from ..models.enums.x_amz_target_stop_query import XAmzTargetStopQueryOrStr
from ..models.enums.x_amz_target_update_anomaly import XAmzTargetUpdateAnomalyOrStr
from ..models.enums.x_amz_target_update_component_configuration import XAmzTargetUpdateComponentConfigurationOrStr
from ..models.enums.x_amz_target_update_delivery_configuration import XAmzTargetUpdateDeliveryConfigurationOrStr
from ..models.events_request import EventsRequest, EventsRequestDict
from ..models.exclusion_windows_request import ExclusionWindowsRequest, ExclusionWindowsRequestDict
from ..models.get_app_monitor_data_response import GetAppMonitorDataResponse
from ..models.get_canary_runs_response import GetCanaryRunsResponse
from ..models.get_health_event_output import GetHealthEventOutput
from ..models.get_instrumentation_configuration_request import (
    GetInstrumentationConfigurationRequest,
    GetInstrumentationConfigurationRequestDict,
)
from ..models.get_instrumentation_configuration_response import GetInstrumentationConfigurationResponse
from ..models.get_instrumentation_configuration_status_request import (
    GetInstrumentationConfigurationStatusRequest,
    GetInstrumentationConfigurationStatusRequestDict,
)
from ..models.get_instrumentation_configuration_status_response import GetInstrumentationConfigurationStatusResponse
from ..models.get_internet_event_output import GetInternetEventOutput
from ..models.get_link_output import GetLinkOutput
from ..models.get_link_request import GetLinkRequest, GetLinkRequestDict
from ..models.get_query_results_output import GetQueryResultsOutput
from ..models.get_query_status_output import GetQueryStatusOutput
from ..models.get_service_output import GetServiceOutput
from ..models.get_sink_output import GetSinkOutput
from ..models.get_sink_policy_output import GetSinkPolicyOutput
from ..models.get_sink_policy_request import GetSinkPolicyRequest, GetSinkPolicyRequestDict
from ..models.get_sink_request import GetSinkRequest, GetSinkRequestDict
from ..models.group_associate_request import GroupAssociateRequest, GroupAssociateRequestDict
from ..models.group_disassociate_request import GroupDisassociateRequest, GroupDisassociateRequestDict
from ..models.group_resources_request import GroupResourcesRequest, GroupResourcesRequestDict
from ..models.grouping_configuration_request import GroupingConfigurationRequest, GroupingConfigurationRequestDict
from ..models.groups_request import GroupsRequest, GroupsRequestDict
from ..models.instrumentation_configurations_page import InstrumentationConfigurationsPage
from ..models.list_app_monitors_response import ListAppMonitorsResponse
from ..models.list_associated_groups_response import ListAssociatedGroupsResponse
from ..models.list_attached_links_output import ListAttachedLinksOutput
from ..models.list_attached_links_request import ListAttachedLinksRequest, ListAttachedLinksRequestDict
from ..models.list_audit_findings_output import ListAuditFindingsOutput
from ..models.list_entity_events_output import ListEntityEventsOutput
from ..models.list_group_resources_response import ListGroupResourcesResponse
from ..models.list_grouping_attribute_definitions_output import ListGroupingAttributeDefinitionsOutput
from ..models.list_groups_response import ListGroupsResponse
from ..models.list_health_events_output import ListHealthEventsOutput
from ..models.list_instrumentation_configurations_request import (
    ListInstrumentationConfigurationsRequest,
    ListInstrumentationConfigurationsRequestDict,
)
from ..models.list_internet_events_output import ListInternetEventsOutput
from ..models.list_links_output import ListLinksOutput
from ..models.list_links_request import ListLinksRequest, ListLinksRequestDict
from ..models.list_service_dependencies_output import ListServiceDependenciesOutput
from ..models.list_service_dependents_output import ListServiceDependentsOutput
from ..models.list_service_level_objective_exclusion_windows_output import (
    ListServiceLevelObjectiveExclusionWindowsOutput,
)
from ..models.list_service_level_objectives_output import ListServiceLevelObjectivesOutput
from ..models.list_service_operations_output import ListServiceOperationsOutput
from ..models.list_service_states_output import ListServiceStatesOutput
from ..models.list_services_output import ListServicesOutput
from ..models.list_sinks_output import ListSinksOutput
from ..models.list_sinks_request import ListSinksRequest, ListSinksRequestDict
from ..models.put_grouping_configuration_output import PutGroupingConfigurationOutput
from ..models.put_sink_policy_output import PutSinkPolicyOutput
from ..models.put_sink_policy_request import PutSinkPolicyRequest, PutSinkPolicyRequestDict
from ..models.report_instrumentation_configuration_status_request import (
    ReportInstrumentationConfigurationStatusRequest,
    ReportInstrumentationConfigurationStatusRequestDict,
)
from ..models.report_instrumentation_configuration_status_response import (
    ReportInstrumentationConfigurationStatusResponse,
)
from ..models.resource_groups_request import ResourceGroupsRequest, ResourceGroupsRequestDict
from ..models.runtime_versions_request import RuntimeVersionsRequest, RuntimeVersionsRequestDict
from ..models.service_dependencies_request import ServiceDependenciesRequest, ServiceDependenciesRequestDict
from ..models.service_dependents_request import ServiceDependentsRequest, ServiceDependentsRequestDict
from ..models.service_operations_request import ServiceOperationsRequest, ServiceOperationsRequestDict
from ..models.service_request import ServiceRequest, ServiceRequestDict
from ..models.service_states_request import ServiceStatesRequest, ServiceStatesRequestDict
from ..models.slos_request import SlosRequest, SlosRequestDict
from ..models.start_canary_dry_run_response import StartCanaryDryRunResponse
from ..models.start_query_output import StartQueryOutput
from ..models.update_link_output import UpdateLinkOutput
from ..models.update_link_request import UpdateLinkRequest, UpdateLinkRequestDict
from ..models.v20210603_monitors_queries_request import (
    V20210603MonitorsQueriesRequest,
    V20210603MonitorsQueriesRequestDict,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def associate_kms_key(
        self, x_amz_target: XAmzTargetAssociateKmsKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates the specified KMS key with either one log group in the account, or with all stored CloudWatch Logs
        query insights results in the account. When you use AssociateKmsKey, you specify either the logGroupName
        parameter or the resourceIdentifier parameter. You can't specify both of those parameters in the same operation.
        Specify the logGroupName parameter to cause log events ingested into that log group to be encrypted with that
        key. Only the log events ingested after the key is associated are encrypted with that key. Associating a KMS key
        with a log group overrides any existing associations between the log group and a KMS key. After a KMS key is
        associated with a log group, all newly ingested data for the log group is encrypted using the KMS key. This
        association is stored as long as the data encrypted with the KMS key is still within CloudWatch Logs. This
        enables CloudWatch Logs to decrypt this data whenever it is requested. Associating a key with a log group does
        not cause the results of queries of that log group to be encrypted with that key. To have query results
        encrypted with a KMS key, you must use an AssociateKmsKey operation with the resourceIdentifier parameter that

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_kms_key(x_amz_target, request_options=request_options))

    def associate_resource(
        self,
        group_identifier: str,
        *,
        body: GroupAssociateRequest | GroupAssociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a canary with a group. Using groups can help you with managing and automating your canaries, and
        you can also view aggregated run results and statistics for all canaries in a group. You must run this operation
        in the Region where the canary exists.

        Args:
            group_identifier: Specifies the group. You can specify the group name, the ARN, or the group ID as the
                GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsServiceQuotaExceededException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_resource(group_identifier, body=body, request_options=request_options)
        )

    def batch_delete_instrumentation_configurations(
        self,
        *,
        body: (
            BatchDeleteInstrumentationConfigurationsRequest | BatchDeleteInstrumentationConfigurationsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteInstrumentationConfigurationsResponse:
        """Deletes multiple instrumentation configurations in a single request. Supports two mutually exclusive
        selection methods: - By scope: Delete all configurations matching a Service + Environment + InstrumentationType
        - By ARN list: Delete specific configurations by providing a list of resource ARNs

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_delete_instrumentation_configurations(
                body=body, request_options=request_options
            ),
        )

    def batch_get_service_level_objective_budget_report(
        self,
        *,
        body: BudgetReportRequest | BudgetReportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetServiceLevelObjectiveBudgetReportOutput:
        """Use this operation to retrieve one or more service level objective (SLO) budget reports. An error budget is
        the amount of time or requests in an unhealthy state that your service can accumulate during an interval before
        your overall SLO budget health is breached and the SLO is considered to be unmet. For example, an SLO with a
        threshold of 99.95% and a monthly interval translates to an error budget of 21.9 minutes of downtime in a 30-day
        month. Budget reports include a health indicator, the attainment value, and remaining budget. For more
        information about SLO error budgets, see SLO concepts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_service_level_objective_budget_report(
                body=body, request_options=request_options
            ),
        )

    def batch_update_exclusion_windows(
        self,
        *,
        body: ExclusionWindowsRequest | ExclusionWindowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchUpdateExclusionWindowsOutput:
        """Add or remove time window exclusions for one or more Service Level Objectives (SLOs).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_update_exclusion_windows(body=body, request_options=request_options)
        )

    def create_instrumentation_configuration(
        self,
        *,
        body: CreateInstrumentationConfigurationRequest | CreateInstrumentationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateInstrumentationConfigurationResponse:
        """Creates a dynamic instrumentation configuration for a specific code or endpoint location within a service and
        environment. Configurations are immutable after creation. For BREAKPOINT type configurations, they expire after
        24 hours unless a shorter expiration is provided. For PROBE type configurations, they persist until explicitly
        deleted; an expiration cannot be set for PROBE configurations. If a configuration already exists for the same
        service, environment, signal type, and location, this operation returns a conflict instead of overwriting it.
        Use attribute filters and capture settings to control where the instrumentation runs and which data is
        collected.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException ThrottlingException ValidationException ``error``
                is ``ValidationException | ApplicationSignalsServiceQuotaExceededException |
                ApplicationSignalsConflictException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.create_instrumentation_configuration(body=body, request_options=request_options)
        )

    def create_link(
        self,
        *,
        body: CreateLinkRequest | CreateLinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLinkOutput:
        """Creates a link between a source account and a sink that you have created in a monitoring account. After the
        link is created, data is sent from the source account to the monitoring account. When you create a link, you can
        optionally specify filters that specify which metric namespaces and which log groups are shared from the source
        account to the monitoring account. Before you create a link, you must create a sink in the monitoring account
        and create a sink policy in that account. The sink policy must permit the source account to link to it. You can
        grant permission to source accounts by granting permission to an entire organization or to individual accounts.
        For more information, see CreateSink and PutSinkPolicy. Each monitoring account can be linked to as many as
        100,000 source accounts. Each source account can be linked to as many as five monitoring accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServiceFault InvalidParameterException;
                MissingRequiredParameterException ServiceQuotaExceededException ``error`` is
                ``OamInvalidParameterException | OamConflictException | OamServiceQuotaExceededException |
                OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.create_link(body=body, request_options=request_options))

    def create_sink(
        self,
        *,
        body: CreateSinkRequest | CreateSinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSinkOutput:
        """Use this to create a sink in the current account, so that it can be used as a monitoring account in
        CloudWatch cross-account observability. A sink is a resource that represents an attachment point in a monitoring
        account. Source accounts can link to the sink to send observability data. After you create a sink, you must
        create a sink policy that allows source accounts to attach to it. For more information, see PutSinkPolicy. Each
        account can contain one sink per Region. If you delete a sink, you can then create a new one in that Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServiceFault InvalidParameterException;
                MissingRequiredParameterException ServiceQuotaExceededException ``error`` is
                ``OamInvalidParameterException | OamConflictException | OamServiceQuotaExceededException |
                OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.create_sink(body=body, request_options=request_options))

    def delete_grouping_configuration(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes the grouping configuration for this account. This removes all custom grouping attribute definitions
        that were previously configured.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsAccessDeniedException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.delete_grouping_configuration(request_options=request_options))

    def delete_instrumentation_configuration(
        self,
        *,
        body: DeleteInstrumentationConfigurationRequest | DeleteInstrumentationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteInstrumentationConfigurationResponse:
        """Deletes the specified instrumentation configuration. SDKs remove the instrumentation during their next sync
        after the configuration is deleted or expires.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_instrumentation_configuration(body=body, request_options=request_options)
        )

    def delete_link(
        self,
        *,
        body: DeleteLinkRequest | DeleteLinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a link between a monitoring account sink and a source account. You must run this operation in the
        source account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.delete_link(body=body, request_options=request_options))

    def delete_retention_policy(
        self, x_amz_target: XAmzTargetDeleteRetentionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified retention policy. Log events do not expire if they belong to log groups without a
        retention policy. If an account-level retention policy applies to this log group, the log group uses the
        retention period from that policy. For more information about account-level retention policies, see
        PutAccountPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_retention_policy(x_amz_target, request_options=request_options))

    def delete_sink(
        self,
        *,
        body: DeleteSinkRequest | DeleteSinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a sink. You must delete all links to a sink before you can delete that sink.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServiceFault InvalidParameterException;
                MissingRequiredParameterException ResourceNotFoundException ``error`` is ``OamInvalidParameterException
                | OamResourceNotFoundException | OamConflictException | OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.delete_sink(body=body, request_options=request_options))

    def describe_canaries2(
        self,
        *,
        body: CanariesRequest | CanariesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeCanariesResponse:
        """This operation returns a list of the canaries in your account, along with full details about each canary.
        This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify
        the Names parameter, the operation is successful only if you have authorization to view all the canaries that
        you specify in your request. If you do not have permission to view any of the canaries, the request fails with a
        403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_canaries2(body=body, request_options=request_options))

    def describe_canaries_last_run2(
        self,
        *,
        body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeCanariesLastRunResponse:
        """Use this operation to see information from the most recent run of each canary that you have created. This
        operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the
        Names parameter, the operation is successful only if you have authorization to view all the canaries that you
        specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403
        response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_canaries_last_run2(body=body, request_options=request_options))

    def describe_component_configuration(
        self,
        x_amz_target: XAmzTargetDescribeComponentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the monitoring configuration of the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_component_configuration(x_amz_target, request_options=request_options)
        )

    def describe_component_configuration_recommendation(
        self,
        x_amz_target: XAmzTargetDescribeComponentConfigurationRecommendationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the recommended monitoring configuration of the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_component_configuration_recommendation(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_configuration_templates(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationTemplatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Use this operation to return the valid and default values that are used when creating delivery sources,
        delivery destinations, and deliveries. For more information about deliveries, see CreateDelivery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ThrottlingException; ValidationException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_configuration_templates(x_amz_target, request_options=request_options)
        )

    def describe_field_indexes(
        self, x_amz_target: XAmzTargetDescribeFieldIndexesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of field indexes discovered in log data. By default, the response includes the DEFAULT,
        CUSTOM, and INACTIVE index categories. To return indexes from other categories, use the indexCategories
        parameter. For more information about field index policies, see PutIndexPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_field_indexes(x_amz_target, request_options=request_options))

    def describe_import_task_batches(
        self,
        x_amz_target: XAmzTargetDescribeImportTaskBatchesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets detailed information about the individual batches within an import task, including their status and any
        error messages. For CloudTrail Event Data Store sources, a batch refers to a subset of stored events grouped by
        their eventTime.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_import_task_batches(x_amz_target, request_options=request_options)
        )

    def describe_observation(
        self, x_amz_target: XAmzTargetDescribeObservationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes an anomaly or error with the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_observation(x_amz_target, request_options=request_options))

    def describe_problem_observations(
        self,
        x_amz_target: XAmzTargetDescribeProblemObservationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the anomalies or errors associated with the problem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_problem_observations(x_amz_target, request_options=request_options)
        )

    def describe_runtime_versions(
        self,
        *,
        body: RuntimeVersionsRequest | RuntimeVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeRuntimeVersionsResponse:
        """Returns a list of Synthetics canary runtime versions. For more information, see Canary Runtime Versions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_runtime_versions(body=body, request_options=request_options))

    def disassociate_kms_key(
        self, x_amz_target: XAmzTargetDisassociateKmsKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disassociates the specified KMS key from the specified log group or from all CloudWatch Logs Insights query
        results in the account. When you use DisassociateKmsKey, you specify either the logGroupName parameter or the
        resourceIdentifier parameter. You can't specify both of those parameters in the same operation. Specify the
        logGroupName parameter to stop using the KMS key to encrypt future log events ingested and stored in the log
        group. Instead, they will be encrypted with the default CloudWatch Logs method. The log events that were
        ingested while the key was associated with the log group are still encrypted with that key. Therefore,
        CloudWatch Logs will need permissions for the key whenever that data is accessed. Specify the resourceIdentifier
        parameter with the query-result resource to stop using the KMS key to encrypt the results of all future
        StartQuery operations in the account. They will instead be encrypted with the default CloudWatch Logs method.
        The results from queries that ran while the key was associated with the account are still encrypted with that
        key. Therefore, CloudWatch Logs will need permissions for the key whenever that data is accessed. It can take up
        to 5 mi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_kms_key(x_amz_target, request_options=request_options))

    def disassociate_resource(
        self,
        group_identifier: str,
        *,
        body: GroupDisassociateRequest | GroupDisassociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes a canary from a group. You must run this operation in the Region where the canary exists.

        Args:
            group_identifier: Specifies the group. You can specify the group name, the ARN, or the group ID as the
                GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_resource(group_identifier, body=body, request_options=request_options)
        )

    def filter_log_events(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists log events from the specified log group. You can list all the log events or filter the results using
        one or more of the following: A filter pattern A time range The log stream name, or a log stream name prefix
        that matches multiple log streams You must have the logs:FilterLogEvents permission to perform this operation.
        You can specify the log group to search by using either logGroupIdentifier or logGroupName. You must include one
        of these two parameters, but you can't include both. FilterLogEvents is a paginated operation. Each page
        returned can contain up to 1 MB of log events or up to 10,000 log events. A returned page might only be
        partially full, or even empty. For example, if the result of a query would return 15,000 log events, the first
        page isn't guaranteed to have 10,000 log events even if they all fit into 1 MB. Partially full or empty pages
        don't necessarily mean that pagination is finished. If the results include a nextToken, there might be more log
        events available. You can return these additional log events by providing the nextToken in a subsequent
        FilterLogEvents operation. If the results don't include a nextToken, then pagination is finished. Specifying the
        l

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.filter_log_events(x_amz_target, request_options=request_options))

    def get_app_monitor_data(
        self,
        name: str,
        *,
        body: AppmonitorDataRequest | AppmonitorDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAppMonitorDataResponse:
        """Retrieves the raw performance events that RUM has collected from your web application, so that you can do
        your own processing or analysis of this data.

        Args:
            name: The name of the app monitor that collected the data that you want to retrieve.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException |
                RumResourceNotFoundException | ThrottlingException | RumInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_app_monitor_data(name, body=body, request_options=request_options))

    def get_canary_runs(
        self,
        name: str,
        *,
        body: CanaryRunsRequest | CanaryRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCanaryRunsResponse:
        """Retrieves a list of runs for a specified canary.

        Args:
            name: The name of the canary that you want to see runs for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``SyntheticsValidationException | SyntheticsResourceNotFoundException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_canary_runs(name, body=body, request_options=request_options))

    def get_health_event(
        self,
        monitor_name: str,
        event_id: str,
        *,
        linked_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetHealthEventOutput:
        """Gets information that Amazon CloudWatch Internet Monitor has created and stored about a health event for a
        specified monitor. This information includes the impacted locations, and all the information related to the
        event, by location. The information returned includes the impact on performance, availability, and round-trip
        time, information about the network providers (ASNs), the event type, and so on. Information rolled up at the
        global traffic level is also returned, including the impact type and total traffic impact.

        Args:
            monitor_name: The name of the monitor.
            event_id: The internally-generated identifier of a health event. Because EventID contains the forward slash
                (“/”) character, you must URL-encode the EventID field in the request URL.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_health_event(
                monitor_name, event_id, linked_account_id=linked_account_id, request_options=request_options
            ),
        )

    def get_instrumentation_configuration(
        self,
        *,
        body: GetInstrumentationConfigurationRequest | GetInstrumentationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetInstrumentationConfigurationResponse:
        """Returns the details of a single instrumentation configuration identified by service, environment, signal
        type, and location. Use this to audit or display configuration details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.get_instrumentation_configuration(body=body, request_options=request_options)
        )

    def get_instrumentation_configuration_status(
        self,
        *,
        body: (
            GetInstrumentationConfigurationStatusRequest | GetInstrumentationConfigurationStatusRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetInstrumentationConfigurationStatusResponse:
        """Retrieves the status history for a single instrumentation configuration during a specified time range. The
        response lists when the configuration was ACTIVE, READY, ERROR, or DISABLED. If no status or time window is
        provided, the operation defaults to ACTIVE events from the last hour.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.get_instrumentation_configuration_status(body=body, request_options=request_options)
        )

    def get_internet_event(
        self, event_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetInternetEventOutput:
        """Gets information that Amazon CloudWatch Internet Monitor has generated about an internet event. Internet
        Monitor displays information about recent global health events, called internet events, on a global outages map
        that is available to all Amazon Web Services customers. The information returned here includes the impacted
        location, when the event started and (if the event is over) ended, the type of event (PERFORMANCE or
        AVAILABILITY), and the status (ACTIVE or RESOLVED).

        Args:
            event_id: The EventId of the internet event to return information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_internet_event(event_id, request_options=request_options))

    def get_link(
        self,
        *,
        body: GetLinkRequest | GetLinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetLinkOutput:
        """Returns complete information about one link. To use this operation, provide the link ARN. To retrieve a list
        of link ARNs, use ListLinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.get_link(body=body, request_options=request_options))

    def get_log_events(
        self, x_amz_target: XAmzTargetGetLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists log events from the specified log stream. You can list all of the log events or filter using a time
        range. GetLogEvents is a paginated operation. Each page returned can contain up to 1 MB of log events or up to
        10,000 log events. A returned page might only be partially full, or even empty. For example, if the result of a
        query would return 15,000 log events, the first page isn't guaranteed to have 10,000 log events even if they all
        fit into 1 MB. Partially full or empty pages don't necessarily mean that pagination is finished. As long as the
        nextBackwardToken or nextForwardToken returned is NOT equal to the nextToken that you passed into the API call,
        there might be more log events available. The token that you use depends on the direction you want to move in
        along the log stream. The returned tokens are never null. If you set startFromHead to true and you don’t include
        endTime in your request, you can end up in a situation where the pagination doesn't terminate. This can happen
        when the new log events are being added to the target log streams faster than they are being read. This
        situation is a good use case for the CloudWatch Logs Live Tail feature. If you are using CloudWa

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_log_events(x_amz_target, request_options=request_options))

    def get_log_fields(
        self, x_amz_target: XAmzTargetGetLogFieldsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Discovers available fields for a specific data source and type. The response includes any field modifications
        introduced through pipelines, such as new fields or changed field types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_log_fields(x_amz_target, request_options=request_options))

    def get_log_group_fields(
        self, x_amz_target: XAmzTargetGetLogGroupFieldsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of the fields that are included in log events in the specified log group. Includes the
        percentage of log events that contain each field. The search is limited to a time period that you specify. This
        operation is used for discovering fields within log group events. For discovering fields across data sources,
        use the GetLogFields operation. You can specify the log group to search by using either logGroupIdentifier or
        logGroupName. You must specify one of these parameters, but you can't specify both. In the results, fields that
        start with @ are fields generated by CloudWatch Logs. For example, @timestamp is the timestamp of each log
        event. For more information about the fields that are generated by CloudWatch logs, see Supported Logs and
        Discovered Fields. The response results are sorted by the frequency percentage, starting with the highest
        percentage. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring
        account and view data from the linked source accounts. For more information, see CloudWatch cross-account
        observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_log_group_fields(x_amz_target, request_options=request_options))

    def get_log_object(
        self, x_amz_target: XAmzTargetGetLogObjectOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a large logging object (LLO) and streams it back. This API is used to fetch the content of large
        portions of log events that have been ingested through the PutOpenTelemetryLogs API. When log events contain
        fields that would cause the total event size to exceed 1MB, CloudWatch Logs automatically processes up to 10
        fields, starting with the largest fields. Each field is truncated as needed to keep the total event size as
        close to 1MB as possible. The excess portions are stored as Large Log Objects (LLOs) and these fields are
        processed separately and LLO reference system fields (in the format @ptr.$[path.to.field]) are added. The path
        in the reference field reflects the original JSON structure where the large field was located. For example, this
        could be @ptr.$['input']['message'], @ptr.$['AAA']['BBB']['CCC']['DDD'], @ptr.$['AAA'], or any other path
        matching your log structure. The GetLogObject API routes requests using SDK host prefix injection. SDK versions
        released before April 1, 2026 route to streaming-logs.Region.amazonaws.com, which does not support VPC
        endpoints. SDK versions released on or after April 1, 2026 route to stream-logs.Region.amazonaws.com, which
        supports

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                LimitExceededException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_log_object(x_amz_target, request_options=request_options))

    def get_log_record(
        self, x_amz_target: XAmzTargetGetLogRecordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves all of the fields and values of a single log event. All fields are retrieved, even if the original
        query that produced the logRecordPointer retrieved only a subset of fields. Fields are returned as field
        name/field value pairs. The full unparsed log event is returned within @message.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_log_record(x_amz_target, request_options=request_options))

    def get_query_results(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the results from the specified query. Only the fields requested in the query are returned, along with
        a @ptr field, which is the identifier for the log record. You can use the value of @ptr in a GetLogRecord
        operation to get the full log record. GetQueryResults does not start running a query. To run a query, use
        StartQuery. For more information about how long results of previous queries are available, see CloudWatch Logs
        quotas. If the value of the Status field in the output is Running, this operation returns only partial results.
        If you see a value of Scheduled or Running for the status, you can retry the operation later to see the final
        results. This operation is used both for retrieving results from interactive queries and from automated
        scheduled query executions. Scheduled queries use GetQueryResults internally to retrieve query results for
        processing and delivery to configured destinations. You can retrieve up to 100,000 log event results from a
        query, if available, by using pagination. Use the nextToken returned in the response to request additional pages
        of results, with each page returning up to 10,000 log events. This is only supported for Logs Insights QL and is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_query_results(x_amz_target, request_options=request_options))

    def get_query_results_amazon_cloud_watch_operations_api(
        self,
        monitor_name: str,
        query_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetQueryResultsOutput:
        """Return the data for a query with the Amazon CloudWatch Internet Monitor query interface. Specify the query
        that you want to return results for by providing a QueryId and a monitor name. For more information about using
        the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query interface in the
        Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to return data for.
            query_id: The ID of the query that you want to return data results for. A QueryId is an internally-generated
                identifier for a specific query.
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of query results that you want to return with this call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_query_results_amazon_cloud_watch_operations_api(
                monitor_name, query_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def get_query_status(
        self, monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetQueryStatusOutput:
        """Returns the current status of a query for the Amazon CloudWatch Internet Monitor query interface, for a
        specified query ID and monitor. When you run a query, check the status to make sure that the query has SUCCEEDED
        before you review the results. QUEUED: The query is scheduled to run. RUNNING: The query is in progress but not
        complete. SUCCEEDED: The query completed sucessfully. FAILED: The query failed due to an error. CANCELED: The
        query was canceled.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to return the status for. A QueryId is an internally-generated
                dentifier for a specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_query_status(monitor_name, query_id, request_options=request_options))

    def get_scheduled_query_history(
        self,
        x_amz_target: XAmzTargetGetScheduledQueryHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the execution history of a scheduled query within a specified time range, including query results
        and destination processing status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_scheduled_query_history(x_amz_target, request_options=request_options)
        )

    def get_service(
        self,
        start_time: str,
        end_time: str,
        *,
        body: ServiceRequest | ServiceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetServiceOutput:
        """Returns information about a service discovered by Application Signals.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.get_service(start_time, end_time, body=body, request_options=request_options)
        )

    def get_sink(
        self,
        *,
        body: GetSinkRequest | GetSinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSinkOutput:
        """Returns complete information about one monitoring account sink. To use this operation, provide the sink ARN.
        To retrieve a list of sink ARNs, use ListSinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.get_sink(body=body, request_options=request_options))

    def get_sink_policy(
        self,
        *,
        body: GetSinkPolicyRequest | GetSinkPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSinkPolicyOutput:
        """Returns the current sink policy attached to this sink. The sink policy specifies what accounts can attach to
        this sink as source accounts, and what types of data they can share.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.get_sink_policy(body=body, request_options=request_options))

    def get_storage_tier_policy(
        self, x_amz_target: XAmzTargetGetStorageTierPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the storage tier policy for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_storage_tier_policy(x_amz_target, request_options=request_options))

    def list_aggregate_log_group_summaries(
        self,
        x_amz_target: XAmzTargetListAggregateLogGroupSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an aggregate summary of all log groups in the Region grouped by specified data source
        characteristics. Supports optional filtering by log group class, name patterns, and data sources. If you perform
        this action in a monitoring account, you can also return aggregated summaries of log groups from source accounts
        that are linked to the monitoring account. For more information about using cross-account observability to set
        up monitoring accounts and source accounts, see CloudWatch cross-account observability. The operation aggregates
        log groups by data source name and type and optionally format, providing counts of log groups that share these
        characteristics. The operation paginates results. By default, it returns up to 50 results and includes a token
        to retrieve more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_aggregate_log_group_summaries(x_amz_target, request_options=request_options)
        )

    def list_anomalies(
        self, x_amz_target: XAmzTargetListAnomaliesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of anomalies that log anomaly detectors have found. For details about the structure format of
        each anomaly object that is returned, see the example in this section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_anomalies(x_amz_target, request_options=request_options))

    def list_app_monitors2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAppMonitorsResponse:
        """Returns a list of the Amazon CloudWatch RUM app monitors in the account.

        Args:
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RumValidationException | RumAccessDeniedException | ThrottlingException | RumInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_app_monitors2(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_associated_groups2(
        self,
        resource_arn: str,
        *,
        body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssociatedGroupsResponse:
        """Returns a list of the groups that the specified canary is associated with. The canary that you specify must
        be in the current Region.

        Args:
            resource_arn: The ARN of the canary that you want to view groups for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``SyntheticsValidationException | SyntheticsResourceNotFoundException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_associated_groups2(resource_arn, body=body, request_options=request_options)
        )

    def list_attached_links(
        self,
        *,
        body: ListAttachedLinksRequest | ListAttachedLinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAttachedLinksOutput:
        """Returns a list of source account links that are linked to this monitoring account sink. To use this
        operation, provide the sink ARN. To retrieve a list of sink ARNs, use ListSinks. To find a list of links for one
        source account, use ListLinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.list_attached_links(body=body, request_options=request_options))

    def list_audit_findings(
        self,
        start_time: str,
        end_time: str,
        *,
        body: AuditFindingsRequest | AuditFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAuditFindingsOutput:
        """Returns a list of audit findings that provide automated analysis of service behavior and root cause analysis.
        These findings help identify the most significant observations about your services, including performance
        issues, anomalies, and potential problems. The findings are generated using heuristic algorithms based on
        established troubleshooting patterns.

        Args:
            start_time: The start of the time period to retrieve audit findings for. When used in a raw HTTP Query API,
                it is formatted as epoch time in seconds. For example, 1698778057
            end_time: The end of the time period to retrieve audit findings for. When used in a raw HTTP Query API, it
                is formatted as epoch time in seconds. For example, 1698778057
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_audit_findings(
                start_time, end_time, body=body, request_options=request_options
            ),
        )

    def list_configuration_history(
        self,
        x_amz_target: XAmzTargetListConfigurationHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the INFO, WARN, and ERROR events for periodic configuration updates performed by Application Insights.
        Examples of events represented are: INFO: creating a new alarm or updating an alarm threshold. WARN: alarm not
        created due to insufficient data points used to predict thresholds. ERROR: alarm not created due to permission
        errors or exceeding quotas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_configuration_history(x_amz_target, request_options=request_options))

    def list_entity_events(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: EventsRequest | EventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEntityEventsOutput:
        """Returns a list of change events for a specific entity, such as deployments, configuration changes, or other
        state-changing activities. This operation helps track the history of changes that may have affected service
        performance.

        Args:
            max_results: The maximum number of change events to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of change
                events.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_entity_events(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    def list_group_resources(
        self,
        group_identifier: str,
        *,
        body: GroupResourcesRequest | GroupResourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroupResourcesResponse:
        """This operation returns a list of the ARNs of the canaries that are associated with the specified group.

        Args:
            group_identifier: Specifies the group to return information for. You can specify the group name, the ARN, or
                the group ID as the GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_group_resources(group_identifier, body=body, request_options=request_options)
        )

    def list_grouping_attribute_definitions(
        self,
        *,
        next_token: str | None = None,
        aws_account_id: str | None = None,
        include_linked_accounts: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroupingAttributeDefinitionsOutput:
        """Returns the current grouping configuration for this account, including all custom grouping attribute
        definitions that have been configured. These definitions determine how services are logically grouped based on
        telemetry attributes, Amazon Web Services tags, or predefined mappings.

        Args:
            next_token: Include this value, if it was returned by the previous operation, to get the next set of
                grouping attribute definitions.
            aws_account_id: The Amazon Web Services account ID to retrieve grouping attribute definitions for. Use this
                when accessing grouping configurations from a different account in cross-account monitoring scenarios.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                grouping attributes from source accounts in the returned data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsAccessDeniedException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_grouping_attribute_definitions(
                next_token=next_token,
                aws_account_id=aws_account_id,
                include_linked_accounts=include_linked_accounts,
                request_options=request_options,
            ),
        )

    def list_groups2(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroupsResponse:
        """Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from
        all Regions are returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_groups2(body=body, request_options=request_options))

    def list_health_events(
        self,
        monitor_name: str,
        *,
        start_time: str | None = None,
        end_time: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        event_status: str | None = None,
        linked_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListHealthEventsOutput:
        """Lists all health events for a monitor in Amazon CloudWatch Internet Monitor. Returns information for health
        events including the event start and end times, and the status. Health events that have start times during the
        time frame that is requested are not included in the list of health events.

        Args:
            monitor_name: The name of the monitor.
            start_time: The time when a health event started.
            end_time: The time when a health event ended. If the health event is still ongoing, then the end time is not
                set.
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of health event objects that you want to return with this call.
            event_status: The status of a health event.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_health_events(
                monitor_name,
                start_time=start_time,
                end_time=end_time,
                next_token=next_token,
                max_results=max_results,
                event_status=event_status,
                linked_account_id=linked_account_id,
                request_options=request_options,
            ),
        )

    def list_instrumentation_configurations(
        self,
        *,
        body: ListInstrumentationConfigurationsRequest | ListInstrumentationConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InstrumentationConfigurationsPage:
        """Returns all active instrumentation configurations for a service and environment. SDKs use this operation to
        sync configurations and apply client-side filters locally. Include the previous SyncedAt value to perform
        incremental syncs. When no changes are detected, the response sets Changed to false and omits configuration
        details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_instrumentation_configurations(body=body, request_options=request_options)
        )

    def list_internet_events(
        self,
        *,
        next_token: str | None = None,
        internet_event_max_results: int | None = None,
        start_time: str | None = None,
        end_time: str | None = None,
        event_status: str | None = None,
        event_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInternetEventsOutput:
        """Lists internet events that cause performance or availability issues for client locations. Amazon CloudWatch
        Internet Monitor displays information about recent global health events, called internet events, on a global
        outages map that is available to all Amazon Web Services customers. You can constrain the list of internet
        events returned by providing a start time and end time to define a total time frame for events you want to list.
        Both start time and end time specify the time when an event started. End time is optional. If you don't include
        it, the default end time is the current time. You can also limit the events returned to a specific status
        (ACTIVE or RESOLVED) or type (PERFORMANCE or AVAILABILITY).

        Args:
            next_token: The token for the next set of results. You receive this token from a previous call.
            internet_event_max_results: The number of query results that you want to return with this call.
            start_time: The start time of the time window that you want to get a list of internet events for.
            end_time: The end time of the time window that you want to get a list of internet events for.
            event_status: The status of an internet event.
            event_type: The type of network impairment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_internet_events(
                next_token=next_token,
                internet_event_max_results=internet_event_max_results,
                start_time=start_time,
                end_time=end_time,
                event_status=event_status,
                event_type=event_type,
                request_options=request_options,
            ),
        )

    def list_links(
        self,
        *,
        body: ListLinksRequest | ListLinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLinksOutput:
        """Use this operation in a source account to return a list of links to monitoring account sinks that this source
        account has. To find a list of links for one monitoring account sink, use ListAttachedLinks from within the
        monitoring account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException ResourceNotFoundException ``error`` is
                ``OamInvalidParameterException | OamResourceNotFoundException | OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.list_links(body=body, request_options=request_options))

    def list_log_pattern_sets(
        self, x_amz_target: XAmzTargetListLogPatternSetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the log pattern sets in the specific application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_log_pattern_sets(x_amz_target, request_options=request_options))

    def list_service_dependencies(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceDependenciesRequest | ServiceDependenciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListServiceDependenciesOutput:
        """Returns a list of service dependencies of the service that you specify. A dependency is an infrastructure
        component that an operation of this service connects with. Dependencies can include Amazon Web Services
        services, Amazon Web Services resources, and third-party services.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested end time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                dependencies.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_service_dependencies(
                start_time,
                end_time,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def list_service_dependents(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceDependentsRequest | ServiceDependentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListServiceDependentsOutput:
        """Returns the list of dependents that invoked the specified service during the provided time range. Dependents
        include other services, CloudWatch Synthetics canaries, and clients that are instrumented with CloudWatch RUM
        app monitors.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                dependents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_service_dependents(
                start_time,
                end_time,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def list_service_level_objective_exclusion_windows(
        self,
        id_: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListServiceLevelObjectiveExclusionWindowsOutput:
        """Retrieves all exclusion windows configured for a specific SLO.

        Args:
            id_: The ID of the SLO to list exclusion windows for.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_service_level_objective_exclusion_windows(
                id_, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_service_level_objectives(
        self,
        *,
        operation_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        slo_owner_aws_account_id: str | None = None,
        body: SlosRequest | SlosRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListServiceLevelObjectivesOutput:
        """Returns a list of SLOs created in this account.

        Args:
            operation_name: The name of the operation that this SLO is associated with.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                SLO from source accounts in the returned data. When you are monitoring an account, you can use Amazon
                Web Services account ID in KeyAttribute filter for service source account and SloOwnerawsaccountID for
                SLO source account with IncludeLinkedAccounts to filter the returned data to only a single source
                account.
            slo_owner_aws_account_id: SLO's Amazon Web Services account ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_service_level_objectives(
                operation_name=operation_name,
                max_results=max_results,
                next_token=next_token,
                include_linked_accounts=include_linked_accounts,
                slo_owner_aws_account_id=slo_owner_aws_account_id,
                body=body,
                request_options=request_options,
            ),
        )

    def list_service_operations(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceOperationsRequest | ServiceOperationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListServiceOperationsOutput:
        """Returns a list of the operations of this service that have been discovered by Application Signals. Only the
        operations that were invoked during the specified time range are returned.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested end time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                operations.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_service_operations(
                start_time,
                end_time,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def list_service_states(
        self,
        *,
        body: ServiceStatesRequest | ServiceStatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListServiceStatesOutput:
        """Returns information about the last deployment and other change states of services. This API provides
        visibility into recent changes that may have affected service performance, helping with troubleshooting and
        change correlation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.list_service_states(body=body, request_options=request_options))

    def list_services(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        aws_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListServicesOutput:
        """Returns a list of services that have been discovered by Application Signals. A service represents a minimum
        logical and transactional unit that completes a business function. Services are discovered through Application
        Signals instrumentation.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of
                services.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                services from source accounts in the returned data.
            aws_account_id: Amazon Web Services Account ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_services(
                start_time,
                end_time,
                max_results=max_results,
                next_token=next_token,
                include_linked_accounts=include_linked_accounts,
                aws_account_id=aws_account_id,
                request_options=request_options,
            ),
        )

    def list_sinks(
        self,
        *,
        body: ListSinksRequest | ListSinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSinksOutput:
        """Use this operation in a monitoring account to return the list of sinks created in that account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException ResourceNotFoundException ``error`` is
                ``OamInvalidParameterException | OamResourceNotFoundException | OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.list_sinks(body=body, request_options=request_options))

    def list_tags_log_group(
        self, x_amz_target: XAmzTargetListTagsLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The ListTagsLogGroup operation is on the path to deprecation. We recommend that you use ListTagsForResource
        instead. Lists the tags for the specified log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_log_group(x_amz_target, request_options=request_options))

    def put_bearer_token_authentication(
        self,
        x_amz_target: XAmzTargetPutBearerTokenAuthenticationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables or disables bearer token authentication for the specified log group. When enabled on a log group,
        bearer token authentication is enabled on operations until it is explicitly disabled. For information about the
        parameters that are common to all actions, see Common Parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                OperationAbortedException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.put_bearer_token_authentication(x_amz_target, request_options=request_options)
        )

    def put_destination_policy(
        self, x_amz_target: XAmzTargetPutDestinationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an access policy associated with an existing destination. An access policy is an IAM
        policy document that is used to authorize claims to register a subscription filter against a given destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_destination_policy(x_amz_target, request_options=request_options))

    def put_grouping_configuration(
        self,
        *,
        body: GroupingConfigurationRequest | GroupingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutGroupingConfigurationOutput:
        """Creates or updates the grouping configuration for this account. This operation allows you to define custom
        grouping attributes that determine how services are logically grouped based on telemetry attributes, Amazon Web
        Services tags, or predefined mappings. These grouping attributes can then be used to organize and filter
        services in the Application Signals console and APIs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsAccessDeniedException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.put_grouping_configuration(body=body, request_options=request_options))

    def put_log_events(
        self, x_amz_target: XAmzTargetPutLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Uploads a batch of log events to the specified log stream. The sequence token is now ignored in PutLogEvents
        actions. PutLogEvents actions are always accepted and never return InvalidSequenceTokenException or
        DataAlreadyAcceptedException even if the sequence token is not valid. You can use parallel PutLogEvents actions
        on the same log stream. The batch of events must satisfy the following constraints: The maximum batch size is
        1,048,576 bytes. This size is calculated as the sum of all event messages in UTF-8, plus 26 bytes for each log
        event. Events more than 2 hours in the future are rejected while processing remaining valid events. Events older
        than 14 days or preceding the log group's retention period are rejected while processing remaining valid events.
        The log events in the batch must be in chronological order by their timestamp. The timestamp is the time that
        the event occurred, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. (In Amazon Web
        Services Tools for PowerShell and the Amazon Web Services SDK for .NET, the timestamp is specified in .NET
        format: yyyy-mm-ddThh:mm:ss. For example, 2017-09-15T13:45:30.) A batch of log events in a single request mu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataAlreadyAcceptedException; InvalidParameterException; InvalidSequenceTokenException;
                ResourceNotFoundException; UnrecognizedClientException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_log_events(x_amz_target, request_options=request_options))

    def put_log_group_deletion_protection(
        self,
        x_amz_target: XAmzTargetPutLogGroupDeletionProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables or disables deletion protection for the specified log group. When enabled on a log group, deletion
        protection blocks all deletion operations until it is explicitly disabled. For information about the parameters
        that are common to all actions, see Common Parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                OperationAbortedException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.put_log_group_deletion_protection(x_amz_target, request_options=request_options)
        )

    def put_retention_policy(
        self, x_amz_target: XAmzTargetPutRetentionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sets the retention of the specified log group. With a retention policy, you can configure the number of days
        for which to retain log events in the specified log group. Account-level retention policies created with
        PutAccountPolicy override the retention that you set with PutRetentionPolicy. If an account-level retention
        policy applies to the log group, this operation succeeds and CloudWatch Logs saves the retention period that you
        specify, but the retention period from the account-level policy continues to determine when log events in the
        log group expire. DescribeLogGroups returns the retention period from the policy in retentionInDays and the name
        of the policy in retentionPolicyName. The retention period that you set with this operation takes effect if the
        account-level policy no longer applies to the log group. CloudWatch Logs doesn't immediately delete log events
        when they reach their retention setting. It typically takes up to 72 hours after that before log events are
        deleted, but in rare situations might take longer. To illustrate, imagine that you change a log group to have a
        longer retention setting when it contains log events that are past the expiration date, but haven't

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_retention_policy(x_amz_target, request_options=request_options))

    def put_rum_events2(
        self,
        id_: str,
        *,
        body: AppmonitorsRequest | AppmonitorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code
        snippet that RUM generates for you to add to your application includes PutRumEvents operations to send this data
        to RUM. Each PutRumEvents operation can send a batch of events from one user session.

        Args:
            id_: The ID of the app monitor that is sending this data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException |
                RumResourceNotFoundException | ThrottlingException | RumInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.put_rum_events2(id_, body=body, request_options=request_options))

    def put_sink_policy(
        self,
        *,
        body: PutSinkPolicyRequest | PutSinkPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutSinkPolicyOutput:
        """Creates or updates the resource policy that grants permissions to source accounts to link to the monitoring
        account sink. When you create a sink policy, you can grant permissions to all accounts in an organization or to
        individual accounts. You can also use a sink policy to limit the types of data that is shared. The six types of
        services with their respective resource types that you can allow or deny are: Metrics - Specify with
        AWS::CloudWatch::Metric Log groups - Specify with AWS::Logs::LogGroup Traces - Specify with AWS::XRay::Trace
        Application Insights - Applications - Specify with AWS::ApplicationInsights::Application Internet Monitor -
        Specify with AWS::InternetMonitor::Monitor Application Signals - Specify with AWS::ApplicationSignals::Service
        and AWS::ApplicationSignals::ServiceLevelObjective See the examples in this section to see how to specify
        permitted source accounts and data types.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.put_sink_policy(body=body, request_options=request_options))

    def put_storage_tier_policy(
        self, x_amz_target: XAmzTargetPutStorageTierPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sets the storage tier policy for the account. When you set the storage tier to INTELLIGENT_TIERING, the
        service automatically moves log data to the most cost-effective storage tier based on access frequency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_storage_tier_policy(x_amz_target, request_options=request_options))

    def report_instrumentation_configuration_status(
        self,
        *,
        body: (
            ReportInstrumentationConfigurationStatusRequest | ReportInstrumentationConfigurationStatusRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReportInstrumentationConfigurationStatusResponse:
        """Reports the status of one or more instrumentation configurations from SDK instances. Use this to record when
        configurations become ready, hit errors, become active, or are disabled by limits. Report READY, ERROR, and
        DISABLED when the status changes. Report ACTIVE periodically (for example, every minute) while instrumentation
        is running.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.report_instrumentation_configuration_status(
                body=body, request_options=request_options
            ),
        )

    def start_canary(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Use this operation to run a canary that has already been created. The frequency of the canary runs is
        determined by the value of the canary's Schedule. To see a canary's schedule, use GetCanary.

        Args:
            name: The name of the canary that you want to run. To find canary names, use DescribeCanaries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_canary(name, request_options=request_options))

    def start_canary_dry_run(
        self,
        name: str,
        *,
        body: CanaryDryRunStartRequest | CanaryDryRunStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartCanaryDryRunResponse:
        """Use this operation to start a dry run for a canary that has already been created

        Args:
            name: The name of the canary that you want to dry run. To find canary names, use DescribeCanaries.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``SyntheticsValidationException | SyntheticsAccessDeniedException |
                SyntheticsResourceNotFoundException | ConflictException | SyntheticsInternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.start_canary_dry_run(name, body=body, request_options=request_options))

    def start_discovery(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Enables this Amazon Web Services account to be able to use CloudWatch Application Signals by creating the
        AWSServiceRoleForCloudWatchApplicationSignals service-linked role. This service- linked role has the following
        permissions: xray:GetServiceGraph logs:StartQuery logs:GetQueryResults cloudwatch:GetMetricData
        cloudwatch:ListMetrics tag:GetResources autoscaling:DescribeAutoScalingGroups A service-linked CloudTrail event
        channel is created to process CloudTrail events and return change event information. This includes last
        deployment time, userName, eventName, and other event metadata. After completing this step, you still need to
        instrument your Java and Python applications to send data to Application Signals. For more information, see
        Enabling Application Signals.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsAccessDeniedException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.start_discovery(request_options=request_options))

    def start_live_tail(
        self, x_amz_target: XAmzTargetStartLiveTailOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts a Live Tail streaming session for one or more log groups. A Live Tail session returns a stream of log
        events that have been recently ingested in the log groups. For more information, see Use Live Tail to view logs
        in near real time. The response to this operation is a response stream, over which the server sends live log
        events and the client receives them. The following objects are sent over the stream: A single
        LiveTailSessionStart object is sent at the start of the session. Every second, a LiveTailSessionUpdate object is
        sent. Each of these objects contains an array of the actual log events. If no new log events were ingested in
        the past second, the LiveTailSessionUpdate object will contain an empty array. The array of log events contained
        in a LiveTailSessionUpdate can include as many as 500 log events. If the number of log events matching the
        request exceeds 500 per second, the log events are sampled down to 500 log events to be included in each
        LiveTailSessionUpdate object. If your client consumes the log events slower than the server produces them,
        CloudWatch Logs buffers up to 10 LiveTailSessionUpdate events or 5000 log events, after which it starts dropping
        the olde

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                LimitExceededException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_live_tail(x_amz_target, request_options=request_options))

    def start_query(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log
        groups or data sources and time range to query and the query string to use. You can query up to 10 data sources
        in a single query. For more information, see CloudWatch Logs Insights Query Syntax. After you run a query using
        StartQuery, the query results are stored by CloudWatch Logs. You can use GetQueryResults to retrieve the results
        of a query, using the queryId that StartQuery returns. Interactive queries started with StartQuery share
        concurrency limits with automated scheduled query executions. Both types of queries count toward the same
        regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent
        slots for interactive queries. To specify the log groups to query, a StartQuery operation must include one of
        the following: Either exactly one of the following parameters: logGroupName, logGroupNames, or
        logGroupIdentifiers Or the queryString must include a SOURCE command to select log groups for the query. The
        SOURCE command can select log groups based on log group name prefix, account ID, and log class, or select data
        sources us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; MalformedQueryException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_query(x_amz_target, request_options=request_options))

    def start_query_amazon_cloud_watch_operations_api(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartQueryOutput:
        """Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query
        interface. Specify a time period for the data that you want returned by using StartTime and EndTime. You filter
        the query results to return by providing parameters that you specify with FilterParameters. For more information
        about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query
        interface in the Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_query_amazon_cloud_watch_operations_api(
                monitor_name, body=body, request_options=request_options
            ),
        )

    def stop_canary(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Stops the canary to prevent all future runs. If the canary is currently running,the run that is in progress
        completes on its own, publishes metrics, and uploads artifacts, but it is not recorded in Synthetics as a
        completed run. You can use StartCanary to start it running again with the canary’s current schedule at any point
        in the future.

        Args:
            name: The name of the canary that you want to stop. To find the names of your canaries, use ListCanaries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.stop_canary(name, request_options=request_options))

    def stop_query(
        self, x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation
        returns an error indicating that the specified query is not running. This operation can be used to cancel both
        interactive queries and individual scheduled query executions. When used with scheduled queries, StopQuery
        cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.stop_query(x_amz_target, request_options=request_options))

    def stop_query_amazon_cloud_watch_operations_api(
        self, monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stop a query that is progress for a specific monitor.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to stop. A QueryId is an internally-generated identifier for a
                specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_query_amazon_cloud_watch_operations_api(
                monitor_name, query_id, request_options=request_options
            ),
        )

    def update_anomaly(
        self, x_amz_target: XAmzTargetUpdateAnomalyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Use this operation to suppress anomaly detection for a specified anomaly or pattern. If you suppress an
        anomaly, CloudWatch Logs won't report new occurrences of that anomaly and won't update that anomaly with new
        data. If you suppress a pattern, CloudWatch Logs won't report any anomalies related to that pattern. You must
        specify either anomalyId or patternId, but you can't specify both parameters in the same operation. If you have
        previously used this operation to suppress detection of a pattern or anomaly, you can use it again to cause
        CloudWatch Logs to end the suppression. To do this, use this operation and specify the anomaly or pattern to
        stop suppressing, and omit the suppressionType and suppressionPeriod parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_anomaly(x_amz_target, request_options=request_options))

    def update_component_configuration(
        self,
        x_amz_target: XAmzTargetUpdateComponentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the monitoring configurations for the component. The configuration input parameter is an escaped JSON
        of the configuration and should match the schema of what is returned by
        DescribeComponentConfigurationRecommendation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_component_configuration(x_amz_target, request_options=request_options)
        )

    def update_delivery_configuration(
        self,
        x_amz_target: XAmzTargetUpdateDeliveryConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Use this operation to update the configuration of a delivery to change either the S3 path pattern or the
        format of the delivered logs. You can't use this operation to change the source or destination of the delivery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConflictException; ResourceNotFoundException; ThrottlingException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_delivery_configuration(x_amz_target, request_options=request_options)
        )

    def update_link(
        self,
        *,
        body: UpdateLinkRequest | UpdateLinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateLinkOutput:
        """Use this operation to change what types of data are shared from a source account to its linked monitoring
        account sink. You can't change the sink or change the monitoring account with this operation. When you update a
        link, you can optionally specify filters that specify which metric namespaces and which log groups are shared
        from the source account to the monitoring account. To update the list of tags associated with the sink, use
        TagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(self._with_raw_response.update_link(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def associate_kms_key(
        self, x_amz_target: XAmzTargetAssociateKmsKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates the specified KMS key with either one log group in the account, or with all stored CloudWatch Logs
        query insights results in the account. When you use AssociateKmsKey, you specify either the logGroupName
        parameter or the resourceIdentifier parameter. You can't specify both of those parameters in the same operation.
        Specify the logGroupName parameter to cause log events ingested into that log group to be encrypted with that
        key. Only the log events ingested after the key is associated are encrypted with that key. Associating a KMS key
        with a log group overrides any existing associations between the log group and a KMS key. After a KMS key is
        associated with a log group, all newly ingested data for the log group is encrypted using the KMS key. This
        association is stored as long as the data encrypted with the KMS key is still within CloudWatch Logs. This
        enables CloudWatch Logs to decrypt this data whenever it is requested. Associating a key with a log group does
        not cause the results of queries of that log group to be encrypted with that key. To have query results
        encrypted with a KMS key, you must use an AssociateKmsKey operation with the resourceIdentifier parameter that

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.associate_kms_key(x_amz_target, request_options=request_options))

    async def associate_resource(
        self,
        group_identifier: str,
        *,
        body: GroupAssociateRequest | GroupAssociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a canary with a group. Using groups can help you with managing and automating your canaries, and
        you can also view aggregated run results and statistics for all canaries in a group. You must run this operation
        in the Region where the canary exists.

        Args:
            group_identifier: Specifies the group. You can specify the group name, the ARN, or the group ID as the
                GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsServiceQuotaExceededException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_resource(
                group_identifier, body=body, request_options=request_options
            ),
        )

    async def batch_delete_instrumentation_configurations(
        self,
        *,
        body: (
            BatchDeleteInstrumentationConfigurationsRequest | BatchDeleteInstrumentationConfigurationsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteInstrumentationConfigurationsResponse:
        """Deletes multiple instrumentation configurations in a single request. Supports two mutually exclusive
        selection methods: - By scope: Delete all configurations matching a Service + Environment + InstrumentationType
        - By ARN list: Delete specific configurations by providing a list of resource ARNs

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_instrumentation_configurations(
                body=body, request_options=request_options
            ),
        )

    async def batch_get_service_level_objective_budget_report(
        self,
        *,
        body: BudgetReportRequest | BudgetReportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetServiceLevelObjectiveBudgetReportOutput:
        """Use this operation to retrieve one or more service level objective (SLO) budget reports. An error budget is
        the amount of time or requests in an unhealthy state that your service can accumulate during an interval before
        your overall SLO budget health is breached and the SLO is considered to be unmet. For example, an SLO with a
        threshold of 99.95% and a monthly interval translates to an error budget of 21.9 minutes of downtime in a 30-day
        month. Budget reports include a health indicator, the attainment value, and remaining budget. For more
        information about SLO error budgets, see SLO concepts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_service_level_objective_budget_report(
                body=body, request_options=request_options
            ),
        )

    async def batch_update_exclusion_windows(
        self,
        *,
        body: ExclusionWindowsRequest | ExclusionWindowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchUpdateExclusionWindowsOutput:
        """Add or remove time window exclusions for one or more Service Level Objectives (SLOs).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_update_exclusion_windows(body=body, request_options=request_options)
        )

    async def create_instrumentation_configuration(
        self,
        *,
        body: CreateInstrumentationConfigurationRequest | CreateInstrumentationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateInstrumentationConfigurationResponse:
        """Creates a dynamic instrumentation configuration for a specific code or endpoint location within a service and
        environment. Configurations are immutable after creation. For BREAKPOINT type configurations, they expire after
        24 hours unless a shorter expiration is provided. For PROBE type configurations, they persist until explicitly
        deleted; an expiration cannot be set for PROBE configurations. If a configuration already exists for the same
        service, environment, signal type, and location, this operation returns a conflict instead of overwriting it.
        Use attribute filters and capture settings to control where the instrumentation runs and which data is
        collected.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException ThrottlingException ValidationException ``error``
                is ``ValidationException | ApplicationSignalsServiceQuotaExceededException |
                ApplicationSignalsConflictException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_instrumentation_configuration(
                body=body, request_options=request_options
            ),
        )

    async def create_link(
        self,
        *,
        body: CreateLinkRequest | CreateLinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLinkOutput:
        """Creates a link between a source account and a sink that you have created in a monitoring account. After the
        link is created, data is sent from the source account to the monitoring account. When you create a link, you can
        optionally specify filters that specify which metric namespaces and which log groups are shared from the source
        account to the monitoring account. Before you create a link, you must create a sink in the monitoring account
        and create a sink policy in that account. The sink policy must permit the source account to link to it. You can
        grant permission to source accounts by granting permission to an entire organization or to individual accounts.
        For more information, see CreateSink and PutSinkPolicy. Each monitoring account can be linked to as many as
        100,000 source accounts. Each source account can be linked to as many as five monitoring accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServiceFault InvalidParameterException;
                MissingRequiredParameterException ServiceQuotaExceededException ``error`` is
                ``OamInvalidParameterException | OamConflictException | OamServiceQuotaExceededException |
                OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.create_link(body=body, request_options=request_options))

    async def create_sink(
        self,
        *,
        body: CreateSinkRequest | CreateSinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSinkOutput:
        """Use this to create a sink in the current account, so that it can be used as a monitoring account in
        CloudWatch cross-account observability. A sink is a resource that represents an attachment point in a monitoring
        account. Source accounts can link to the sink to send observability data. After you create a sink, you must
        create a sink policy that allows source accounts to attach to it. For more information, see PutSinkPolicy. Each
        account can contain one sink per Region. If you delete a sink, you can then create a new one in that Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServiceFault InvalidParameterException;
                MissingRequiredParameterException ServiceQuotaExceededException ``error`` is
                ``OamInvalidParameterException | OamConflictException | OamServiceQuotaExceededException |
                OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.create_sink(body=body, request_options=request_options))

    async def delete_grouping_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the grouping configuration for this account. This removes all custom grouping attribute definitions
        that were previously configured.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsAccessDeniedException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.delete_grouping_configuration(request_options=request_options))

    async def delete_instrumentation_configuration(
        self,
        *,
        body: DeleteInstrumentationConfigurationRequest | DeleteInstrumentationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteInstrumentationConfigurationResponse:
        """Deletes the specified instrumentation configuration. SDKs remove the instrumentation during their next sync
        after the configuration is deleted or expires.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_instrumentation_configuration(
                body=body, request_options=request_options
            ),
        )

    async def delete_link(
        self,
        *,
        body: DeleteLinkRequest | DeleteLinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a link between a monitoring account sink and a source account. You must run this operation in the
        source account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.delete_link(body=body, request_options=request_options))

    async def delete_retention_policy(
        self,
        x_amz_target: XAmzTargetDeleteRetentionPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified retention policy. Log events do not expire if they belong to log groups without a
        retention policy. If an account-level retention policy applies to this log group, the log group uses the
        retention period from that policy. For more information about account-level retention policies, see
        PutAccountPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_retention_policy(x_amz_target, request_options=request_options)
        )

    async def delete_sink(
        self,
        *,
        body: DeleteSinkRequest | DeleteSinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a sink. You must delete all links to a sink before you can delete that sink.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServiceFault InvalidParameterException;
                MissingRequiredParameterException ResourceNotFoundException ``error`` is ``OamInvalidParameterException
                | OamResourceNotFoundException | OamConflictException | OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.delete_sink(body=body, request_options=request_options))

    async def describe_canaries2(
        self,
        *,
        body: CanariesRequest | CanariesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeCanariesResponse:
        """This operation returns a list of the canaries in your account, along with full details about each canary.
        This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify
        the Names parameter, the operation is successful only if you have authorization to view all the canaries that
        you specify in your request. If you do not have permission to view any of the canaries, the request fails with a
        403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_canaries2(body=body, request_options=request_options))

    async def describe_canaries_last_run2(
        self,
        *,
        body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeCanariesLastRunResponse:
        """Use this operation to see information from the most recent run of each canary that you have created. This
        operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the
        Names parameter, the operation is successful only if you have authorization to view all the canaries that you
        specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403
        response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_canaries_last_run2(body=body, request_options=request_options)
        )

    async def describe_component_configuration(
        self,
        x_amz_target: XAmzTargetDescribeComponentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the monitoring configuration of the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_component_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_component_configuration_recommendation(
        self,
        x_amz_target: XAmzTargetDescribeComponentConfigurationRecommendationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the recommended monitoring configuration of the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_component_configuration_recommendation(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_configuration_templates(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Use this operation to return the valid and default values that are used when creating delivery sources,
        delivery destinations, and deliveries. For more information about deliveries, see CreateDelivery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ThrottlingException; ValidationException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_configuration_templates(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_field_indexes(
        self,
        x_amz_target: XAmzTargetDescribeFieldIndexesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of field indexes discovered in log data. By default, the response includes the DEFAULT,
        CUSTOM, and INACTIVE index categories. To return indexes from other categories, use the indexCategories
        parameter. For more information about field index policies, see PutIndexPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_field_indexes(x_amz_target, request_options=request_options)
        )

    async def describe_import_task_batches(
        self,
        x_amz_target: XAmzTargetDescribeImportTaskBatchesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets detailed information about the individual batches within an import task, including their status and any
        error messages. For CloudTrail Event Data Store sources, a batch refers to a subset of stored events grouped by
        their eventTime.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_import_task_batches(x_amz_target, request_options=request_options)
        )

    async def describe_observation(
        self,
        x_amz_target: XAmzTargetDescribeObservationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes an anomaly or error with the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_observation(x_amz_target, request_options=request_options))

    async def describe_problem_observations(
        self,
        x_amz_target: XAmzTargetDescribeProblemObservationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the anomalies or errors associated with the problem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_problem_observations(x_amz_target, request_options=request_options)
        )

    async def describe_runtime_versions(
        self,
        *,
        body: RuntimeVersionsRequest | RuntimeVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeRuntimeVersionsResponse:
        """Returns a list of Synthetics canary runtime versions. For more information, see Canary Runtime Versions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_runtime_versions(body=body, request_options=request_options)
        )

    async def disassociate_kms_key(
        self,
        x_amz_target: XAmzTargetDisassociateKmsKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates the specified KMS key from the specified log group or from all CloudWatch Logs Insights query
        results in the account. When you use DisassociateKmsKey, you specify either the logGroupName parameter or the
        resourceIdentifier parameter. You can't specify both of those parameters in the same operation. Specify the
        logGroupName parameter to stop using the KMS key to encrypt future log events ingested and stored in the log
        group. Instead, they will be encrypted with the default CloudWatch Logs method. The log events that were
        ingested while the key was associated with the log group are still encrypted with that key. Therefore,
        CloudWatch Logs will need permissions for the key whenever that data is accessed. Specify the resourceIdentifier
        parameter with the query-result resource to stop using the KMS key to encrypt the results of all future
        StartQuery operations in the account. They will instead be encrypted with the default CloudWatch Logs method.
        The results from queries that ran while the key was associated with the account are still encrypted with that
        key. Therefore, CloudWatch Logs will need permissions for the key whenever that data is accessed. It can take up
        to 5 mi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disassociate_kms_key(x_amz_target, request_options=request_options))

    async def disassociate_resource(
        self,
        group_identifier: str,
        *,
        body: GroupDisassociateRequest | GroupDisassociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes a canary from a group. You must run this operation in the Region where the canary exists.

        Args:
            group_identifier: Specifies the group. You can specify the group name, the ARN, or the group ID as the
                GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_resource(
                group_identifier, body=body, request_options=request_options
            ),
        )

    async def filter_log_events(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists log events from the specified log group. You can list all the log events or filter the results using
        one or more of the following: A filter pattern A time range The log stream name, or a log stream name prefix
        that matches multiple log streams You must have the logs:FilterLogEvents permission to perform this operation.
        You can specify the log group to search by using either logGroupIdentifier or logGroupName. You must include one
        of these two parameters, but you can't include both. FilterLogEvents is a paginated operation. Each page
        returned can contain up to 1 MB of log events or up to 10,000 log events. A returned page might only be
        partially full, or even empty. For example, if the result of a query would return 15,000 log events, the first
        page isn't guaranteed to have 10,000 log events even if they all fit into 1 MB. Partially full or empty pages
        don't necessarily mean that pagination is finished. If the results include a nextToken, there might be more log
        events available. You can return these additional log events by providing the nextToken in a subsequent
        FilterLogEvents operation. If the results don't include a nextToken, then pagination is finished. Specifying the
        l

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.filter_log_events(x_amz_target, request_options=request_options))

    async def get_app_monitor_data(
        self,
        name: str,
        *,
        body: AppmonitorDataRequest | AppmonitorDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAppMonitorDataResponse:
        """Retrieves the raw performance events that RUM has collected from your web application, so that you can do
        your own processing or analysis of this data.

        Args:
            name: The name of the app monitor that collected the data that you want to retrieve.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException |
                RumResourceNotFoundException | ThrottlingException | RumInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_app_monitor_data(name, body=body, request_options=request_options)
        )

    async def get_canary_runs(
        self,
        name: str,
        *,
        body: CanaryRunsRequest | CanaryRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCanaryRunsResponse:
        """Retrieves a list of runs for a specified canary.

        Args:
            name: The name of the canary that you want to see runs for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``SyntheticsValidationException | SyntheticsResourceNotFoundException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_canary_runs(name, body=body, request_options=request_options))

    async def get_health_event(
        self,
        monitor_name: str,
        event_id: str,
        *,
        linked_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetHealthEventOutput:
        """Gets information that Amazon CloudWatch Internet Monitor has created and stored about a health event for a
        specified monitor. This information includes the impacted locations, and all the information related to the
        event, by location. The information returned includes the impact on performance, availability, and round-trip
        time, information about the network providers (ASNs), the event type, and so on. Information rolled up at the
        global traffic level is also returned, including the impact type and total traffic impact.

        Args:
            monitor_name: The name of the monitor.
            event_id: The internally-generated identifier of a health event. Because EventID contains the forward slash
                (“/”) character, you must URL-encode the EventID field in the request URL.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_health_event(
                monitor_name, event_id, linked_account_id=linked_account_id, request_options=request_options
            ),
        )

    async def get_instrumentation_configuration(
        self,
        *,
        body: GetInstrumentationConfigurationRequest | GetInstrumentationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetInstrumentationConfigurationResponse:
        """Returns the details of a single instrumentation configuration identified by service, environment, signal
        type, and location. Use this to audit or display configuration details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_instrumentation_configuration(body=body, request_options=request_options)
        )

    async def get_instrumentation_configuration_status(
        self,
        *,
        body: (
            GetInstrumentationConfigurationStatusRequest | GetInstrumentationConfigurationStatusRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetInstrumentationConfigurationStatusResponse:
        """Retrieves the status history for a single instrumentation configuration during a specified time range. The
        response lists when the configuration was ACTIVE, READY, ERROR, or DISABLED. If no status or time window is
        provided, the operation defaults to ACTIVE events from the last hour.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_instrumentation_configuration_status(
                body=body, request_options=request_options
            ),
        )

    async def get_internet_event(
        self, event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetInternetEventOutput:
        """Gets information that Amazon CloudWatch Internet Monitor has generated about an internet event. Internet
        Monitor displays information about recent global health events, called internet events, on a global outages map
        that is available to all Amazon Web Services customers. The information returned here includes the impacted
        location, when the event started and (if the event is over) ended, the type of event (PERFORMANCE or
        AVAILABILITY), and the status (ACTIVE or RESOLVED).

        Args:
            event_id: The EventId of the internet event to return information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_internet_event(event_id, request_options=request_options))

    async def get_link(
        self,
        *,
        body: GetLinkRequest | GetLinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetLinkOutput:
        """Returns complete information about one link. To use this operation, provide the link ARN. To retrieve a list
        of link ARNs, use ListLinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.get_link(body=body, request_options=request_options))

    async def get_log_events(
        self, x_amz_target: XAmzTargetGetLogEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists log events from the specified log stream. You can list all of the log events or filter using a time
        range. GetLogEvents is a paginated operation. Each page returned can contain up to 1 MB of log events or up to
        10,000 log events. A returned page might only be partially full, or even empty. For example, if the result of a
        query would return 15,000 log events, the first page isn't guaranteed to have 10,000 log events even if they all
        fit into 1 MB. Partially full or empty pages don't necessarily mean that pagination is finished. As long as the
        nextBackwardToken or nextForwardToken returned is NOT equal to the nextToken that you passed into the API call,
        there might be more log events available. The token that you use depends on the direction you want to move in
        along the log stream. The returned tokens are never null. If you set startFromHead to true and you don’t include
        endTime in your request, you can end up in a situation where the pagination doesn't terminate. This can happen
        when the new log events are being added to the target log streams faster than they are being read. This
        situation is a good use case for the CloudWatch Logs Live Tail feature. If you are using CloudWa

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_log_events(x_amz_target, request_options=request_options))

    async def get_log_fields(
        self, x_amz_target: XAmzTargetGetLogFieldsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Discovers available fields for a specific data source and type. The response includes any field modifications
        introduced through pipelines, such as new fields or changed field types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_log_fields(x_amz_target, request_options=request_options))

    async def get_log_group_fields(
        self,
        x_amz_target: XAmzTargetGetLogGroupFieldsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the fields that are included in log events in the specified log group. Includes the
        percentage of log events that contain each field. The search is limited to a time period that you specify. This
        operation is used for discovering fields within log group events. For discovering fields across data sources,
        use the GetLogFields operation. You can specify the log group to search by using either logGroupIdentifier or
        logGroupName. You must specify one of these parameters, but you can't specify both. In the results, fields that
        start with @ are fields generated by CloudWatch Logs. For example, @timestamp is the timestamp of each log
        event. For more information about the fields that are generated by CloudWatch logs, see Supported Logs and
        Discovered Fields. The response results are sorted by the frequency percentage, starting with the highest
        percentage. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring
        account and view data from the linked source accounts. For more information, see CloudWatch cross-account
        observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_log_group_fields(x_amz_target, request_options=request_options))

    async def get_log_object(
        self, x_amz_target: XAmzTargetGetLogObjectOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a large logging object (LLO) and streams it back. This API is used to fetch the content of large
        portions of log events that have been ingested through the PutOpenTelemetryLogs API. When log events contain
        fields that would cause the total event size to exceed 1MB, CloudWatch Logs automatically processes up to 10
        fields, starting with the largest fields. Each field is truncated as needed to keep the total event size as
        close to 1MB as possible. The excess portions are stored as Large Log Objects (LLOs) and these fields are
        processed separately and LLO reference system fields (in the format @ptr.$[path.to.field]) are added. The path
        in the reference field reflects the original JSON structure where the large field was located. For example, this
        could be @ptr.$['input']['message'], @ptr.$['AAA']['BBB']['CCC']['DDD'], @ptr.$['AAA'], or any other path
        matching your log structure. The GetLogObject API routes requests using SDK host prefix injection. SDK versions
        released before April 1, 2026 route to streaming-logs.Region.amazonaws.com, which does not support VPC
        endpoints. SDK versions released on or after April 1, 2026 route to stream-logs.Region.amazonaws.com, which
        supports

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                LimitExceededException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_log_object(x_amz_target, request_options=request_options))

    async def get_log_record(
        self, x_amz_target: XAmzTargetGetLogRecordOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves all of the fields and values of a single log event. All fields are retrieved, even if the original
        query that produced the logRecordPointer retrieved only a subset of fields. Fields are returned as field
        name/field value pairs. The full unparsed log event is returned within @message.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_log_record(x_amz_target, request_options=request_options))

    async def get_query_results(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the results from the specified query. Only the fields requested in the query are returned, along with
        a @ptr field, which is the identifier for the log record. You can use the value of @ptr in a GetLogRecord
        operation to get the full log record. GetQueryResults does not start running a query. To run a query, use
        StartQuery. For more information about how long results of previous queries are available, see CloudWatch Logs
        quotas. If the value of the Status field in the output is Running, this operation returns only partial results.
        If you see a value of Scheduled or Running for the status, you can retry the operation later to see the final
        results. This operation is used both for retrieving results from interactive queries and from automated
        scheduled query executions. Scheduled queries use GetQueryResults internally to retrieve query results for
        processing and delivery to configured destinations. You can retrieve up to 100,000 log event results from a
        query, if available, by using pagination. Use the nextToken returned in the response to request additional pages
        of results, with each page returning up to 10,000 log events. This is only supported for Logs Insights QL and is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_query_results(x_amz_target, request_options=request_options))

    async def get_query_results_amazon_cloud_watch_operations_api(
        self,
        monitor_name: str,
        query_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetQueryResultsOutput:
        """Return the data for a query with the Amazon CloudWatch Internet Monitor query interface. Specify the query
        that you want to return results for by providing a QueryId and a monitor name. For more information about using
        the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query interface in the
        Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to return data for.
            query_id: The ID of the query that you want to return data results for. A QueryId is an internally-generated
                identifier for a specific query.
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of query results that you want to return with this call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_query_results_amazon_cloud_watch_operations_api(
                monitor_name, query_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def get_query_status(
        self, monitor_name: str, query_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetQueryStatusOutput:
        """Returns the current status of a query for the Amazon CloudWatch Internet Monitor query interface, for a
        specified query ID and monitor. When you run a query, check the status to make sure that the query has SUCCEEDED
        before you review the results. QUEUED: The query is scheduled to run. RUNNING: The query is in progress but not
        complete. SUCCEEDED: The query completed sucessfully. FAILED: The query failed due to an error. CANCELED: The
        query was canceled.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to return the status for. A QueryId is an internally-generated
                dentifier for a specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_query_status(monitor_name, query_id, request_options=request_options)
        )

    async def get_scheduled_query_history(
        self,
        x_amz_target: XAmzTargetGetScheduledQueryHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the execution history of a scheduled query within a specified time range, including query results
        and destination processing status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_scheduled_query_history(x_amz_target, request_options=request_options)
        )

    async def get_service(
        self,
        start_time: str,
        end_time: str,
        *,
        body: ServiceRequest | ServiceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetServiceOutput:
        """Returns information about a service discovered by Application Signals.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_service(start_time, end_time, body=body, request_options=request_options)
        )

    async def get_sink(
        self,
        *,
        body: GetSinkRequest | GetSinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSinkOutput:
        """Returns complete information about one monitoring account sink. To use this operation, provide the sink ARN.
        To retrieve a list of sink ARNs, use ListSinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.get_sink(body=body, request_options=request_options))

    async def get_sink_policy(
        self,
        *,
        body: GetSinkPolicyRequest | GetSinkPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSinkPolicyOutput:
        """Returns the current sink policy attached to this sink. The sink policy specifies what accounts can attach to
        this sink as source accounts, and what types of data they can share.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.get_sink_policy(body=body, request_options=request_options))

    async def get_storage_tier_policy(
        self,
        x_amz_target: XAmzTargetGetStorageTierPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the storage tier policy for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_storage_tier_policy(x_amz_target, request_options=request_options)
        )

    async def list_aggregate_log_group_summaries(
        self,
        x_amz_target: XAmzTargetListAggregateLogGroupSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an aggregate summary of all log groups in the Region grouped by specified data source
        characteristics. Supports optional filtering by log group class, name patterns, and data sources. If you perform
        this action in a monitoring account, you can also return aggregated summaries of log groups from source accounts
        that are linked to the monitoring account. For more information about using cross-account observability to set
        up monitoring accounts and source accounts, see CloudWatch cross-account observability. The operation aggregates
        log groups by data source name and type and optionally format, providing counts of log groups that share these
        characteristics. The operation paginates results. By default, it returns up to 50 results and includes a token
        to retrieve more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_aggregate_log_group_summaries(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_anomalies(
        self, x_amz_target: XAmzTargetListAnomaliesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of anomalies that log anomaly detectors have found. For details about the structure format of
        each anomaly object that is returned, see the example in this section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_anomalies(x_amz_target, request_options=request_options))

    async def list_app_monitors2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAppMonitorsResponse:
        """Returns a list of the Amazon CloudWatch RUM app monitors in the account.

        Args:
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RumValidationException | RumAccessDeniedException | ThrottlingException | RumInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_app_monitors2(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_associated_groups2(
        self,
        resource_arn: str,
        *,
        body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssociatedGroupsResponse:
        """Returns a list of the groups that the specified canary is associated with. The canary that you specify must
        be in the current Region.

        Args:
            resource_arn: The ARN of the canary that you want to view groups for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``SyntheticsValidationException | SyntheticsResourceNotFoundException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_associated_groups2(
                resource_arn, body=body, request_options=request_options
            ),
        )

    async def list_attached_links(
        self,
        *,
        body: ListAttachedLinksRequest | ListAttachedLinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAttachedLinksOutput:
        """Returns a list of source account links that are linked to this monitoring account sink. To use this
        operation, provide the sink ARN. To retrieve a list of sink ARNs, use ListSinks. To find a list of links for one
        source account, use ListLinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.list_attached_links(body=body, request_options=request_options))

    async def list_audit_findings(
        self,
        start_time: str,
        end_time: str,
        *,
        body: AuditFindingsRequest | AuditFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAuditFindingsOutput:
        """Returns a list of audit findings that provide automated analysis of service behavior and root cause analysis.
        These findings help identify the most significant observations about your services, including performance
        issues, anomalies, and potential problems. The findings are generated using heuristic algorithms based on
        established troubleshooting patterns.

        Args:
            start_time: The start of the time period to retrieve audit findings for. When used in a raw HTTP Query API,
                it is formatted as epoch time in seconds. For example, 1698778057
            end_time: The end of the time period to retrieve audit findings for. When used in a raw HTTP Query API, it
                is formatted as epoch time in seconds. For example, 1698778057
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_audit_findings(
                start_time, end_time, body=body, request_options=request_options
            ),
        )

    async def list_configuration_history(
        self,
        x_amz_target: XAmzTargetListConfigurationHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the INFO, WARN, and ERROR events for periodic configuration updates performed by Application Insights.
        Examples of events represented are: INFO: creating a new alarm or updating an alarm threshold. WARN: alarm not
        created due to insufficient data points used to predict thresholds. ERROR: alarm not created due to permission
        errors or exceeding quotas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_configuration_history(x_amz_target, request_options=request_options)
        )

    async def list_entity_events(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: EventsRequest | EventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEntityEventsOutput:
        """Returns a list of change events for a specific entity, such as deployments, configuration changes, or other
        state-changing activities. This operation helps track the history of changes that may have affected service
        performance.

        Args:
            max_results: The maximum number of change events to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of change
                events.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_entity_events(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    async def list_group_resources(
        self,
        group_identifier: str,
        *,
        body: GroupResourcesRequest | GroupResourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroupResourcesResponse:
        """This operation returns a list of the ARNs of the canaries that are associated with the specified group.

        Args:
            group_identifier: Specifies the group to return information for. You can specify the group name, the ARN, or
                the group ID as the GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_group_resources(
                group_identifier, body=body, request_options=request_options
            ),
        )

    async def list_grouping_attribute_definitions(
        self,
        *,
        next_token: str | None = None,
        aws_account_id: str | None = None,
        include_linked_accounts: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroupingAttributeDefinitionsOutput:
        """Returns the current grouping configuration for this account, including all custom grouping attribute
        definitions that have been configured. These definitions determine how services are logically grouped based on
        telemetry attributes, Amazon Web Services tags, or predefined mappings.

        Args:
            next_token: Include this value, if it was returned by the previous operation, to get the next set of
                grouping attribute definitions.
            aws_account_id: The Amazon Web Services account ID to retrieve grouping attribute definitions for. Use this
                when accessing grouping configurations from a different account in cross-account monitoring scenarios.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                grouping attributes from source accounts in the returned data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsAccessDeniedException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_grouping_attribute_definitions(
                next_token=next_token,
                aws_account_id=aws_account_id,
                include_linked_accounts=include_linked_accounts,
                request_options=request_options,
            ),
        )

    async def list_groups2(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroupsResponse:
        """Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from
        all Regions are returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_groups2(body=body, request_options=request_options))

    async def list_health_events(
        self,
        monitor_name: str,
        *,
        start_time: str | None = None,
        end_time: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        event_status: str | None = None,
        linked_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListHealthEventsOutput:
        """Lists all health events for a monitor in Amazon CloudWatch Internet Monitor. Returns information for health
        events including the event start and end times, and the status. Health events that have start times during the
        time frame that is requested are not included in the list of health events.

        Args:
            monitor_name: The name of the monitor.
            start_time: The time when a health event started.
            end_time: The time when a health event ended. If the health event is still ongoing, then the end time is not
                set.
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of health event objects that you want to return with this call.
            event_status: The status of a health event.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_health_events(
                monitor_name,
                start_time=start_time,
                end_time=end_time,
                next_token=next_token,
                max_results=max_results,
                event_status=event_status,
                linked_account_id=linked_account_id,
                request_options=request_options,
            ),
        )

    async def list_instrumentation_configurations(
        self,
        *,
        body: ListInstrumentationConfigurationsRequest | ListInstrumentationConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InstrumentationConfigurationsPage:
        """Returns all active instrumentation configurations for a service and environment. SDKs use this operation to
        sync configurations and apply client-side filters locally. Include the previous SyncedAt value to perform
        incremental syncs. When no changes are detected, the response sets Changed to false and omits configuration
        details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_instrumentation_configurations(
                body=body, request_options=request_options
            ),
        )

    async def list_internet_events(
        self,
        *,
        next_token: str | None = None,
        internet_event_max_results: int | None = None,
        start_time: str | None = None,
        end_time: str | None = None,
        event_status: str | None = None,
        event_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInternetEventsOutput:
        """Lists internet events that cause performance or availability issues for client locations. Amazon CloudWatch
        Internet Monitor displays information about recent global health events, called internet events, on a global
        outages map that is available to all Amazon Web Services customers. You can constrain the list of internet
        events returned by providing a start time and end time to define a total time frame for events you want to list.
        Both start time and end time specify the time when an event started. End time is optional. If you don't include
        it, the default end time is the current time. You can also limit the events returned to a specific status
        (ACTIVE or RESOLVED) or type (PERFORMANCE or AVAILABILITY).

        Args:
            next_token: The token for the next set of results. You receive this token from a previous call.
            internet_event_max_results: The number of query results that you want to return with this call.
            start_time: The start time of the time window that you want to get a list of internet events for.
            end_time: The end time of the time window that you want to get a list of internet events for.
            event_status: The status of an internet event.
            event_type: The type of network impairment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_internet_events(
                next_token=next_token,
                internet_event_max_results=internet_event_max_results,
                start_time=start_time,
                end_time=end_time,
                event_status=event_status,
                event_type=event_type,
                request_options=request_options,
            ),
        )

    async def list_links(
        self,
        *,
        body: ListLinksRequest | ListLinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLinksOutput:
        """Use this operation in a source account to return a list of links to monitoring account sinks that this source
        account has. To find a list of links for one monitoring account sink, use ListAttachedLinks from within the
        monitoring account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException ResourceNotFoundException ``error`` is
                ``OamInvalidParameterException | OamResourceNotFoundException | OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.list_links(body=body, request_options=request_options))

    async def list_log_pattern_sets(
        self,
        x_amz_target: XAmzTargetListLogPatternSetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the log pattern sets in the specific application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_log_pattern_sets(x_amz_target, request_options=request_options)
        )

    async def list_service_dependencies(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceDependenciesRequest | ServiceDependenciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListServiceDependenciesOutput:
        """Returns a list of service dependencies of the service that you specify. A dependency is an infrastructure
        component that an operation of this service connects with. Dependencies can include Amazon Web Services
        services, Amazon Web Services resources, and third-party services.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested end time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                dependencies.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_service_dependencies(
                start_time,
                end_time,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_service_dependents(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceDependentsRequest | ServiceDependentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListServiceDependentsOutput:
        """Returns the list of dependents that invoked the specified service during the provided time range. Dependents
        include other services, CloudWatch Synthetics canaries, and clients that are instrumented with CloudWatch RUM
        app monitors.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                dependents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_service_dependents(
                start_time,
                end_time,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_service_level_objective_exclusion_windows(
        self,
        id_: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListServiceLevelObjectiveExclusionWindowsOutput:
        """Retrieves all exclusion windows configured for a specific SLO.

        Args:
            id_: The ID of the SLO to list exclusion windows for.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_service_level_objective_exclusion_windows(
                id_, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_service_level_objectives(
        self,
        *,
        operation_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        slo_owner_aws_account_id: str | None = None,
        body: SlosRequest | SlosRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListServiceLevelObjectivesOutput:
        """Returns a list of SLOs created in this account.

        Args:
            operation_name: The name of the operation that this SLO is associated with.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                SLO from source accounts in the returned data. When you are monitoring an account, you can use Amazon
                Web Services account ID in KeyAttribute filter for service source account and SloOwnerawsaccountID for
                SLO source account with IncludeLinkedAccounts to filter the returned data to only a single source
                account.
            slo_owner_aws_account_id: SLO's Amazon Web Services account ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_service_level_objectives(
                operation_name=operation_name,
                max_results=max_results,
                next_token=next_token,
                include_linked_accounts=include_linked_accounts,
                slo_owner_aws_account_id=slo_owner_aws_account_id,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_service_operations(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceOperationsRequest | ServiceOperationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListServiceOperationsOutput:
        """Returns a list of the operations of this service that have been discovered by Application Signals. Only the
        operations that were invoked during the specified time range are returned.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested end time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                operations.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_service_operations(
                start_time,
                end_time,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_service_states(
        self,
        *,
        body: ServiceStatesRequest | ServiceStatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListServiceStatesOutput:
        """Returns information about the last deployment and other change states of services. This API provides
        visibility into recent changes that may have affected service performance, helping with troubleshooting and
        change correlation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.list_service_states(body=body, request_options=request_options))

    async def list_services(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        aws_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListServicesOutput:
        """Returns a list of services that have been discovered by Application Signals. A service represents a minimum
        logical and transactional unit that completes a business function. Services are discovered through Application
        Signals instrumentation.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of
                services.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                services from source accounts in the returned data.
            aws_account_id: Amazon Web Services Account ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_services(
                start_time,
                end_time,
                max_results=max_results,
                next_token=next_token,
                include_linked_accounts=include_linked_accounts,
                aws_account_id=aws_account_id,
                request_options=request_options,
            ),
        )

    async def list_sinks(
        self,
        *,
        body: ListSinksRequest | ListSinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSinksOutput:
        """Use this operation in a monitoring account to return the list of sinks created in that account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException ResourceNotFoundException ``error`` is
                ``OamInvalidParameterException | OamResourceNotFoundException | OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.list_sinks(body=body, request_options=request_options))

    async def list_tags_log_group(
        self, x_amz_target: XAmzTargetListTagsLogGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The ListTagsLogGroup operation is on the path to deprecation. We recommend that you use ListTagsForResource
        instead. Lists the tags for the specified log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tags_log_group(x_amz_target, request_options=request_options))

    async def put_bearer_token_authentication(
        self,
        x_amz_target: XAmzTargetPutBearerTokenAuthenticationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables or disables bearer token authentication for the specified log group. When enabled on a log group,
        bearer token authentication is enabled on operations until it is explicitly disabled. For information about the
        parameters that are common to all actions, see Common Parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                OperationAbortedException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_bearer_token_authentication(x_amz_target, request_options=request_options)
        )

    async def put_destination_policy(
        self,
        x_amz_target: XAmzTargetPutDestinationPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates an access policy associated with an existing destination. An access policy is an IAM
        policy document that is used to authorize claims to register a subscription filter against a given destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_destination_policy(x_amz_target, request_options=request_options)
        )

    async def put_grouping_configuration(
        self,
        *,
        body: GroupingConfigurationRequest | GroupingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutGroupingConfigurationOutput:
        """Creates or updates the grouping configuration for this account. This operation allows you to define custom
        grouping attributes that determine how services are logically grouped based on telemetry attributes, Amazon Web
        Services tags, or predefined mappings. These grouping attributes can then be used to organize and filter
        services in the Application Signals console and APIs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsAccessDeniedException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_grouping_configuration(body=body, request_options=request_options)
        )

    async def put_log_events(
        self, x_amz_target: XAmzTargetPutLogEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Uploads a batch of log events to the specified log stream. The sequence token is now ignored in PutLogEvents
        actions. PutLogEvents actions are always accepted and never return InvalidSequenceTokenException or
        DataAlreadyAcceptedException even if the sequence token is not valid. You can use parallel PutLogEvents actions
        on the same log stream. The batch of events must satisfy the following constraints: The maximum batch size is
        1,048,576 bytes. This size is calculated as the sum of all event messages in UTF-8, plus 26 bytes for each log
        event. Events more than 2 hours in the future are rejected while processing remaining valid events. Events older
        than 14 days or preceding the log group's retention period are rejected while processing remaining valid events.
        The log events in the batch must be in chronological order by their timestamp. The timestamp is the time that
        the event occurred, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. (In Amazon Web
        Services Tools for PowerShell and the Amazon Web Services SDK for .NET, the timestamp is specified in .NET
        format: yyyy-mm-ddThh:mm:ss. For example, 2017-09-15T13:45:30.) A batch of log events in a single request mu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataAlreadyAcceptedException; InvalidParameterException; InvalidSequenceTokenException;
                ResourceNotFoundException; UnrecognizedClientException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.put_log_events(x_amz_target, request_options=request_options))

    async def put_log_group_deletion_protection(
        self,
        x_amz_target: XAmzTargetPutLogGroupDeletionProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables or disables deletion protection for the specified log group. When enabled on a log group, deletion
        protection blocks all deletion operations until it is explicitly disabled. For information about the parameters
        that are common to all actions, see Common Parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                OperationAbortedException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_log_group_deletion_protection(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_retention_policy(
        self,
        x_amz_target: XAmzTargetPutRetentionPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the retention of the specified log group. With a retention policy, you can configure the number of days
        for which to retain log events in the specified log group. Account-level retention policies created with
        PutAccountPolicy override the retention that you set with PutRetentionPolicy. If an account-level retention
        policy applies to the log group, this operation succeeds and CloudWatch Logs saves the retention period that you
        specify, but the retention period from the account-level policy continues to determine when log events in the
        log group expire. DescribeLogGroups returns the retention period from the policy in retentionInDays and the name
        of the policy in retentionPolicyName. The retention period that you set with this operation takes effect if the
        account-level policy no longer applies to the log group. CloudWatch Logs doesn't immediately delete log events
        when they reach their retention setting. It typically takes up to 72 hours after that before log events are
        deleted, but in rare situations might take longer. To illustrate, imagine that you change a log group to have a
        longer retention setting when it contains log events that are past the expiration date, but haven't

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_retention_policy(x_amz_target, request_options=request_options))

    async def put_rum_events2(
        self,
        id_: str,
        *,
        body: AppmonitorsRequest | AppmonitorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code
        snippet that RUM generates for you to add to your application includes PutRumEvents operations to send this data
        to RUM. Each PutRumEvents operation can send a batch of events from one user session.

        Args:
            id_: The ID of the app monitor that is sending this data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException |
                RumResourceNotFoundException | ThrottlingException | RumInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.put_rum_events2(id_, body=body, request_options=request_options))

    async def put_sink_policy(
        self,
        *,
        body: PutSinkPolicyRequest | PutSinkPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutSinkPolicyOutput:
        """Creates or updates the resource policy that grants permissions to source accounts to link to the monitoring
        account sink. When you create a sink policy, you can grant permissions to all accounts in an organization or to
        individual accounts. You can also use a sink policy to limit the types of data that is shared. The six types of
        services with their respective resource types that you can allow or deny are: Metrics - Specify with
        AWS::CloudWatch::Metric Log groups - Specify with AWS::Logs::LogGroup Traces - Specify with AWS::XRay::Trace
        Application Insights - Applications - Specify with AWS::ApplicationInsights::Application Internet Monitor -
        Specify with AWS::InternetMonitor::Monitor Application Signals - Specify with AWS::ApplicationSignals::Service
        and AWS::ApplicationSignals::ServiceLevelObjective See the examples in this section to see how to specify
        permitted source accounts and data types.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.put_sink_policy(body=body, request_options=request_options))

    async def put_storage_tier_policy(
        self,
        x_amz_target: XAmzTargetPutStorageTierPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the storage tier policy for the account. When you set the storage tier to INTELLIGENT_TIERING, the
        service automatically moves log data to the most cost-effective storage tier based on access frequency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_storage_tier_policy(x_amz_target, request_options=request_options)
        )

    async def report_instrumentation_configuration_status(
        self,
        *,
        body: (
            ReportInstrumentationConfigurationStatusRequest | ReportInstrumentationConfigurationStatusRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReportInstrumentationConfigurationStatusResponse:
        """Reports the status of one or more instrumentation configurations from SDK instances. Use this to record when
        configurations become ready, hit errors, become active, or are disabled by limits. Report READY, ERROR, and
        DISABLED when the status changes. Report ACTIVE periodically (for example, every minute) while instrumentation
        is running.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.report_instrumentation_configuration_status(
                body=body, request_options=request_options
            ),
        )

    async def start_canary(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Use this operation to run a canary that has already been created. The frequency of the canary runs is
        determined by the value of the canary's Schedule. To see a canary's schedule, use GetCanary.

        Args:
            name: The name of the canary that you want to run. To find canary names, use DescribeCanaries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_canary(name, request_options=request_options))

    async def start_canary_dry_run(
        self,
        name: str,
        *,
        body: CanaryDryRunStartRequest | CanaryDryRunStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartCanaryDryRunResponse:
        """Use this operation to start a dry run for a canary that has already been created

        Args:
            name: The name of the canary that you want to dry run. To find canary names, use DescribeCanaries.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``SyntheticsValidationException | SyntheticsAccessDeniedException |
                SyntheticsResourceNotFoundException | ConflictException | SyntheticsInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.start_canary_dry_run(name, body=body, request_options=request_options)
        )

    async def start_discovery(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Enables this Amazon Web Services account to be able to use CloudWatch Application Signals by creating the
        AWSServiceRoleForCloudWatchApplicationSignals service-linked role. This service- linked role has the following
        permissions: xray:GetServiceGraph logs:StartQuery logs:GetQueryResults cloudwatch:GetMetricData
        cloudwatch:ListMetrics tag:GetResources autoscaling:DescribeAutoScalingGroups A service-linked CloudTrail event
        channel is created to process CloudTrail events and return change event information. This includes last
        deployment time, userName, eventName, and other event metadata. After completing this step, you still need to
        instrument your Java and Python applications to send data to Application Signals. For more information, see
        Enabling Application Signals.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsAccessDeniedException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.start_discovery(request_options=request_options))

    async def start_live_tail(
        self, x_amz_target: XAmzTargetStartLiveTailOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts a Live Tail streaming session for one or more log groups. A Live Tail session returns a stream of log
        events that have been recently ingested in the log groups. For more information, see Use Live Tail to view logs
        in near real time. The response to this operation is a response stream, over which the server sends live log
        events and the client receives them. The following objects are sent over the stream: A single
        LiveTailSessionStart object is sent at the start of the session. Every second, a LiveTailSessionUpdate object is
        sent. Each of these objects contains an array of the actual log events. If no new log events were ingested in
        the past second, the LiveTailSessionUpdate object will contain an empty array. The array of log events contained
        in a LiveTailSessionUpdate can include as many as 500 log events. If the number of log events matching the
        request exceeds 500 per second, the log events are sampled down to 500 log events to be included in each
        LiveTailSessionUpdate object. If your client consumes the log events slower than the server produces them,
        CloudWatch Logs buffers up to 10 LiveTailSessionUpdate events or 5000 log events, after which it starts dropping
        the olde

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                LimitExceededException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_live_tail(x_amz_target, request_options=request_options))

    async def start_query(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log
        groups or data sources and time range to query and the query string to use. You can query up to 10 data sources
        in a single query. For more information, see CloudWatch Logs Insights Query Syntax. After you run a query using
        StartQuery, the query results are stored by CloudWatch Logs. You can use GetQueryResults to retrieve the results
        of a query, using the queryId that StartQuery returns. Interactive queries started with StartQuery share
        concurrency limits with automated scheduled query executions. Both types of queries count toward the same
        regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent
        slots for interactive queries. To specify the log groups to query, a StartQuery operation must include one of
        the following: Either exactly one of the following parameters: logGroupName, logGroupNames, or
        logGroupIdentifiers Or the queryString must include a SOURCE command to select log groups for the query. The
        SOURCE command can select log groups based on log group name prefix, account ID, and log class, or select data
        sources us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; MalformedQueryException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_query(x_amz_target, request_options=request_options))

    async def start_query_amazon_cloud_watch_operations_api(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartQueryOutput:
        """Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query
        interface. Specify a time period for the data that you want returned by using StartTime and EndTime. You filter
        the query results to return by providing parameters that you specify with FilterParameters. For more information
        about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query
        interface in the Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_query_amazon_cloud_watch_operations_api(
                monitor_name, body=body, request_options=request_options
            ),
        )

    async def stop_canary(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops the canary to prevent all future runs. If the canary is currently running,the run that is in progress
        completes on its own, publishes metrics, and uploads artifacts, but it is not recorded in Synthetics as a
        completed run. You can use StartCanary to start it running again with the canary’s current schedule at any point
        in the future.

        Args:
            name: The name of the canary that you want to stop. To find the names of your canaries, use ListCanaries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.stop_canary(name, request_options=request_options))

    async def stop_query(
        self, x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation
        returns an error indicating that the specified query is not running. This operation can be used to cancel both
        interactive queries and individual scheduled query executions. When used with scheduled queries, StopQuery
        cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.stop_query(x_amz_target, request_options=request_options))

    async def stop_query_amazon_cloud_watch_operations_api(
        self, monitor_name: str, query_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stop a query that is progress for a specific monitor.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to stop. A QueryId is an internally-generated identifier for a
                specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_query_amazon_cloud_watch_operations_api(
                monitor_name, query_id, request_options=request_options
            ),
        )

    async def update_anomaly(
        self, x_amz_target: XAmzTargetUpdateAnomalyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Use this operation to suppress anomaly detection for a specified anomaly or pattern. If you suppress an
        anomaly, CloudWatch Logs won't report new occurrences of that anomaly and won't update that anomaly with new
        data. If you suppress a pattern, CloudWatch Logs won't report any anomalies related to that pattern. You must
        specify either anomalyId or patternId, but you can't specify both parameters in the same operation. If you have
        previously used this operation to suppress detection of a pattern or anomaly, you can use it again to cause
        CloudWatch Logs to end the suppression. To do this, use this operation and specify the anomaly or pattern to
        stop suppressing, and omit the suppressionType and suppressionPeriod parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_anomaly(x_amz_target, request_options=request_options))

    async def update_component_configuration(
        self,
        x_amz_target: XAmzTargetUpdateComponentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the monitoring configurations for the component. The configuration input parameter is an escaped JSON
        of the configuration and should match the schema of what is returned by
        DescribeComponentConfigurationRecommendation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_component_configuration(x_amz_target, request_options=request_options)
        )

    async def update_delivery_configuration(
        self,
        x_amz_target: XAmzTargetUpdateDeliveryConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Use this operation to update the configuration of a delivery to change either the S3 path pattern or the
        format of the delivered logs. You can't use this operation to change the source or destination of the delivery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConflictException; ResourceNotFoundException; ThrottlingException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_delivery_configuration(x_amz_target, request_options=request_options)
        )

    async def update_link(
        self,
        *,
        body: UpdateLinkRequest | UpdateLinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateLinkOutput:
        """Use this operation to change what types of data are shared from a source account to its linked monitoring
        account sink. You can't change the sink or change the monitoring account with this operation. When you update a
        link, you can optionally specify filters that specify which metric namespaces and which log groups are shared
        from the source account to the monitoring account. To update the list of tags associated with the sink, use
        TagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterException; MissingRequiredParameterException
                ResourceNotFoundException ``error`` is ``OamInvalidParameterException | OamResourceNotFoundException |
                OamInternalServiceFault | RawError``."""
        return unwrap(await self._with_raw_response.update_link(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_kms_key(
        self, x_amz_target: XAmzTargetAssociateKmsKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateKmsKeyErrorBody]:
        """Associates the specified KMS key with either one log group in the account, or with all stored CloudWatch Logs
        query insights results in the account. When you use AssociateKmsKey, you specify either the logGroupName
        parameter or the resourceIdentifier parameter. You can't specify both of those parameters in the same operation.
        Specify the logGroupName parameter to cause log events ingested into that log group to be encrypted with that
        key. Only the log events ingested after the key is associated are encrypted with that key. Associating a KMS key
        with a log group overrides any existing associations between the log group and a KMS key. After a KMS key is
        associated with a log group, all newly ingested data for the log group is encrypted using the KMS key. This
        association is stored as long as the data encrypted with the KMS key is still within CloudWatch Logs. This
        enables CloudWatch Logs to decrypt this data whenever it is requested. Associating a key with a log group does
        not cause the results of queries of that log group to be encrypted with that key. To have query results
        encrypted with a KMS key, you must use an AssociateKmsKey operation with the resourceIdentifier parameter that

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateKmsKey"),
            headers=[
                param[XAmzTargetAssociateKmsKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_kms_key_error_mapper,
            request_options=request_options,
        )

    def associate_resource(
        self,
        group_identifier: str,
        *,
        body: GroupAssociateRequest | GroupAssociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateResourceErrorBody]:
        """Associates a canary with a group. Using groups can help you with managing and automating your canaries, and
        you can also view aggregated run results and statistics for all canaries in a group. You must run this operation
        in the Region where the canary exists.

        Args:
            group_identifier: Specifies the group. You can specify the group name, the ARN, or the group ID as the
                GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/group/{GroupIdentifier}/associate"),
            path_params=[param[str]("GroupIdentifier", group_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupAssociateRequest | GroupAssociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_resource_error_mapper,
            request_options=request_options,
        )

    def batch_delete_instrumentation_configurations(
        self,
        *,
        body: (
            BatchDeleteInstrumentationConfigurationsRequest | BatchDeleteInstrumentationConfigurationsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteInstrumentationConfigurationsResponse, BatchDeleteInstrumentationConfigurationsErrorBody]:
        """Deletes multiple instrumentation configurations in a single request. Supports two mutually exclusive
        selection methods: - By scope: Delete all configurations matching a Service + Environment + InstrumentationType
        - By ARN list: Delete specific configurations by providing a list of resource ARNs

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/batch-delete-instrumentation-configurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    BatchDeleteInstrumentationConfigurationsRequest
                    | BatchDeleteInstrumentationConfigurationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteInstrumentationConfigurationsResponse],
            error_mapper=batch_delete_instrumentation_configurations_error_mapper,
            request_options=request_options,
        )

    def batch_get_service_level_objective_budget_report(
        self,
        *,
        body: BudgetReportRequest | BudgetReportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetServiceLevelObjectiveBudgetReportOutput, BatchGetServiceLevelObjectiveBudgetReportErrorBody]:
        """Use this operation to retrieve one or more service level objective (SLO) budget reports. An error budget is
        the amount of time or requests in an unhealthy state that your service can accumulate during an interval before
        your overall SLO budget health is breached and the SLO is considered to be unmet. For example, an SLO with a
        threshold of 99.95% and a monthly interval translates to an error budget of 21.9 minutes of downtime in a 30-day
        month. Budget reports include a health indicator, the attainment value, and remaining budget. For more
        information about SLO error budgets, see SLO concepts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/budget-report"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BudgetReportRequest | BudgetReportRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetServiceLevelObjectiveBudgetReportOutput],
            error_mapper=batch_get_service_level_objective_budget_report_error_mapper,
            request_options=request_options,
        )

    def batch_update_exclusion_windows(
        self,
        *,
        body: ExclusionWindowsRequest | ExclusionWindowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateExclusionWindowsOutput, BatchUpdateExclusionWindowsErrorBody]:
        """Add or remove time window exclusions for one or more Service Level Objectives (SLOs).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.quaternary("/exclusion-windows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ExclusionWindowsRequest | ExclusionWindowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchUpdateExclusionWindowsOutput],
            error_mapper=batch_update_exclusion_windows_error_mapper,
            request_options=request_options,
        )

    def create_instrumentation_configuration(
        self,
        *,
        body: CreateInstrumentationConfigurationRequest | CreateInstrumentationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInstrumentationConfigurationResponse, CreateInstrumentationConfigurationErrorBody]:
        """Creates a dynamic instrumentation configuration for a specific code or endpoint location within a service and
        environment. Configurations are immutable after creation. For BREAKPOINT type configurations, they expire after
        24 hours unless a shorter expiration is provided. For PROBE type configurations, they persist until explicitly
        deleted; an expiration cannot be set for PROBE configurations. If a configuration already exists for the same
        service, environment, signal type, and location, this operation returns a conflict instead of overwriting it.
        Use attribute filters and capture settings to control where the instrumentation runs and which data is
        collected.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/create-instrumentation-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CreateInstrumentationConfigurationRequest | CreateInstrumentationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateInstrumentationConfigurationResponse],
            error_mapper=create_instrumentation_configuration_error_mapper,
            request_options=request_options,
        )

    def create_link(
        self,
        *,
        body: CreateLinkRequest | CreateLinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLinkOutput, CreateLinkErrorBody]:
        """Creates a link between a source account and a sink that you have created in a monitoring account. After the
        link is created, data is sent from the source account to the monitoring account. When you create a link, you can
        optionally specify filters that specify which metric namespaces and which log groups are shared from the source
        account to the monitoring account. Before you create a link, you must create a sink in the monitoring account
        and create a sink policy in that account. The sink policy must permit the source account to link to it. You can
        grant permission to source accounts by granting permission to an entire organization or to individual accounts.
        For more information, see CreateSink and PutSinkPolicy. Each monitoring account can be linked to as many as
        100,000 source accounts. Each source account can be linked to as many as five monitoring accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/CreateLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateLinkRequest | CreateLinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLinkOutput],
            error_mapper=create_link_error_mapper,
            request_options=request_options,
        )

    def create_sink(
        self,
        *,
        body: CreateSinkRequest | CreateSinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSinkOutput, CreateSinkErrorBody]:
        """Use this to create a sink in the current account, so that it can be used as a monitoring account in
        CloudWatch cross-account observability. A sink is a resource that represents an attachment point in a monitoring
        account. Source accounts can link to the sink to send observability data. After you create a sink, you must
        create a sink policy that allows source accounts to attach to it. For more information, see PutSinkPolicy. Each
        account can contain one sink per Region. If you delete a sink, you can then create a new one in that Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/CreateSink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateSinkRequest | CreateSinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSinkOutput],
            error_mapper=create_sink_error_mapper,
            request_options=request_options,
        )

    def delete_grouping_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGroupingConfigurationErrorBody]:
        """Deletes the grouping configuration for this account. This removes all custom grouping attribute definitions
        that were previously configured.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.quaternary("/grouping-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_grouping_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_instrumentation_configuration(
        self,
        *,
        body: DeleteInstrumentationConfigurationRequest | DeleteInstrumentationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteInstrumentationConfigurationResponse, DeleteInstrumentationConfigurationErrorBody]:
        """Deletes the specified instrumentation configuration. SDKs remove the instrumentation during their next sync
        after the configuration is deleted or expires.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/delete-instrumentation-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DeleteInstrumentationConfigurationRequest | DeleteInstrumentationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteInstrumentationConfigurationResponse],
            error_mapper=delete_instrumentation_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_link(
        self,
        *,
        body: DeleteLinkRequest | DeleteLinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteLinkErrorBody]:
        """Deletes a link between a monitoring account sink and a source account. You must run this operation in the
        source account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DeleteLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteLinkRequest | DeleteLinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_link_error_mapper,
            request_options=request_options,
        )

    def delete_retention_policy(
        self, x_amz_target: XAmzTargetDeleteRetentionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRetentionPolicyErrorBody]:
        """Deletes the specified retention policy. Log events do not expire if they belong to log groups without a
        retention policy. If an account-level retention policy applies to this log group, the log group uses the
        retention period from that policy. For more information about account-level retention policies, see
        PutAccountPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRetentionPolicy"),
            headers=[
                param[XAmzTargetDeleteRetentionPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_retention_policy_error_mapper,
            request_options=request_options,
        )

    def delete_sink(
        self,
        *,
        body: DeleteSinkRequest | DeleteSinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSinkErrorBody]:
        """Deletes a sink. You must delete all links to a sink before you can delete that sink.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DeleteSink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteSinkRequest | DeleteSinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_sink_error_mapper,
            request_options=request_options,
        )

    def describe_canaries2(
        self,
        *,
        body: CanariesRequest | CanariesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCanariesResponse, DescribeCanaries2ErrorBody]:
        """This operation returns a list of the canaries in your account, along with full details about each canary.
        This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify
        the Names parameter, the operation is successful only if you have authorization to view all the canaries that
        you specify in your request. If you do not have permission to view any of the canaries, the request fails with a
        403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canaries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanariesRequest | CanariesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeCanariesResponse],
            error_mapper=describe_canaries2_error_mapper,
            request_options=request_options,
        )

    def describe_canaries_last_run2(
        self,
        *,
        body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCanariesLastRunResponse, DescribeCanariesLastRun2ErrorBody]:
        """Use this operation to see information from the most recent run of each canary that you have created. This
        operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the
        Names parameter, the operation is successful only if you have authorization to view all the canaries that you
        specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403
        response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canaries/last-run"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanariesLastRunRequest | CanariesLastRunRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeCanariesLastRunResponse],
            error_mapper=describe_canaries_last_run2_error_mapper,
            request_options=request_options,
        )

    def describe_component_configuration(
        self,
        x_amz_target: XAmzTargetDescribeComponentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeComponentConfigurationErrorBody]:
        """Describes the monitoring configuration of the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeComponentConfiguration"),
            headers=[
                param[XAmzTargetDescribeComponentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_component_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_component_configuration_recommendation(
        self,
        x_amz_target: XAmzTargetDescribeComponentConfigurationRecommendationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeComponentConfigurationRecommendationErrorBody]:
        """Describes the recommended monitoring configuration of the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api(
                "/#DescribeComponentConfigurationRecommendation"
            ),
            headers=[
                param[XAmzTargetDescribeComponentConfigurationRecommendationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_component_configuration_recommendation_error_mapper,
            request_options=request_options,
        )

    def describe_configuration_templates(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationTemplatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigurationTemplatesErrorBody]:
        """Use this operation to return the valid and default values that are used when creating delivery sources,
        delivery destinations, and deliveries. For more information about deliveries, see CreateDelivery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigurationTemplates"),
            headers=[
                param[XAmzTargetDescribeConfigurationTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_configuration_templates_error_mapper,
            request_options=request_options,
        )

    def describe_field_indexes(
        self, x_amz_target: XAmzTargetDescribeFieldIndexesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeFieldIndexesErrorBody]:
        """Returns a list of field indexes discovered in log data. By default, the response includes the DEFAULT,
        CUSTOM, and INACTIVE index categories. To return indexes from other categories, use the indexCategories
        parameter. For more information about field index policies, see PutIndexPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFieldIndexes"),
            headers=[
                param[XAmzTargetDescribeFieldIndexesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_field_indexes_error_mapper,
            request_options=request_options,
        )

    def describe_import_task_batches(
        self,
        x_amz_target: XAmzTargetDescribeImportTaskBatchesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeImportTaskBatchesErrorBody]:
        """Gets detailed information about the individual batches within an import task, including their status and any
        error messages. For CloudTrail Event Data Store sources, a batch refers to a subset of stored events grouped by
        their eventTime.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImportTaskBatches"),
            headers=[
                param[XAmzTargetDescribeImportTaskBatchesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_import_task_batches_error_mapper,
            request_options=request_options,
        )

    def describe_observation(
        self, x_amz_target: XAmzTargetDescribeObservationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeObservationErrorBody]:
        """Describes an anomaly or error with the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeObservation"),
            headers=[
                param[XAmzTargetDescribeObservationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_observation_error_mapper,
            request_options=request_options,
        )

    def describe_problem_observations(
        self,
        x_amz_target: XAmzTargetDescribeProblemObservationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeProblemObservationsErrorBody]:
        """Describes the anomalies or errors associated with the problem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeProblemObservations"),
            headers=[
                param[XAmzTargetDescribeProblemObservationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_problem_observations_error_mapper,
            request_options=request_options,
        )

    def describe_runtime_versions(
        self,
        *,
        body: RuntimeVersionsRequest | RuntimeVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeRuntimeVersionsResponse, DescribeRuntimeVersionsErrorBody]:
        """Returns a list of Synthetics canary runtime versions. For more information, see Canary Runtime Versions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/runtime-versions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuntimeVersionsRequest | RuntimeVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeRuntimeVersionsResponse],
            error_mapper=describe_runtime_versions_error_mapper,
            request_options=request_options,
        )

    def disassociate_kms_key(
        self, x_amz_target: XAmzTargetDisassociateKmsKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisassociateKmsKeyErrorBody]:
        """Disassociates the specified KMS key from the specified log group or from all CloudWatch Logs Insights query
        results in the account. When you use DisassociateKmsKey, you specify either the logGroupName parameter or the
        resourceIdentifier parameter. You can't specify both of those parameters in the same operation. Specify the
        logGroupName parameter to stop using the KMS key to encrypt future log events ingested and stored in the log
        group. Instead, they will be encrypted with the default CloudWatch Logs method. The log events that were
        ingested while the key was associated with the log group are still encrypted with that key. Therefore,
        CloudWatch Logs will need permissions for the key whenever that data is accessed. Specify the resourceIdentifier
        parameter with the query-result resource to stop using the KMS key to encrypt the results of all future
        StartQuery operations in the account. They will instead be encrypted with the default CloudWatch Logs method.
        The results from queries that ran while the key was associated with the account are still encrypted with that
        key. Therefore, CloudWatch Logs will need permissions for the key whenever that data is accessed. It can take up
        to 5 mi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateKmsKey"),
            headers=[
                param[XAmzTargetDisassociateKmsKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_kms_key_error_mapper,
            request_options=request_options,
        )

    def disassociate_resource(
        self,
        group_identifier: str,
        *,
        body: GroupDisassociateRequest | GroupDisassociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateResourceErrorBody]:
        """Removes a canary from a group. You must run this operation in the Region where the canary exists.

        Args:
            group_identifier: Specifies the group. You can specify the group name, the ARN, or the group ID as the
                GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/group/{GroupIdentifier}/disassociate"),
            path_params=[param[str]("GroupIdentifier", group_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupDisassociateRequest | GroupDisassociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_resource_error_mapper,
            request_options=request_options,
        )

    def filter_log_events(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FilterLogEventsErrorBody]:
        """Lists log events from the specified log group. You can list all the log events or filter the results using
        one or more of the following: A filter pattern A time range The log stream name, or a log stream name prefix
        that matches multiple log streams You must have the logs:FilterLogEvents permission to perform this operation.
        You can specify the log group to search by using either logGroupIdentifier or logGroupName. You must include one
        of these two parameters, but you can't include both. FilterLogEvents is a paginated operation. Each page
        returned can contain up to 1 MB of log events or up to 10,000 log events. A returned page might only be
        partially full, or even empty. For example, if the result of a query would return 15,000 log events, the first
        page isn't guaranteed to have 10,000 log events even if they all fit into 1 MB. Partially full or empty pages
        don't necessarily mean that pagination is finished. If the results include a nextToken, there might be more log
        events available. You can return these additional log events by providing the nextToken in a subsequent
        FilterLogEvents operation. If the results don't include a nextToken, then pagination is finished. Specifying the
        l

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#FilterLogEvents"),
            headers=[
                param[XAmzTargetAmazonCloudWatchOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=filter_log_events_error_mapper,
            request_options=request_options,
        )

    def get_app_monitor_data(
        self,
        name: str,
        *,
        body: AppmonitorDataRequest | AppmonitorDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAppMonitorDataResponse, GetAppMonitorDataErrorBody]:
        """Retrieves the raw performance events that RUM has collected from your web application, so that you can do
        your own processing or analysis of this data.

        Args:
            name: The name of the app monitor that collected the data that you want to retrieve.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}/data"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorDataRequest | AppmonitorDataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAppMonitorDataResponse],
            error_mapper=get_app_monitor_data_error_mapper,
            request_options=request_options,
        )

    def get_canary_runs(
        self,
        name: str,
        *,
        body: CanaryRunsRequest | CanaryRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCanaryRunsResponse, GetCanaryRunsErrorBody]:
        """Retrieves a list of runs for a specified canary.

        Args:
            name: The name of the canary that you want to see runs for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canary/{Name}/runs"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanaryRunsRequest | CanaryRunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCanaryRunsResponse],
            error_mapper=get_canary_runs_error_mapper,
            request_options=request_options,
        )

    def get_health_event(
        self,
        monitor_name: str,
        event_id: str,
        *,
        linked_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetHealthEventOutput, GetHealthEventErrorBody]:
        """Gets information that Amazon CloudWatch Internet Monitor has created and stored about a health event for a
        specified monitor. This information includes the impacted locations, and all the information related to the
        event, by location. The information returned includes the impact on performance, availability, and round-trip
        time, information about the network providers (ASNs), the event type, and so on. Information rolled up at the
        global traffic level is also returned, including the impact type and total traffic impact.

        Args:
            monitor_name: The name of the monitor.
            event_id: The internally-generated identifier of a health event. Because EventID contains the forward slash
                (“/”) character, you must URL-encode the EventID field in the request URL.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/HealthEvents/{EventId}"
            ),
            path_params=[param[str]("MonitorName", monitor_name), param[str]("EventId", event_id)],
            query_params=[param[str | None]("LinkedAccountId", linked_account_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetHealthEventOutput],
            error_mapper=get_health_event_error_mapper,
            request_options=request_options,
        )

    def get_instrumentation_configuration(
        self,
        *,
        body: GetInstrumentationConfigurationRequest | GetInstrumentationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetInstrumentationConfigurationResponse, GetInstrumentationConfigurationErrorBody]:
        """Returns the details of a single instrumentation configuration identified by service, environment, signal
        type, and location. Use this to audit or display configuration details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/get-instrumentation-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetInstrumentationConfigurationRequest | GetInstrumentationConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInstrumentationConfigurationResponse],
            error_mapper=get_instrumentation_configuration_error_mapper,
            request_options=request_options,
        )

    def get_instrumentation_configuration_status(
        self,
        *,
        body: (
            GetInstrumentationConfigurationStatusRequest | GetInstrumentationConfigurationStatusRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetInstrumentationConfigurationStatusResponse, GetInstrumentationConfigurationStatusErrorBody]:
        """Retrieves the status history for a single instrumentation configuration during a specified time range. The
        response lists when the configuration was ACTIVE, READY, ERROR, or DISABLED. If no status or time window is
        provided, the operation defaults to ACTIVE events from the last hour.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/get-instrumentation-configuration-status"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GetInstrumentationConfigurationStatusRequest | GetInstrumentationConfigurationStatusRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInstrumentationConfigurationStatusResponse],
            error_mapper=get_instrumentation_configuration_status_error_mapper,
            request_options=request_options,
        )

    def get_internet_event(
        self, event_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInternetEventOutput, GetInternetEventErrorBody]:
        """Gets information that Amazon CloudWatch Internet Monitor has generated about an internet event. Internet
        Monitor displays information about recent global health events, called internet events, on a global outages map
        that is available to all Amazon Web Services customers. The information returned here includes the impacted
        location, when the event started and (if the event is over) ended, the type of event (PERFORMANCE or
        AVAILABILITY), and the status (ACTIVE or RESOLVED).

        Args:
            event_id: The EventId of the internet event to return information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/InternetEvents/{EventId}"),
            path_params=[param[str]("EventId", event_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInternetEventOutput],
            error_mapper=get_internet_event_error_mapper,
            request_options=request_options,
        )

    def get_link(
        self,
        *,
        body: GetLinkRequest | GetLinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLinkOutput, GetLinkErrorBody]:
        """Returns complete information about one link. To use this operation, provide the link ARN. To retrieve a list
        of link ARNs, use ListLinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/GetLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLinkRequest | GetLinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLinkOutput],
            error_mapper=get_link_error_mapper,
            request_options=request_options,
        )

    def get_log_events(
        self, x_amz_target: XAmzTargetGetLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLogEventsErrorBody]:
        """Lists log events from the specified log stream. You can list all of the log events or filter using a time
        range. GetLogEvents is a paginated operation. Each page returned can contain up to 1 MB of log events or up to
        10,000 log events. A returned page might only be partially full, or even empty. For example, if the result of a
        query would return 15,000 log events, the first page isn't guaranteed to have 10,000 log events even if they all
        fit into 1 MB. Partially full or empty pages don't necessarily mean that pagination is finished. As long as the
        nextBackwardToken or nextForwardToken returned is NOT equal to the nextToken that you passed into the API call,
        there might be more log events available. The token that you use depends on the direction you want to move in
        along the log stream. The returned tokens are never null. If you set startFromHead to true and you don’t include
        endTime in your request, you can end up in a situation where the pagination doesn't terminate. This can happen
        when the new log events are being added to the target log streams faster than they are being read. This
        situation is a good use case for the CloudWatch Logs Live Tail feature. If you are using CloudWa

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogEvents"),
            headers=[
                param[XAmzTargetGetLogEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_log_events_error_mapper,
            request_options=request_options,
        )

    def get_log_fields(
        self, x_amz_target: XAmzTargetGetLogFieldsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLogFieldsErrorBody]:
        """Discovers available fields for a specific data source and type. The response includes any field modifications
        introduced through pipelines, such as new fields or changed field types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogFields"),
            headers=[
                param[XAmzTargetGetLogFieldsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_log_fields_error_mapper,
            request_options=request_options,
        )

    def get_log_group_fields(
        self, x_amz_target: XAmzTargetGetLogGroupFieldsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLogGroupFieldsErrorBody]:
        """Returns a list of the fields that are included in log events in the specified log group. Includes the
        percentage of log events that contain each field. The search is limited to a time period that you specify. This
        operation is used for discovering fields within log group events. For discovering fields across data sources,
        use the GetLogFields operation. You can specify the log group to search by using either logGroupIdentifier or
        logGroupName. You must specify one of these parameters, but you can't specify both. In the results, fields that
        start with @ are fields generated by CloudWatch Logs. For example, @timestamp is the timestamp of each log
        event. For more information about the fields that are generated by CloudWatch logs, see Supported Logs and
        Discovered Fields. The response results are sorted by the frequency percentage, starting with the highest
        percentage. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring
        account and view data from the linked source accounts. For more information, see CloudWatch cross-account
        observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogGroupFields"),
            headers=[
                param[XAmzTargetGetLogGroupFieldsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_log_group_fields_error_mapper,
            request_options=request_options,
        )

    def get_log_object(
        self, x_amz_target: XAmzTargetGetLogObjectOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLogObjectErrorBody]:
        """Retrieves a large logging object (LLO) and streams it back. This API is used to fetch the content of large
        portions of log events that have been ingested through the PutOpenTelemetryLogs API. When log events contain
        fields that would cause the total event size to exceed 1MB, CloudWatch Logs automatically processes up to 10
        fields, starting with the largest fields. Each field is truncated as needed to keep the total event size as
        close to 1MB as possible. The excess portions are stored as Large Log Objects (LLOs) and these fields are
        processed separately and LLO reference system fields (in the format @ptr.$[path.to.field]) are added. The path
        in the reference field reflects the original JSON structure where the large field was located. For example, this
        could be @ptr.$['input']['message'], @ptr.$['AAA']['BBB']['CCC']['DDD'], @ptr.$['AAA'], or any other path
        matching your log structure. The GetLogObject API routes requests using SDK host prefix injection. SDK versions
        released before April 1, 2026 route to streaming-logs.Region.amazonaws.com, which does not support VPC
        endpoints. SDK versions released on or after April 1, 2026 route to stream-logs.Region.amazonaws.com, which
        supports

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogObject"),
            headers=[
                param[XAmzTargetGetLogObjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_log_object_error_mapper,
            request_options=request_options,
        )

    def get_log_record(
        self, x_amz_target: XAmzTargetGetLogRecordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLogRecordErrorBody]:
        """Retrieves all of the fields and values of a single log event. All fields are retrieved, even if the original
        query that produced the logRecordPointer retrieved only a subset of fields. Fields are returned as field
        name/field value pairs. The full unparsed log event is returned within @message.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogRecord"),
            headers=[
                param[XAmzTargetGetLogRecordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_log_record_error_mapper,
            request_options=request_options,
        )

    def get_query_results(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetQueryResultsErrorBody]:
        """Returns the results from the specified query. Only the fields requested in the query are returned, along with
        a @ptr field, which is the identifier for the log record. You can use the value of @ptr in a GetLogRecord
        operation to get the full log record. GetQueryResults does not start running a query. To run a query, use
        StartQuery. For more information about how long results of previous queries are available, see CloudWatch Logs
        quotas. If the value of the Status field in the output is Running, this operation returns only partial results.
        If you see a value of Scheduled or Running for the status, you can retry the operation later to see the final
        results. This operation is used both for retrieving results from interactive queries and from automated
        scheduled query executions. Scheduled queries use GetQueryResults internally to retrieve query results for
        processing and delivery to configured destinations. You can retrieve up to 100,000 log event results from a
        query, if available, by using pagination. Use the nextToken returned in the response to request additional pages
        of results, with each page returning up to 10,000 log events. This is only supported for Logs Insights QL and is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueryResults"),
            headers=[
                param[XAmzTargetGetQueryResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_query_results_error_mapper,
            request_options=request_options,
        )

    def get_query_results_amazon_cloud_watch_operations_api(
        self,
        monitor_name: str,
        query_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetQueryResultsOutput, GetQueryResultsAmazonCloudWatchOperationsApiErrorBody]:
        """Return the data for a query with the Amazon CloudWatch Internet Monitor query interface. Specify the query
        that you want to return results for by providing a QueryId and a monitor name. For more information about using
        the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query interface in the
        Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to return data for.
            query_id: The ID of the query that you want to return data results for. A QueryId is an internally-generated
                identifier for a specific query.
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of query results that you want to return with this call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries/{QueryId}/Results"
            ),
            path_params=[param[str]("MonitorName", monitor_name), param[str]("QueryId", query_id)],
            query_params=[param[str | None]("NextToken", next_token), param[int | None]("MaxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetQueryResultsOutput],
            error_mapper=get_query_results_amazon_cloud_watch_operations_api_error_mapper,
            request_options=request_options,
        )

    def get_query_status(
        self, monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetQueryStatusOutput, GetQueryStatusErrorBody]:
        """Returns the current status of a query for the Amazon CloudWatch Internet Monitor query interface, for a
        specified query ID and monitor. When you run a query, check the status to make sure that the query has SUCCEEDED
        before you review the results. QUEUED: The query is scheduled to run. RUNNING: The query is in progress but not
        complete. SUCCEEDED: The query completed sucessfully. FAILED: The query failed due to an error. CANCELED: The
        query was canceled.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to return the status for. A QueryId is an internally-generated
                dentifier for a specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries/{QueryId}/Status"
            ),
            path_params=[param[str]("MonitorName", monitor_name), param[str]("QueryId", query_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetQueryStatusOutput],
            error_mapper=get_query_status_error_mapper,
            request_options=request_options,
        )

    def get_scheduled_query_history(
        self,
        x_amz_target: XAmzTargetGetScheduledQueryHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetScheduledQueryHistoryErrorBody]:
        """Retrieves the execution history of a scheduled query within a specified time range, including query results
        and destination processing status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetScheduledQueryHistory"),
            headers=[
                param[XAmzTargetGetScheduledQueryHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_scheduled_query_history_error_mapper,
            request_options=request_options,
        )

    def get_service(
        self,
        start_time: str,
        end_time: str,
        *,
        body: ServiceRequest | ServiceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetServiceOutput, GetServiceErrorBody]:
        """Returns information about a service discovered by Application Signals.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/service"),
            query_params=[param[str]("StartTime", start_time), param[str]("EndTime", end_time)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceRequest | ServiceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetServiceOutput],
            error_mapper=get_service_error_mapper,
            request_options=request_options,
        )

    def get_sink(
        self,
        *,
        body: GetSinkRequest | GetSinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSinkOutput, GetSinkErrorBody]:
        """Returns complete information about one monitoring account sink. To use this operation, provide the sink ARN.
        To retrieve a list of sink ARNs, use ListSinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/GetSink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetSinkRequest | GetSinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSinkOutput],
            error_mapper=get_sink_error_mapper,
            request_options=request_options,
        )

    def get_sink_policy(
        self,
        *,
        body: GetSinkPolicyRequest | GetSinkPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSinkPolicyOutput, GetSinkPolicyErrorBody]:
        """Returns the current sink policy attached to this sink. The sink policy specifies what accounts can attach to
        this sink as source accounts, and what types of data they can share.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/GetSinkPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetSinkPolicyRequest | GetSinkPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSinkPolicyOutput],
            error_mapper=get_sink_policy_error_mapper,
            request_options=request_options,
        )

    def get_storage_tier_policy(
        self, x_amz_target: XAmzTargetGetStorageTierPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStorageTierPolicyErrorBody]:
        """Returns the storage tier policy for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetStorageTierPolicy"),
            headers=[
                param[XAmzTargetGetStorageTierPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_storage_tier_policy_error_mapper,
            request_options=request_options,
        )

    def list_aggregate_log_group_summaries(
        self,
        x_amz_target: XAmzTargetListAggregateLogGroupSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAggregateLogGroupSummariesErrorBody]:
        """Returns an aggregate summary of all log groups in the Region grouped by specified data source
        characteristics. Supports optional filtering by log group class, name patterns, and data sources. If you perform
        this action in a monitoring account, you can also return aggregated summaries of log groups from source accounts
        that are linked to the monitoring account. For more information about using cross-account observability to set
        up monitoring accounts and source accounts, see CloudWatch cross-account observability. The operation aggregates
        log groups by data source name and type and optionally format, providing counts of log groups that share these
        characteristics. The operation paginates results. By default, it returns up to 50 results and includes a token
        to retrieve more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAggregateLogGroupSummaries"),
            headers=[
                param[XAmzTargetListAggregateLogGroupSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_aggregate_log_group_summaries_error_mapper,
            request_options=request_options,
        )

    def list_anomalies(
        self, x_amz_target: XAmzTargetListAnomaliesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAnomaliesErrorBody]:
        """Returns a list of anomalies that log anomaly detectors have found. For details about the structure format of
        each anomaly object that is returned, see the example in this section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAnomalies"),
            headers=[
                param[XAmzTargetListAnomaliesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_anomalies_error_mapper,
            request_options=request_options,
        )

    def list_app_monitors2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAppMonitorsResponse, ListAppMonitors2ErrorBody]:
        """Returns a list of the Amazon CloudWatch RUM app monitors in the account.

        Args:
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitors"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAppMonitorsResponse],
            error_mapper=list_app_monitors2_error_mapper,
            request_options=request_options,
        )

    def list_associated_groups2(
        self,
        resource_arn: str,
        *,
        body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssociatedGroupsResponse, ListAssociatedGroups2ErrorBody]:
        """Returns a list of the groups that the specified canary is associated with. The canary that you specify must
        be in the current Region.

        Args:
            resource_arn: The ARN of the canary that you want to view groups for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/resource/{ResourceArn}/groups"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceGroupsRequest | ResourceGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssociatedGroupsResponse],
            error_mapper=list_associated_groups2_error_mapper,
            request_options=request_options,
        )

    def list_attached_links(
        self,
        *,
        body: ListAttachedLinksRequest | ListAttachedLinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachedLinksOutput, ListAttachedLinksErrorBody]:
        """Returns a list of source account links that are linked to this monitoring account sink. To use this
        operation, provide the sink ARN. To retrieve a list of sink ARNs, use ListSinks. To find a list of links for one
        source account, use ListLinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/ListAttachedLinks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListAttachedLinksRequest | ListAttachedLinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAttachedLinksOutput],
            error_mapper=list_attached_links_error_mapper,
            request_options=request_options,
        )

    def list_audit_findings(
        self,
        start_time: str,
        end_time: str,
        *,
        body: AuditFindingsRequest | AuditFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditFindingsOutput, ListAuditFindingsErrorBody]:
        """Returns a list of audit findings that provide automated analysis of service behavior and root cause analysis.
        These findings help identify the most significant observations about your services, including performance
        issues, anomalies, and potential problems. The findings are generated using heuristic algorithms based on
        established troubleshooting patterns.

        Args:
            start_time: The start of the time period to retrieve audit findings for. When used in a raw HTTP Query API,
                it is formatted as epoch time in seconds. For example, 1698778057
            end_time: The end of the time period to retrieve audit findings for. When used in a raw HTTP Query API, it
                is formatted as epoch time in seconds. For example, 1698778057
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/auditFindings"),
            query_params=[param[str]("StartTime", start_time), param[str]("EndTime", end_time)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditFindingsRequest | AuditFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAuditFindingsOutput],
            error_mapper=list_audit_findings_error_mapper,
            request_options=request_options,
        )

    def list_configuration_history(
        self,
        x_amz_target: XAmzTargetListConfigurationHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListConfigurationHistoryErrorBody]:
        """Lists the INFO, WARN, and ERROR events for periodic configuration updates performed by Application Insights.
        Examples of events represented are: INFO: creating a new alarm or updating an alarm threshold. WARN: alarm not
        created due to insufficient data points used to predict thresholds. ERROR: alarm not created due to permission
        errors or exceeding quotas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListConfigurationHistory"),
            headers=[
                param[XAmzTargetListConfigurationHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_configuration_history_error_mapper,
            request_options=request_options,
        )

    def list_entity_events(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: EventsRequest | EventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEntityEventsOutput, ListEntityEventsErrorBody]:
        """Returns a list of change events for a specific entity, such as deployments, configuration changes, or other
        state-changing activities. This operation helps track the history of changes that may have affected service
        performance.

        Args:
            max_results: The maximum number of change events to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of change
                events.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/events"),
            query_params=[param[int | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventsRequest | EventsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEntityEventsOutput],
            error_mapper=list_entity_events_error_mapper,
            request_options=request_options,
        )

    def list_group_resources(
        self,
        group_identifier: str,
        *,
        body: GroupResourcesRequest | GroupResourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupResourcesResponse, ListGroupResourcesErrorBody]:
        """This operation returns a list of the ARNs of the canaries that are associated with the specified group.

        Args:
            group_identifier: Specifies the group to return information for. You can specify the group name, the ARN, or
                the group ID as the GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/group/{GroupIdentifier}/resources"),
            path_params=[param[str]("GroupIdentifier", group_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupResourcesRequest | GroupResourcesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroupResourcesResponse],
            error_mapper=list_group_resources_error_mapper,
            request_options=request_options,
        )

    def list_grouping_attribute_definitions(
        self,
        *,
        next_token: str | None = None,
        aws_account_id: str | None = None,
        include_linked_accounts: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupingAttributeDefinitionsOutput, ListGroupingAttributeDefinitionsErrorBody]:
        """Returns the current grouping configuration for this account, including all custom grouping attribute
        definitions that have been configured. These definitions determine how services are logically grouped based on
        telemetry attributes, Amazon Web Services tags, or predefined mappings.

        Args:
            next_token: Include this value, if it was returned by the previous operation, to get the next set of
                grouping attribute definitions.
            aws_account_id: The Amazon Web Services account ID to retrieve grouping attribute definitions for. Use this
                when accessing grouping configurations from a different account in cross-account monitoring scenarios.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                grouping attributes from source accounts in the returned data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/grouping-attribute-definitions"),
            query_params=[
                param[str | None]("NextToken", next_token),
                param[str | None]("AwsAccountId", aws_account_id),
                param[bool | None]("IncludeLinkedAccounts", include_linked_accounts),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroupingAttributeDefinitionsOutput],
            error_mapper=list_grouping_attribute_definitions_error_mapper,
            request_options=request_options,
        )

    def list_groups2(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsResponse, ListGroups2ErrorBody]:
        """Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from
        all Regions are returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsRequest | GroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroupsResponse],
            error_mapper=list_groups2_error_mapper,
            request_options=request_options,
        )

    def list_health_events(
        self,
        monitor_name: str,
        *,
        start_time: str | None = None,
        end_time: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        event_status: str | None = None,
        linked_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHealthEventsOutput, ListHealthEventsErrorBody]:
        """Lists all health events for a monitor in Amazon CloudWatch Internet Monitor. Returns information for health
        events including the event start and end times, and the status. Health events that have start times during the
        time frame that is requested are not included in the list of health events.

        Args:
            monitor_name: The name of the monitor.
            start_time: The time when a health event started.
            end_time: The time when a health event ended. If the health event is still ongoing, then the end time is not
                set.
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of health event objects that you want to return with this call.
            event_status: The status of a health event.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/HealthEvents"
            ),
            path_params=[param[str]("MonitorName", monitor_name)],
            query_params=[
                param[str | None]("StartTime", start_time),
                param[str | None]("EndTime", end_time),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
                param[str | None]("EventStatus", event_status),
                param[str | None]("LinkedAccountId", linked_account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListHealthEventsOutput],
            error_mapper=list_health_events_error_mapper,
            request_options=request_options,
        )

    def list_instrumentation_configurations(
        self,
        *,
        body: ListInstrumentationConfigurationsRequest | ListInstrumentationConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InstrumentationConfigurationsPage, ListInstrumentationConfigurationsErrorBody]:
        """Returns all active instrumentation configurations for a service and environment. SDKs use this operation to
        sync configurations and apply client-side filters locally. Include the previous SyncedAt value to perform
        incremental syncs. When no changes are detected, the response sets Changed to false and omits configuration
        details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/list-instrumentation-configurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ListInstrumentationConfigurationsRequest | ListInstrumentationConfigurationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InstrumentationConfigurationsPage],
            error_mapper=list_instrumentation_configurations_error_mapper,
            request_options=request_options,
        )

    def list_internet_events(
        self,
        *,
        next_token: str | None = None,
        internet_event_max_results: int | None = None,
        start_time: str | None = None,
        end_time: str | None = None,
        event_status: str | None = None,
        event_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInternetEventsOutput, ListInternetEventsErrorBody]:
        """Lists internet events that cause performance or availability issues for client locations. Amazon CloudWatch
        Internet Monitor displays information about recent global health events, called internet events, on a global
        outages map that is available to all Amazon Web Services customers. You can constrain the list of internet
        events returned by providing a start time and end time to define a total time frame for events you want to list.
        Both start time and end time specify the time when an event started. End time is optional. If you don't include
        it, the default end time is the current time. You can also limit the events returned to a specific status
        (ACTIVE or RESOLVED) or type (PERFORMANCE or AVAILABILITY).

        Args:
            next_token: The token for the next set of results. You receive this token from a previous call.
            internet_event_max_results: The number of query results that you want to return with this call.
            start_time: The start time of the time window that you want to get a list of internet events for.
            end_time: The end time of the time window that you want to get a list of internet events for.
            event_status: The status of an internet event.
            event_type: The type of network impairment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/InternetEvents"),
            query_params=[
                param[str | None]("NextToken", next_token),
                param[int | None]("InternetEventMaxResults", internet_event_max_results),
                param[str | None]("StartTime", start_time),
                param[str | None]("EndTime", end_time),
                param[str | None]("EventStatus", event_status),
                param[str | None]("EventType", event_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInternetEventsOutput],
            error_mapper=list_internet_events_error_mapper,
            request_options=request_options,
        )

    def list_links(
        self,
        *,
        body: ListLinksRequest | ListLinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLinksOutput, ListLinksErrorBody]:
        """Use this operation in a source account to return a list of links to monitoring account sinks that this source
        account has. To find a list of links for one monitoring account sink, use ListAttachedLinks from within the
        monitoring account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/ListLinks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLinksRequest | ListLinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLinksOutput],
            error_mapper=list_links_error_mapper,
            request_options=request_options,
        )

    def list_log_pattern_sets(
        self, x_amz_target: XAmzTargetListLogPatternSetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLogPatternSetsErrorBody]:
        """Lists the log pattern sets in the specific application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListLogPatternSets"),
            headers=[
                param[XAmzTargetListLogPatternSetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_log_pattern_sets_error_mapper,
            request_options=request_options,
        )

    def list_service_dependencies(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceDependenciesRequest | ServiceDependenciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceDependenciesOutput, ListServiceDependenciesErrorBody]:
        """Returns a list of service dependencies of the service that you specify. A dependency is an infrastructure
        component that an operation of this service connects with. Dependencies can include Amazon Web Services
        services, Amazon Web Services resources, and third-party services.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested end time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                dependencies.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/service-dependencies"),
            query_params=[
                param[str]("StartTime", start_time),
                param[str]("EndTime", end_time),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceDependenciesRequest | ServiceDependenciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListServiceDependenciesOutput],
            error_mapper=list_service_dependencies_error_mapper,
            request_options=request_options,
        )

    def list_service_dependents(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceDependentsRequest | ServiceDependentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceDependentsOutput, ListServiceDependentsErrorBody]:
        """Returns the list of dependents that invoked the specified service during the provided time range. Dependents
        include other services, CloudWatch Synthetics canaries, and clients that are instrumented with CloudWatch RUM
        app monitors.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                dependents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/service-dependents"),
            query_params=[
                param[str]("StartTime", start_time),
                param[str]("EndTime", end_time),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceDependentsRequest | ServiceDependentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListServiceDependentsOutput],
            error_mapper=list_service_dependents_error_mapper,
            request_options=request_options,
        )

    def list_service_level_objective_exclusion_windows(
        self,
        id_: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceLevelObjectiveExclusionWindowsOutput, ListServiceLevelObjectiveExclusionWindowsErrorBody]:
        """Retrieves all exclusion windows configured for a specific SLO.

        Args:
            id_: The ID of the SLO to list exclusion windows for.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/slo/{Id}/exclusion-windows"),
            path_params=[param[str]("Id", id_)],
            query_params=[param[int | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListServiceLevelObjectiveExclusionWindowsOutput],
            error_mapper=list_service_level_objective_exclusion_windows_error_mapper,
            request_options=request_options,
        )

    def list_service_level_objectives(
        self,
        *,
        operation_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        slo_owner_aws_account_id: str | None = None,
        body: SlosRequest | SlosRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceLevelObjectivesOutput, ListServiceLevelObjectivesErrorBody]:
        """Returns a list of SLOs created in this account.

        Args:
            operation_name: The name of the operation that this SLO is associated with.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                SLO from source accounts in the returned data. When you are monitoring an account, you can use Amazon
                Web Services account ID in KeyAttribute filter for service source account and SloOwnerawsaccountID for
                SLO source account with IncludeLinkedAccounts to filter the returned data to only a single source
                account.
            slo_owner_aws_account_id: SLO's Amazon Web Services account ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/slos"),
            query_params=[
                param[str | None]("OperationName", operation_name),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
                param[bool | None]("IncludeLinkedAccounts", include_linked_accounts),
                param[str | None]("SloOwnerAwsAccountId", slo_owner_aws_account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SlosRequest | SlosRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListServiceLevelObjectivesOutput],
            error_mapper=list_service_level_objectives_error_mapper,
            request_options=request_options,
        )

    def list_service_operations(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceOperationsRequest | ServiceOperationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceOperationsOutput, ListServiceOperationsErrorBody]:
        """Returns a list of the operations of this service that have been discovered by Application Signals. Only the
        operations that were invoked during the specified time range are returned.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested end time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                operations.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/service-operations"),
            query_params=[
                param[str]("StartTime", start_time),
                param[str]("EndTime", end_time),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceOperationsRequest | ServiceOperationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListServiceOperationsOutput],
            error_mapper=list_service_operations_error_mapper,
            request_options=request_options,
        )

    def list_service_states(
        self,
        *,
        body: ServiceStatesRequest | ServiceStatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceStatesOutput, ListServiceStatesErrorBody]:
        """Returns information about the last deployment and other change states of services. This API provides
        visibility into recent changes that may have affected service performance, helping with troubleshooting and
        change correlation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/service/states"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceStatesRequest | ServiceStatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListServiceStatesOutput],
            error_mapper=list_service_states_error_mapper,
            request_options=request_options,
        )

    def list_services(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        aws_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServicesOutput, ListServicesErrorBody]:
        """Returns a list of services that have been discovered by Application Signals. A service represents a minimum
        logical and transactional unit that completes a business function. Services are discovered through Application
        Signals instrumentation.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of
                services.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                services from source accounts in the returned data.
            aws_account_id: Amazon Web Services Account ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/services"),
            query_params=[
                param[str]("StartTime", start_time),
                param[str]("EndTime", end_time),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
                param[bool | None]("IncludeLinkedAccounts", include_linked_accounts),
                param[str | None]("AwsAccountId", aws_account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListServicesOutput],
            error_mapper=list_services_error_mapper,
            request_options=request_options,
        )

    def list_sinks(
        self,
        *,
        body: ListSinksRequest | ListSinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSinksOutput, ListSinksErrorBody]:
        """Use this operation in a monitoring account to return the list of sinks created in that account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/ListSinks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListSinksRequest | ListSinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSinksOutput],
            error_mapper=list_sinks_error_mapper,
            request_options=request_options,
        )

    def list_tags_log_group(
        self, x_amz_target: XAmzTargetListTagsLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsLogGroupErrorBody]:
        """The ListTagsLogGroup operation is on the path to deprecation. We recommend that you use ListTagsForResource
        instead. Lists the tags for the specified log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsLogGroup"),
            headers=[
                param[XAmzTargetListTagsLogGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_log_group_error_mapper,
            request_options=request_options,
        )

    def put_bearer_token_authentication(
        self,
        x_amz_target: XAmzTargetPutBearerTokenAuthenticationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutBearerTokenAuthenticationErrorBody]:
        """Enables or disables bearer token authentication for the specified log group. When enabled on a log group,
        bearer token authentication is enabled on operations until it is explicitly disabled. For information about the
        parameters that are common to all actions, see Common Parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutBearerTokenAuthentication"),
            headers=[
                param[XAmzTargetPutBearerTokenAuthenticationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_bearer_token_authentication_error_mapper,
            request_options=request_options,
        )

    def put_destination_policy(
        self, x_amz_target: XAmzTargetPutDestinationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutDestinationPolicyErrorBody]:
        """Creates or updates an access policy associated with an existing destination. An access policy is an IAM
        policy document that is used to authorize claims to register a subscription filter against a given destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDestinationPolicy"),
            headers=[
                param[XAmzTargetPutDestinationPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_destination_policy_error_mapper,
            request_options=request_options,
        )

    def put_grouping_configuration(
        self,
        *,
        body: GroupingConfigurationRequest | GroupingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutGroupingConfigurationOutput, PutGroupingConfigurationErrorBody]:
        """Creates or updates the grouping configuration for this account. This operation allows you to define custom
        grouping attributes that determine how services are logically grouped based on telemetry attributes, Amazon Web
        Services tags, or predefined mappings. These grouping attributes can then be used to organize and filter
        services in the Application Signals console and APIs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.quaternary("/grouping-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupingConfigurationRequest | GroupingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutGroupingConfigurationOutput],
            error_mapper=put_grouping_configuration_error_mapper,
            request_options=request_options,
        )

    def put_log_events(
        self, x_amz_target: XAmzTargetPutLogEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutLogEventsErrorBody]:
        """Uploads a batch of log events to the specified log stream. The sequence token is now ignored in PutLogEvents
        actions. PutLogEvents actions are always accepted and never return InvalidSequenceTokenException or
        DataAlreadyAcceptedException even if the sequence token is not valid. You can use parallel PutLogEvents actions
        on the same log stream. The batch of events must satisfy the following constraints: The maximum batch size is
        1,048,576 bytes. This size is calculated as the sum of all event messages in UTF-8, plus 26 bytes for each log
        event. Events more than 2 hours in the future are rejected while processing remaining valid events. Events older
        than 14 days or preceding the log group's retention period are rejected while processing remaining valid events.
        The log events in the batch must be in chronological order by their timestamp. The timestamp is the time that
        the event occurred, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. (In Amazon Web
        Services Tools for PowerShell and the Amazon Web Services SDK for .NET, the timestamp is specified in .NET
        format: yyyy-mm-ddThh:mm:ss. For example, 2017-09-15T13:45:30.) A batch of log events in a single request mu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLogEvents"),
            headers=[
                param[XAmzTargetPutLogEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_log_events_error_mapper,
            request_options=request_options,
        )

    def put_log_group_deletion_protection(
        self,
        x_amz_target: XAmzTargetPutLogGroupDeletionProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutLogGroupDeletionProtectionErrorBody]:
        """Enables or disables deletion protection for the specified log group. When enabled on a log group, deletion
        protection blocks all deletion operations until it is explicitly disabled. For information about the parameters
        that are common to all actions, see Common Parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLogGroupDeletionProtection"),
            headers=[
                param[XAmzTargetPutLogGroupDeletionProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_log_group_deletion_protection_error_mapper,
            request_options=request_options,
        )

    def put_retention_policy(
        self, x_amz_target: XAmzTargetPutRetentionPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutRetentionPolicyErrorBody]:
        """Sets the retention of the specified log group. With a retention policy, you can configure the number of days
        for which to retain log events in the specified log group. Account-level retention policies created with
        PutAccountPolicy override the retention that you set with PutRetentionPolicy. If an account-level retention
        policy applies to the log group, this operation succeeds and CloudWatch Logs saves the retention period that you
        specify, but the retention period from the account-level policy continues to determine when log events in the
        log group expire. DescribeLogGroups returns the retention period from the policy in retentionInDays and the name
        of the policy in retentionPolicyName. The retention period that you set with this operation takes effect if the
        account-level policy no longer applies to the log group. CloudWatch Logs doesn't immediately delete log events
        when they reach their retention setting. It typically takes up to 72 hours after that before log events are
        deleted, but in rare situations might take longer. To illustrate, imagine that you change a log group to have a
        longer retention setting when it contains log events that are past the expiration date, but haven't

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRetentionPolicy"),
            headers=[
                param[XAmzTargetPutRetentionPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_retention_policy_error_mapper,
            request_options=request_options,
        )

    def put_rum_events2(
        self,
        id_: str,
        *,
        body: AppmonitorsRequest | AppmonitorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutRumEvents2ErrorBody]:
        """Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code
        snippet that RUM generates for you to add to your application includes PutRumEvents operations to send this data
        to RUM. Each PutRumEvents operation can send a batch of events from one user session.

        Args:
            id_: The ID of the app monitor that is sending this data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitors/{Id}/"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorsRequest | AppmonitorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_rum_events2_error_mapper,
            request_options=request_options,
        )

    def put_sink_policy(
        self,
        *,
        body: PutSinkPolicyRequest | PutSinkPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutSinkPolicyOutput, PutSinkPolicyErrorBody]:
        """Creates or updates the resource policy that grants permissions to source accounts to link to the monitoring
        account sink. When you create a sink policy, you can grant permissions to all accounts in an organization or to
        individual accounts. You can also use a sink policy to limit the types of data that is shared. The six types of
        services with their respective resource types that you can allow or deny are: Metrics - Specify with
        AWS::CloudWatch::Metric Log groups - Specify with AWS::Logs::LogGroup Traces - Specify with AWS::XRay::Trace
        Application Insights - Applications - Specify with AWS::ApplicationInsights::Application Internet Monitor -
        Specify with AWS::InternetMonitor::Monitor Application Signals - Specify with AWS::ApplicationSignals::Service
        and AWS::ApplicationSignals::ServiceLevelObjective See the examples in this section to see how to specify
        permitted source accounts and data types.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/PutSinkPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutSinkPolicyRequest | PutSinkPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutSinkPolicyOutput],
            error_mapper=put_sink_policy_error_mapper,
            request_options=request_options,
        )

    def put_storage_tier_policy(
        self, x_amz_target: XAmzTargetPutStorageTierPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutStorageTierPolicyErrorBody]:
        """Sets the storage tier policy for the account. When you set the storage tier to INTELLIGENT_TIERING, the
        service automatically moves log data to the most cost-effective storage tier based on access frequency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutStorageTierPolicy"),
            headers=[
                param[XAmzTargetPutStorageTierPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_storage_tier_policy_error_mapper,
            request_options=request_options,
        )

    def report_instrumentation_configuration_status(
        self,
        *,
        body: (
            ReportInstrumentationConfigurationStatusRequest | ReportInstrumentationConfigurationStatusRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportInstrumentationConfigurationStatusResponse, ReportInstrumentationConfigurationStatusErrorBody]:
        """Reports the status of one or more instrumentation configurations from SDK instances. Use this to record when
        configurations become ready, hit errors, become active, or are disabled by limits. Report READY, ERROR, and
        DISABLED when the status changes. Report ACTIVE periodically (for example, every minute) while instrumentation
        is running.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/report-instrumentation-configuration-status"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ReportInstrumentationConfigurationStatusRequest
                    | ReportInstrumentationConfigurationStatusRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ReportInstrumentationConfigurationStatusResponse],
            error_mapper=report_instrumentation_configuration_status_error_mapper,
            request_options=request_options,
        )

    def start_canary(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartCanaryErrorBody]:
        """Use this operation to run a canary that has already been created. The frequency of the canary runs is
        determined by the value of the canary's Schedule. To see a canary's schedule, use GetCanary.

        Args:
            name: The name of the canary that you want to run. To find canary names, use DescribeCanaries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canary/{Name}/start"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_canary_error_mapper,
            request_options=request_options,
        )

    def start_canary_dry_run(
        self,
        name: str,
        *,
        body: CanaryDryRunStartRequest | CanaryDryRunStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartCanaryDryRunResponse, StartCanaryDryRunErrorBody]:
        """Use this operation to start a dry run for a canary that has already been created

        Args:
            name: The name of the canary that you want to dry run. To find canary names, use DescribeCanaries.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canary/{Name}/dry-run/start"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanaryDryRunStartRequest | CanaryDryRunStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartCanaryDryRunResponse],
            error_mapper=start_canary_dry_run_error_mapper,
            request_options=request_options,
        )

    def start_discovery(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartDiscoveryErrorBody]:
        """Enables this Amazon Web Services account to be able to use CloudWatch Application Signals by creating the
        AWSServiceRoleForCloudWatchApplicationSignals service-linked role. This service- linked role has the following
        permissions: xray:GetServiceGraph logs:StartQuery logs:GetQueryResults cloudwatch:GetMetricData
        cloudwatch:ListMetrics tag:GetResources autoscaling:DescribeAutoScalingGroups A service-linked CloudTrail event
        channel is created to process CloudTrail events and return change event information. This includes last
        deployment time, userName, eventName, and other event metadata. After completing this step, you still need to
        instrument your Java and Python applications to send data to Application Signals. For more information, see
        Enabling Application Signals.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/start-discovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_discovery_error_mapper,
            request_options=request_options,
        )

    def start_live_tail(
        self, x_amz_target: XAmzTargetStartLiveTailOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartLiveTailErrorBody]:
        """Starts a Live Tail streaming session for one or more log groups. A Live Tail session returns a stream of log
        events that have been recently ingested in the log groups. For more information, see Use Live Tail to view logs
        in near real time. The response to this operation is a response stream, over which the server sends live log
        events and the client receives them. The following objects are sent over the stream: A single
        LiveTailSessionStart object is sent at the start of the session. Every second, a LiveTailSessionUpdate object is
        sent. Each of these objects contains an array of the actual log events. If no new log events were ingested in
        the past second, the LiveTailSessionUpdate object will contain an empty array. The array of log events contained
        in a LiveTailSessionUpdate can include as many as 500 log events. If the number of log events matching the
        request exceeds 500 per second, the log events are sampled down to 500 log events to be included in each
        LiveTailSessionUpdate object. If your client consumes the log events slower than the server produces them,
        CloudWatch Logs buffers up to 10 LiveTailSessionUpdate events or 5000 log events, after which it starts dropping
        the olde

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartLiveTail"),
            headers=[
                param[XAmzTargetStartLiveTailOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_live_tail_error_mapper,
            request_options=request_options,
        )

    def start_query(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartQueryErrorBody]:
        """Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log
        groups or data sources and time range to query and the query string to use. You can query up to 10 data sources
        in a single query. For more information, see CloudWatch Logs Insights Query Syntax. After you run a query using
        StartQuery, the query results are stored by CloudWatch Logs. You can use GetQueryResults to retrieve the results
        of a query, using the queryId that StartQuery returns. Interactive queries started with StartQuery share
        concurrency limits with automated scheduled query executions. Both types of queries count toward the same
        regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent
        slots for interactive queries. To specify the log groups to query, a StartQuery operation must include one of
        the following: Either exactly one of the following parameters: logGroupName, logGroupNames, or
        logGroupIdentifiers Or the queryString must include a SOURCE command to select log groups for the query. The
        SOURCE command can select log groups based on log group name prefix, account ID, and log class, or select data
        sources us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartQuery"),
            headers=[
                param[XAmzTargetStartQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_query_error_mapper,
            request_options=request_options,
        )

    def start_query_amazon_cloud_watch_operations_api(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartQueryOutput, StartQueryAmazonCloudWatchOperationsApiErrorBody]:
        """Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query
        interface. Specify a time period for the data that you want returned by using StartTime and EndTime. You filter
        the query results to return by providing parameters that you specify with FilterParameters. For more information
        about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query
        interface in the Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries"
            ),
            path_params=[param[str]("MonitorName", monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartQueryOutput],
            error_mapper=start_query_amazon_cloud_watch_operations_api_error_mapper,
            request_options=request_options,
        )

    def stop_canary(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopCanaryErrorBody]:
        """Stops the canary to prevent all future runs. If the canary is currently running,the run that is in progress
        completes on its own, publishes metrics, and uploads artifacts, but it is not recorded in Synthetics as a
        completed run. You can use StartCanary to start it running again with the canary’s current schedule at any point
        in the future.

        Args:
            name: The name of the canary that you want to stop. To find the names of your canaries, use ListCanaries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canary/{Name}/stop"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_canary_error_mapper,
            request_options=request_options,
        )

    def stop_query(
        self, x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopQueryErrorBody]:
        """Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation
        returns an error indicating that the specified query is not running. This operation can be used to cancel both
        interactive queries and individual scheduled query executions. When used with scheduled queries, StopQuery
        cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopQuery"),
            headers=[
                param[XAmzTargetStopQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_query_error_mapper,
            request_options=request_options,
        )

    def stop_query_amazon_cloud_watch_operations_api(
        self, monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopQueryAmazonCloudWatchOperationsApiErrorBody]:
        """Stop a query that is progress for a specific monitor.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to stop. A QueryId is an internally-generated identifier for a
                specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries/{QueryId}"
            ),
            path_params=[param[str]("MonitorName", monitor_name), param[str]("QueryId", query_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_query_amazon_cloud_watch_operations_api_error_mapper,
            request_options=request_options,
        )

    def update_anomaly(
        self, x_amz_target: XAmzTargetUpdateAnomalyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateAnomalyErrorBody]:
        """Use this operation to suppress anomaly detection for a specified anomaly or pattern. If you suppress an
        anomaly, CloudWatch Logs won't report new occurrences of that anomaly and won't update that anomaly with new
        data. If you suppress a pattern, CloudWatch Logs won't report any anomalies related to that pattern. You must
        specify either anomalyId or patternId, but you can't specify both parameters in the same operation. If you have
        previously used this operation to suppress detection of a pattern or anomaly, you can use it again to cause
        CloudWatch Logs to end the suppression. To do this, use this operation and specify the anomaly or pattern to
        stop suppressing, and omit the suppressionType and suppressionPeriod parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAnomaly"),
            headers=[
                param[XAmzTargetUpdateAnomalyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_anomaly_error_mapper,
            request_options=request_options,
        )

    def update_component_configuration(
        self,
        x_amz_target: XAmzTargetUpdateComponentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateComponentConfigurationErrorBody]:
        """Updates the monitoring configurations for the component. The configuration input parameter is an escaped JSON
        of the configuration and should match the schema of what is returned by
        DescribeComponentConfigurationRecommendation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateComponentConfiguration"),
            headers=[
                param[XAmzTargetUpdateComponentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_component_configuration_error_mapper,
            request_options=request_options,
        )

    def update_delivery_configuration(
        self,
        x_amz_target: XAmzTargetUpdateDeliveryConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDeliveryConfigurationErrorBody]:
        """Use this operation to update the configuration of a delivery to change either the S3 path pattern or the
        format of the delivered logs. You can't use this operation to change the source or destination of the delivery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDeliveryConfiguration"),
            headers=[
                param[XAmzTargetUpdateDeliveryConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_delivery_configuration_error_mapper,
            request_options=request_options,
        )

    def update_link(
        self,
        *,
        body: UpdateLinkRequest | UpdateLinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateLinkOutput, UpdateLinkErrorBody]:
        """Use this operation to change what types of data are shared from a source account to its linked monitoring
        account sink. You can't change the sink or change the monitoring account with this operation. When you update a
        link, you can optionally specify filters that specify which metric namespaces and which log groups are shared
        from the source account to the monitoring account. To update the list of tags associated with the sink, use
        TagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/UpdateLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateLinkRequest | UpdateLinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateLinkOutput],
            error_mapper=update_link_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_kms_key(
        self, x_amz_target: XAmzTargetAssociateKmsKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateKmsKeyErrorBody]:
        """Associates the specified KMS key with either one log group in the account, or with all stored CloudWatch Logs
        query insights results in the account. When you use AssociateKmsKey, you specify either the logGroupName
        parameter or the resourceIdentifier parameter. You can't specify both of those parameters in the same operation.
        Specify the logGroupName parameter to cause log events ingested into that log group to be encrypted with that
        key. Only the log events ingested after the key is associated are encrypted with that key. Associating a KMS key
        with a log group overrides any existing associations between the log group and a KMS key. After a KMS key is
        associated with a log group, all newly ingested data for the log group is encrypted using the KMS key. This
        association is stored as long as the data encrypted with the KMS key is still within CloudWatch Logs. This
        enables CloudWatch Logs to decrypt this data whenever it is requested. Associating a key with a log group does
        not cause the results of queries of that log group to be encrypted with that key. To have query results
        encrypted with a KMS key, you must use an AssociateKmsKey operation with the resourceIdentifier parameter that

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateKmsKey"),
            headers=[
                param[XAmzTargetAssociateKmsKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_kms_key_error_mapper,
            request_options=request_options,
        )

    async def associate_resource(
        self,
        group_identifier: str,
        *,
        body: GroupAssociateRequest | GroupAssociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateResourceErrorBody]:
        """Associates a canary with a group. Using groups can help you with managing and automating your canaries, and
        you can also view aggregated run results and statistics for all canaries in a group. You must run this operation
        in the Region where the canary exists.

        Args:
            group_identifier: Specifies the group. You can specify the group name, the ARN, or the group ID as the
                GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/group/{GroupIdentifier}/associate"),
            path_params=[param[str]("GroupIdentifier", group_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupAssociateRequest | GroupAssociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_resource_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_instrumentation_configurations(
        self,
        *,
        body: (
            BatchDeleteInstrumentationConfigurationsRequest | BatchDeleteInstrumentationConfigurationsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteInstrumentationConfigurationsResponse, BatchDeleteInstrumentationConfigurationsErrorBody]:
        """Deletes multiple instrumentation configurations in a single request. Supports two mutually exclusive
        selection methods: - By scope: Delete all configurations matching a Service + Environment + InstrumentationType
        - By ARN list: Delete specific configurations by providing a list of resource ARNs

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/batch-delete-instrumentation-configurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    BatchDeleteInstrumentationConfigurationsRequest
                    | BatchDeleteInstrumentationConfigurationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteInstrumentationConfigurationsResponse],
            error_mapper=batch_delete_instrumentation_configurations_error_mapper,
            request_options=request_options,
        )

    async def batch_get_service_level_objective_budget_report(
        self,
        *,
        body: BudgetReportRequest | BudgetReportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetServiceLevelObjectiveBudgetReportOutput, BatchGetServiceLevelObjectiveBudgetReportErrorBody]:
        """Use this operation to retrieve one or more service level objective (SLO) budget reports. An error budget is
        the amount of time or requests in an unhealthy state that your service can accumulate during an interval before
        your overall SLO budget health is breached and the SLO is considered to be unmet. For example, an SLO with a
        threshold of 99.95% and a monthly interval translates to an error budget of 21.9 minutes of downtime in a 30-day
        month. Budget reports include a health indicator, the attainment value, and remaining budget. For more
        information about SLO error budgets, see SLO concepts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/budget-report"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BudgetReportRequest | BudgetReportRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetServiceLevelObjectiveBudgetReportOutput],
            error_mapper=batch_get_service_level_objective_budget_report_error_mapper,
            request_options=request_options,
        )

    async def batch_update_exclusion_windows(
        self,
        *,
        body: ExclusionWindowsRequest | ExclusionWindowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateExclusionWindowsOutput, BatchUpdateExclusionWindowsErrorBody]:
        """Add or remove time window exclusions for one or more Service Level Objectives (SLOs).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.quaternary("/exclusion-windows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ExclusionWindowsRequest | ExclusionWindowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchUpdateExclusionWindowsOutput],
            error_mapper=batch_update_exclusion_windows_error_mapper,
            request_options=request_options,
        )

    async def create_instrumentation_configuration(
        self,
        *,
        body: CreateInstrumentationConfigurationRequest | CreateInstrumentationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInstrumentationConfigurationResponse, CreateInstrumentationConfigurationErrorBody]:
        """Creates a dynamic instrumentation configuration for a specific code or endpoint location within a service and
        environment. Configurations are immutable after creation. For BREAKPOINT type configurations, they expire after
        24 hours unless a shorter expiration is provided. For PROBE type configurations, they persist until explicitly
        deleted; an expiration cannot be set for PROBE configurations. If a configuration already exists for the same
        service, environment, signal type, and location, this operation returns a conflict instead of overwriting it.
        Use attribute filters and capture settings to control where the instrumentation runs and which data is
        collected.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/create-instrumentation-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CreateInstrumentationConfigurationRequest | CreateInstrumentationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateInstrumentationConfigurationResponse],
            error_mapper=create_instrumentation_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_link(
        self,
        *,
        body: CreateLinkRequest | CreateLinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLinkOutput, CreateLinkErrorBody]:
        """Creates a link between a source account and a sink that you have created in a monitoring account. After the
        link is created, data is sent from the source account to the monitoring account. When you create a link, you can
        optionally specify filters that specify which metric namespaces and which log groups are shared from the source
        account to the monitoring account. Before you create a link, you must create a sink in the monitoring account
        and create a sink policy in that account. The sink policy must permit the source account to link to it. You can
        grant permission to source accounts by granting permission to an entire organization or to individual accounts.
        For more information, see CreateSink and PutSinkPolicy. Each monitoring account can be linked to as many as
        100,000 source accounts. Each source account can be linked to as many as five monitoring accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/CreateLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateLinkRequest | CreateLinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLinkOutput],
            error_mapper=create_link_error_mapper,
            request_options=request_options,
        )

    async def create_sink(
        self,
        *,
        body: CreateSinkRequest | CreateSinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSinkOutput, CreateSinkErrorBody]:
        """Use this to create a sink in the current account, so that it can be used as a monitoring account in
        CloudWatch cross-account observability. A sink is a resource that represents an attachment point in a monitoring
        account. Source accounts can link to the sink to send observability data. After you create a sink, you must
        create a sink policy that allows source accounts to attach to it. For more information, see PutSinkPolicy. Each
        account can contain one sink per Region. If you delete a sink, you can then create a new one in that Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/CreateSink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateSinkRequest | CreateSinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSinkOutput],
            error_mapper=create_sink_error_mapper,
            request_options=request_options,
        )

    async def delete_grouping_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGroupingConfigurationErrorBody]:
        """Deletes the grouping configuration for this account. This removes all custom grouping attribute definitions
        that were previously configured.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.quaternary("/grouping-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_grouping_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_instrumentation_configuration(
        self,
        *,
        body: DeleteInstrumentationConfigurationRequest | DeleteInstrumentationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteInstrumentationConfigurationResponse, DeleteInstrumentationConfigurationErrorBody]:
        """Deletes the specified instrumentation configuration. SDKs remove the instrumentation during their next sync
        after the configuration is deleted or expires.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/delete-instrumentation-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DeleteInstrumentationConfigurationRequest | DeleteInstrumentationConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteInstrumentationConfigurationResponse],
            error_mapper=delete_instrumentation_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_link(
        self,
        *,
        body: DeleteLinkRequest | DeleteLinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteLinkErrorBody]:
        """Deletes a link between a monitoring account sink and a source account. You must run this operation in the
        source account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DeleteLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteLinkRequest | DeleteLinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_link_error_mapper,
            request_options=request_options,
        )

    async def delete_retention_policy(
        self,
        x_amz_target: XAmzTargetDeleteRetentionPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRetentionPolicyErrorBody]:
        """Deletes the specified retention policy. Log events do not expire if they belong to log groups without a
        retention policy. If an account-level retention policy applies to this log group, the log group uses the
        retention period from that policy. For more information about account-level retention policies, see
        PutAccountPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRetentionPolicy"),
            headers=[
                param[XAmzTargetDeleteRetentionPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_retention_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_sink(
        self,
        *,
        body: DeleteSinkRequest | DeleteSinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSinkErrorBody]:
        """Deletes a sink. You must delete all links to a sink before you can delete that sink.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DeleteSink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteSinkRequest | DeleteSinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_sink_error_mapper,
            request_options=request_options,
        )

    async def describe_canaries2(
        self,
        *,
        body: CanariesRequest | CanariesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCanariesResponse, DescribeCanaries2ErrorBody]:
        """This operation returns a list of the canaries in your account, along with full details about each canary.
        This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify
        the Names parameter, the operation is successful only if you have authorization to view all the canaries that
        you specify in your request. If you do not have permission to view any of the canaries, the request fails with a
        403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canaries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanariesRequest | CanariesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeCanariesResponse],
            error_mapper=describe_canaries2_error_mapper,
            request_options=request_options,
        )

    async def describe_canaries_last_run2(
        self,
        *,
        body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCanariesLastRunResponse, DescribeCanariesLastRun2ErrorBody]:
        """Use this operation to see information from the most recent run of each canary that you have created. This
        operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the
        Names parameter, the operation is successful only if you have authorization to view all the canaries that you
        specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403
        response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canaries/last-run"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanariesLastRunRequest | CanariesLastRunRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeCanariesLastRunResponse],
            error_mapper=describe_canaries_last_run2_error_mapper,
            request_options=request_options,
        )

    async def describe_component_configuration(
        self,
        x_amz_target: XAmzTargetDescribeComponentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeComponentConfigurationErrorBody]:
        """Describes the monitoring configuration of the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeComponentConfiguration"),
            headers=[
                param[XAmzTargetDescribeComponentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_component_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_component_configuration_recommendation(
        self,
        x_amz_target: XAmzTargetDescribeComponentConfigurationRecommendationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeComponentConfigurationRecommendationErrorBody]:
        """Describes the recommended monitoring configuration of the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api(
                "/#DescribeComponentConfigurationRecommendation"
            ),
            headers=[
                param[XAmzTargetDescribeComponentConfigurationRecommendationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_component_configuration_recommendation_error_mapper,
            request_options=request_options,
        )

    async def describe_configuration_templates(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigurationTemplatesErrorBody]:
        """Use this operation to return the valid and default values that are used when creating delivery sources,
        delivery destinations, and deliveries. For more information about deliveries, see CreateDelivery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigurationTemplates"),
            headers=[
                param[XAmzTargetDescribeConfigurationTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_configuration_templates_error_mapper,
            request_options=request_options,
        )

    async def describe_field_indexes(
        self,
        x_amz_target: XAmzTargetDescribeFieldIndexesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFieldIndexesErrorBody]:
        """Returns a list of field indexes discovered in log data. By default, the response includes the DEFAULT,
        CUSTOM, and INACTIVE index categories. To return indexes from other categories, use the indexCategories
        parameter. For more information about field index policies, see PutIndexPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFieldIndexes"),
            headers=[
                param[XAmzTargetDescribeFieldIndexesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_field_indexes_error_mapper,
            request_options=request_options,
        )

    async def describe_import_task_batches(
        self,
        x_amz_target: XAmzTargetDescribeImportTaskBatchesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeImportTaskBatchesErrorBody]:
        """Gets detailed information about the individual batches within an import task, including their status and any
        error messages. For CloudTrail Event Data Store sources, a batch refers to a subset of stored events grouped by
        their eventTime.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImportTaskBatches"),
            headers=[
                param[XAmzTargetDescribeImportTaskBatchesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_import_task_batches_error_mapper,
            request_options=request_options,
        )

    async def describe_observation(
        self,
        x_amz_target: XAmzTargetDescribeObservationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeObservationErrorBody]:
        """Describes an anomaly or error with the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeObservation"),
            headers=[
                param[XAmzTargetDescribeObservationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_observation_error_mapper,
            request_options=request_options,
        )

    async def describe_problem_observations(
        self,
        x_amz_target: XAmzTargetDescribeProblemObservationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeProblemObservationsErrorBody]:
        """Describes the anomalies or errors associated with the problem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeProblemObservations"),
            headers=[
                param[XAmzTargetDescribeProblemObservationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_problem_observations_error_mapper,
            request_options=request_options,
        )

    async def describe_runtime_versions(
        self,
        *,
        body: RuntimeVersionsRequest | RuntimeVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeRuntimeVersionsResponse, DescribeRuntimeVersionsErrorBody]:
        """Returns a list of Synthetics canary runtime versions. For more information, see Canary Runtime Versions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/runtime-versions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuntimeVersionsRequest | RuntimeVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeRuntimeVersionsResponse],
            error_mapper=describe_runtime_versions_error_mapper,
            request_options=request_options,
        )

    async def disassociate_kms_key(
        self,
        x_amz_target: XAmzTargetDisassociateKmsKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateKmsKeyErrorBody]:
        """Disassociates the specified KMS key from the specified log group or from all CloudWatch Logs Insights query
        results in the account. When you use DisassociateKmsKey, you specify either the logGroupName parameter or the
        resourceIdentifier parameter. You can't specify both of those parameters in the same operation. Specify the
        logGroupName parameter to stop using the KMS key to encrypt future log events ingested and stored in the log
        group. Instead, they will be encrypted with the default CloudWatch Logs method. The log events that were
        ingested while the key was associated with the log group are still encrypted with that key. Therefore,
        CloudWatch Logs will need permissions for the key whenever that data is accessed. Specify the resourceIdentifier
        parameter with the query-result resource to stop using the KMS key to encrypt the results of all future
        StartQuery operations in the account. They will instead be encrypted with the default CloudWatch Logs method.
        The results from queries that ran while the key was associated with the account are still encrypted with that
        key. Therefore, CloudWatch Logs will need permissions for the key whenever that data is accessed. It can take up
        to 5 mi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateKmsKey"),
            headers=[
                param[XAmzTargetDisassociateKmsKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_kms_key_error_mapper,
            request_options=request_options,
        )

    async def disassociate_resource(
        self,
        group_identifier: str,
        *,
        body: GroupDisassociateRequest | GroupDisassociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateResourceErrorBody]:
        """Removes a canary from a group. You must run this operation in the Region where the canary exists.

        Args:
            group_identifier: Specifies the group. You can specify the group name, the ARN, or the group ID as the
                GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/group/{GroupIdentifier}/disassociate"),
            path_params=[param[str]("GroupIdentifier", group_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupDisassociateRequest | GroupDisassociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_resource_error_mapper,
            request_options=request_options,
        )

    async def filter_log_events(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FilterLogEventsErrorBody]:
        """Lists log events from the specified log group. You can list all the log events or filter the results using
        one or more of the following: A filter pattern A time range The log stream name, or a log stream name prefix
        that matches multiple log streams You must have the logs:FilterLogEvents permission to perform this operation.
        You can specify the log group to search by using either logGroupIdentifier or logGroupName. You must include one
        of these two parameters, but you can't include both. FilterLogEvents is a paginated operation. Each page
        returned can contain up to 1 MB of log events or up to 10,000 log events. A returned page might only be
        partially full, or even empty. For example, if the result of a query would return 15,000 log events, the first
        page isn't guaranteed to have 10,000 log events even if they all fit into 1 MB. Partially full or empty pages
        don't necessarily mean that pagination is finished. If the results include a nextToken, there might be more log
        events available. You can return these additional log events by providing the nextToken in a subsequent
        FilterLogEvents operation. If the results don't include a nextToken, then pagination is finished. Specifying the
        l

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#FilterLogEvents"),
            headers=[
                param[XAmzTargetAmazonCloudWatchOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=filter_log_events_error_mapper,
            request_options=request_options,
        )

    async def get_app_monitor_data(
        self,
        name: str,
        *,
        body: AppmonitorDataRequest | AppmonitorDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAppMonitorDataResponse, GetAppMonitorDataErrorBody]:
        """Retrieves the raw performance events that RUM has collected from your web application, so that you can do
        your own processing or analysis of this data.

        Args:
            name: The name of the app monitor that collected the data that you want to retrieve.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}/data"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorDataRequest | AppmonitorDataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAppMonitorDataResponse],
            error_mapper=get_app_monitor_data_error_mapper,
            request_options=request_options,
        )

    async def get_canary_runs(
        self,
        name: str,
        *,
        body: CanaryRunsRequest | CanaryRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCanaryRunsResponse, GetCanaryRunsErrorBody]:
        """Retrieves a list of runs for a specified canary.

        Args:
            name: The name of the canary that you want to see runs for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canary/{Name}/runs"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanaryRunsRequest | CanaryRunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCanaryRunsResponse],
            error_mapper=get_canary_runs_error_mapper,
            request_options=request_options,
        )

    async def get_health_event(
        self,
        monitor_name: str,
        event_id: str,
        *,
        linked_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetHealthEventOutput, GetHealthEventErrorBody]:
        """Gets information that Amazon CloudWatch Internet Monitor has created and stored about a health event for a
        specified monitor. This information includes the impacted locations, and all the information related to the
        event, by location. The information returned includes the impact on performance, availability, and round-trip
        time, information about the network providers (ASNs), the event type, and so on. Information rolled up at the
        global traffic level is also returned, including the impact type and total traffic impact.

        Args:
            monitor_name: The name of the monitor.
            event_id: The internally-generated identifier of a health event. Because EventID contains the forward slash
                (“/”) character, you must URL-encode the EventID field in the request URL.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/HealthEvents/{EventId}"
            ),
            path_params=[param[str]("MonitorName", monitor_name), param[str]("EventId", event_id)],
            query_params=[param[str | None]("LinkedAccountId", linked_account_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetHealthEventOutput],
            error_mapper=get_health_event_error_mapper,
            request_options=request_options,
        )

    async def get_instrumentation_configuration(
        self,
        *,
        body: GetInstrumentationConfigurationRequest | GetInstrumentationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetInstrumentationConfigurationResponse, GetInstrumentationConfigurationErrorBody]:
        """Returns the details of a single instrumentation configuration identified by service, environment, signal
        type, and location. Use this to audit or display configuration details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/get-instrumentation-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetInstrumentationConfigurationRequest | GetInstrumentationConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInstrumentationConfigurationResponse],
            error_mapper=get_instrumentation_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_instrumentation_configuration_status(
        self,
        *,
        body: (
            GetInstrumentationConfigurationStatusRequest | GetInstrumentationConfigurationStatusRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetInstrumentationConfigurationStatusResponse, GetInstrumentationConfigurationStatusErrorBody]:
        """Retrieves the status history for a single instrumentation configuration during a specified time range. The
        response lists when the configuration was ACTIVE, READY, ERROR, or DISABLED. If no status or time window is
        provided, the operation defaults to ACTIVE events from the last hour.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/get-instrumentation-configuration-status"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GetInstrumentationConfigurationStatusRequest | GetInstrumentationConfigurationStatusRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInstrumentationConfigurationStatusResponse],
            error_mapper=get_instrumentation_configuration_status_error_mapper,
            request_options=request_options,
        )

    async def get_internet_event(
        self, event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInternetEventOutput, GetInternetEventErrorBody]:
        """Gets information that Amazon CloudWatch Internet Monitor has generated about an internet event. Internet
        Monitor displays information about recent global health events, called internet events, on a global outages map
        that is available to all Amazon Web Services customers. The information returned here includes the impacted
        location, when the event started and (if the event is over) ended, the type of event (PERFORMANCE or
        AVAILABILITY), and the status (ACTIVE or RESOLVED).

        Args:
            event_id: The EventId of the internet event to return information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/InternetEvents/{EventId}"),
            path_params=[param[str]("EventId", event_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInternetEventOutput],
            error_mapper=get_internet_event_error_mapper,
            request_options=request_options,
        )

    async def get_link(
        self,
        *,
        body: GetLinkRequest | GetLinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLinkOutput, GetLinkErrorBody]:
        """Returns complete information about one link. To use this operation, provide the link ARN. To retrieve a list
        of link ARNs, use ListLinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/GetLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLinkRequest | GetLinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLinkOutput],
            error_mapper=get_link_error_mapper,
            request_options=request_options,
        )

    async def get_log_events(
        self, x_amz_target: XAmzTargetGetLogEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLogEventsErrorBody]:
        """Lists log events from the specified log stream. You can list all of the log events or filter using a time
        range. GetLogEvents is a paginated operation. Each page returned can contain up to 1 MB of log events or up to
        10,000 log events. A returned page might only be partially full, or even empty. For example, if the result of a
        query would return 15,000 log events, the first page isn't guaranteed to have 10,000 log events even if they all
        fit into 1 MB. Partially full or empty pages don't necessarily mean that pagination is finished. As long as the
        nextBackwardToken or nextForwardToken returned is NOT equal to the nextToken that you passed into the API call,
        there might be more log events available. The token that you use depends on the direction you want to move in
        along the log stream. The returned tokens are never null. If you set startFromHead to true and you don’t include
        endTime in your request, you can end up in a situation where the pagination doesn't terminate. This can happen
        when the new log events are being added to the target log streams faster than they are being read. This
        situation is a good use case for the CloudWatch Logs Live Tail feature. If you are using CloudWa

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogEvents"),
            headers=[
                param[XAmzTargetGetLogEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_log_events_error_mapper,
            request_options=request_options,
        )

    async def get_log_fields(
        self, x_amz_target: XAmzTargetGetLogFieldsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLogFieldsErrorBody]:
        """Discovers available fields for a specific data source and type. The response includes any field modifications
        introduced through pipelines, such as new fields or changed field types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogFields"),
            headers=[
                param[XAmzTargetGetLogFieldsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_log_fields_error_mapper,
            request_options=request_options,
        )

    async def get_log_group_fields(
        self,
        x_amz_target: XAmzTargetGetLogGroupFieldsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLogGroupFieldsErrorBody]:
        """Returns a list of the fields that are included in log events in the specified log group. Includes the
        percentage of log events that contain each field. The search is limited to a time period that you specify. This
        operation is used for discovering fields within log group events. For discovering fields across data sources,
        use the GetLogFields operation. You can specify the log group to search by using either logGroupIdentifier or
        logGroupName. You must specify one of these parameters, but you can't specify both. In the results, fields that
        start with @ are fields generated by CloudWatch Logs. For example, @timestamp is the timestamp of each log
        event. For more information about the fields that are generated by CloudWatch logs, see Supported Logs and
        Discovered Fields. The response results are sorted by the frequency percentage, starting with the highest
        percentage. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring
        account and view data from the linked source accounts. For more information, see CloudWatch cross-account
        observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogGroupFields"),
            headers=[
                param[XAmzTargetGetLogGroupFieldsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_log_group_fields_error_mapper,
            request_options=request_options,
        )

    async def get_log_object(
        self, x_amz_target: XAmzTargetGetLogObjectOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLogObjectErrorBody]:
        """Retrieves a large logging object (LLO) and streams it back. This API is used to fetch the content of large
        portions of log events that have been ingested through the PutOpenTelemetryLogs API. When log events contain
        fields that would cause the total event size to exceed 1MB, CloudWatch Logs automatically processes up to 10
        fields, starting with the largest fields. Each field is truncated as needed to keep the total event size as
        close to 1MB as possible. The excess portions are stored as Large Log Objects (LLOs) and these fields are
        processed separately and LLO reference system fields (in the format @ptr.$[path.to.field]) are added. The path
        in the reference field reflects the original JSON structure where the large field was located. For example, this
        could be @ptr.$['input']['message'], @ptr.$['AAA']['BBB']['CCC']['DDD'], @ptr.$['AAA'], or any other path
        matching your log structure. The GetLogObject API routes requests using SDK host prefix injection. SDK versions
        released before April 1, 2026 route to streaming-logs.Region.amazonaws.com, which does not support VPC
        endpoints. SDK versions released on or after April 1, 2026 route to stream-logs.Region.amazonaws.com, which
        supports

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogObject"),
            headers=[
                param[XAmzTargetGetLogObjectOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_log_object_error_mapper,
            request_options=request_options,
        )

    async def get_log_record(
        self, x_amz_target: XAmzTargetGetLogRecordOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLogRecordErrorBody]:
        """Retrieves all of the fields and values of a single log event. All fields are retrieved, even if the original
        query that produced the logRecordPointer retrieved only a subset of fields. Fields are returned as field
        name/field value pairs. The full unparsed log event is returned within @message.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogRecord"),
            headers=[
                param[XAmzTargetGetLogRecordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_log_record_error_mapper,
            request_options=request_options,
        )

    async def get_query_results(
        self, x_amz_target: XAmzTargetGetQueryResultsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetQueryResultsErrorBody]:
        """Returns the results from the specified query. Only the fields requested in the query are returned, along with
        a @ptr field, which is the identifier for the log record. You can use the value of @ptr in a GetLogRecord
        operation to get the full log record. GetQueryResults does not start running a query. To run a query, use
        StartQuery. For more information about how long results of previous queries are available, see CloudWatch Logs
        quotas. If the value of the Status field in the output is Running, this operation returns only partial results.
        If you see a value of Scheduled or Running for the status, you can retry the operation later to see the final
        results. This operation is used both for retrieving results from interactive queries and from automated
        scheduled query executions. Scheduled queries use GetQueryResults internally to retrieve query results for
        processing and delivery to configured destinations. You can retrieve up to 100,000 log event results from a
        query, if available, by using pagination. Use the nextToken returned in the response to request additional pages
        of results, with each page returning up to 10,000 log events. This is only supported for Logs Insights QL and is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueryResults"),
            headers=[
                param[XAmzTargetGetQueryResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_query_results_error_mapper,
            request_options=request_options,
        )

    async def get_query_results_amazon_cloud_watch_operations_api(
        self,
        monitor_name: str,
        query_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetQueryResultsOutput, GetQueryResultsAmazonCloudWatchOperationsApiErrorBody]:
        """Return the data for a query with the Amazon CloudWatch Internet Monitor query interface. Specify the query
        that you want to return results for by providing a QueryId and a monitor name. For more information about using
        the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query interface in the
        Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to return data for.
            query_id: The ID of the query that you want to return data results for. A QueryId is an internally-generated
                identifier for a specific query.
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of query results that you want to return with this call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries/{QueryId}/Results"
            ),
            path_params=[param[str]("MonitorName", monitor_name), param[str]("QueryId", query_id)],
            query_params=[param[str | None]("NextToken", next_token), param[int | None]("MaxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetQueryResultsOutput],
            error_mapper=get_query_results_amazon_cloud_watch_operations_api_error_mapper,
            request_options=request_options,
        )

    async def get_query_status(
        self, monitor_name: str, query_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetQueryStatusOutput, GetQueryStatusErrorBody]:
        """Returns the current status of a query for the Amazon CloudWatch Internet Monitor query interface, for a
        specified query ID and monitor. When you run a query, check the status to make sure that the query has SUCCEEDED
        before you review the results. QUEUED: The query is scheduled to run. RUNNING: The query is in progress but not
        complete. SUCCEEDED: The query completed sucessfully. FAILED: The query failed due to an error. CANCELED: The
        query was canceled.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to return the status for. A QueryId is an internally-generated
                dentifier for a specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries/{QueryId}/Status"
            ),
            path_params=[param[str]("MonitorName", monitor_name), param[str]("QueryId", query_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetQueryStatusOutput],
            error_mapper=get_query_status_error_mapper,
            request_options=request_options,
        )

    async def get_scheduled_query_history(
        self,
        x_amz_target: XAmzTargetGetScheduledQueryHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetScheduledQueryHistoryErrorBody]:
        """Retrieves the execution history of a scheduled query within a specified time range, including query results
        and destination processing status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetScheduledQueryHistory"),
            headers=[
                param[XAmzTargetGetScheduledQueryHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_scheduled_query_history_error_mapper,
            request_options=request_options,
        )

    async def get_service(
        self,
        start_time: str,
        end_time: str,
        *,
        body: ServiceRequest | ServiceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetServiceOutput, GetServiceErrorBody]:
        """Returns information about a service discovered by Application Signals.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/service"),
            query_params=[param[str]("StartTime", start_time), param[str]("EndTime", end_time)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceRequest | ServiceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetServiceOutput],
            error_mapper=get_service_error_mapper,
            request_options=request_options,
        )

    async def get_sink(
        self,
        *,
        body: GetSinkRequest | GetSinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSinkOutput, GetSinkErrorBody]:
        """Returns complete information about one monitoring account sink. To use this operation, provide the sink ARN.
        To retrieve a list of sink ARNs, use ListSinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/GetSink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetSinkRequest | GetSinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSinkOutput],
            error_mapper=get_sink_error_mapper,
            request_options=request_options,
        )

    async def get_sink_policy(
        self,
        *,
        body: GetSinkPolicyRequest | GetSinkPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSinkPolicyOutput, GetSinkPolicyErrorBody]:
        """Returns the current sink policy attached to this sink. The sink policy specifies what accounts can attach to
        this sink as source accounts, and what types of data they can share.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/GetSinkPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetSinkPolicyRequest | GetSinkPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSinkPolicyOutput],
            error_mapper=get_sink_policy_error_mapper,
            request_options=request_options,
        )

    async def get_storage_tier_policy(
        self,
        x_amz_target: XAmzTargetGetStorageTierPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetStorageTierPolicyErrorBody]:
        """Returns the storage tier policy for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetStorageTierPolicy"),
            headers=[
                param[XAmzTargetGetStorageTierPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_storage_tier_policy_error_mapper,
            request_options=request_options,
        )

    async def list_aggregate_log_group_summaries(
        self,
        x_amz_target: XAmzTargetListAggregateLogGroupSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAggregateLogGroupSummariesErrorBody]:
        """Returns an aggregate summary of all log groups in the Region grouped by specified data source
        characteristics. Supports optional filtering by log group class, name patterns, and data sources. If you perform
        this action in a monitoring account, you can also return aggregated summaries of log groups from source accounts
        that are linked to the monitoring account. For more information about using cross-account observability to set
        up monitoring accounts and source accounts, see CloudWatch cross-account observability. The operation aggregates
        log groups by data source name and type and optionally format, providing counts of log groups that share these
        characteristics. The operation paginates results. By default, it returns up to 50 results and includes a token
        to retrieve more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAggregateLogGroupSummaries"),
            headers=[
                param[XAmzTargetListAggregateLogGroupSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_aggregate_log_group_summaries_error_mapper,
            request_options=request_options,
        )

    async def list_anomalies(
        self, x_amz_target: XAmzTargetListAnomaliesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAnomaliesErrorBody]:
        """Returns a list of anomalies that log anomaly detectors have found. For details about the structure format of
        each anomaly object that is returned, see the example in this section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAnomalies"),
            headers=[
                param[XAmzTargetListAnomaliesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_anomalies_error_mapper,
            request_options=request_options,
        )

    async def list_app_monitors2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAppMonitorsResponse, ListAppMonitors2ErrorBody]:
        """Returns a list of the Amazon CloudWatch RUM app monitors in the account.

        Args:
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitors"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAppMonitorsResponse],
            error_mapper=list_app_monitors2_error_mapper,
            request_options=request_options,
        )

    async def list_associated_groups2(
        self,
        resource_arn: str,
        *,
        body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssociatedGroupsResponse, ListAssociatedGroups2ErrorBody]:
        """Returns a list of the groups that the specified canary is associated with. The canary that you specify must
        be in the current Region.

        Args:
            resource_arn: The ARN of the canary that you want to view groups for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/resource/{ResourceArn}/groups"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceGroupsRequest | ResourceGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssociatedGroupsResponse],
            error_mapper=list_associated_groups2_error_mapper,
            request_options=request_options,
        )

    async def list_attached_links(
        self,
        *,
        body: ListAttachedLinksRequest | ListAttachedLinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachedLinksOutput, ListAttachedLinksErrorBody]:
        """Returns a list of source account links that are linked to this monitoring account sink. To use this
        operation, provide the sink ARN. To retrieve a list of sink ARNs, use ListSinks. To find a list of links for one
        source account, use ListLinks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/ListAttachedLinks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListAttachedLinksRequest | ListAttachedLinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAttachedLinksOutput],
            error_mapper=list_attached_links_error_mapper,
            request_options=request_options,
        )

    async def list_audit_findings(
        self,
        start_time: str,
        end_time: str,
        *,
        body: AuditFindingsRequest | AuditFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditFindingsOutput, ListAuditFindingsErrorBody]:
        """Returns a list of audit findings that provide automated analysis of service behavior and root cause analysis.
        These findings help identify the most significant observations about your services, including performance
        issues, anomalies, and potential problems. The findings are generated using heuristic algorithms based on
        established troubleshooting patterns.

        Args:
            start_time: The start of the time period to retrieve audit findings for. When used in a raw HTTP Query API,
                it is formatted as epoch time in seconds. For example, 1698778057
            end_time: The end of the time period to retrieve audit findings for. When used in a raw HTTP Query API, it
                is formatted as epoch time in seconds. For example, 1698778057
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/auditFindings"),
            query_params=[param[str]("StartTime", start_time), param[str]("EndTime", end_time)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditFindingsRequest | AuditFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAuditFindingsOutput],
            error_mapper=list_audit_findings_error_mapper,
            request_options=request_options,
        )

    async def list_configuration_history(
        self,
        x_amz_target: XAmzTargetListConfigurationHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListConfigurationHistoryErrorBody]:
        """Lists the INFO, WARN, and ERROR events for periodic configuration updates performed by Application Insights.
        Examples of events represented are: INFO: creating a new alarm or updating an alarm threshold. WARN: alarm not
        created due to insufficient data points used to predict thresholds. ERROR: alarm not created due to permission
        errors or exceeding quotas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListConfigurationHistory"),
            headers=[
                param[XAmzTargetListConfigurationHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_configuration_history_error_mapper,
            request_options=request_options,
        )

    async def list_entity_events(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: EventsRequest | EventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEntityEventsOutput, ListEntityEventsErrorBody]:
        """Returns a list of change events for a specific entity, such as deployments, configuration changes, or other
        state-changing activities. This operation helps track the history of changes that may have affected service
        performance.

        Args:
            max_results: The maximum number of change events to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of change
                events.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/events"),
            query_params=[param[int | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventsRequest | EventsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEntityEventsOutput],
            error_mapper=list_entity_events_error_mapper,
            request_options=request_options,
        )

    async def list_group_resources(
        self,
        group_identifier: str,
        *,
        body: GroupResourcesRequest | GroupResourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupResourcesResponse, ListGroupResourcesErrorBody]:
        """This operation returns a list of the ARNs of the canaries that are associated with the specified group.

        Args:
            group_identifier: Specifies the group to return information for. You can specify the group name, the ARN, or
                the group ID as the GroupIdentifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/group/{GroupIdentifier}/resources"),
            path_params=[param[str]("GroupIdentifier", group_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupResourcesRequest | GroupResourcesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroupResourcesResponse],
            error_mapper=list_group_resources_error_mapper,
            request_options=request_options,
        )

    async def list_grouping_attribute_definitions(
        self,
        *,
        next_token: str | None = None,
        aws_account_id: str | None = None,
        include_linked_accounts: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupingAttributeDefinitionsOutput, ListGroupingAttributeDefinitionsErrorBody]:
        """Returns the current grouping configuration for this account, including all custom grouping attribute
        definitions that have been configured. These definitions determine how services are logically grouped based on
        telemetry attributes, Amazon Web Services tags, or predefined mappings.

        Args:
            next_token: Include this value, if it was returned by the previous operation, to get the next set of
                grouping attribute definitions.
            aws_account_id: The Amazon Web Services account ID to retrieve grouping attribute definitions for. Use this
                when accessing grouping configurations from a different account in cross-account monitoring scenarios.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                grouping attributes from source accounts in the returned data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/grouping-attribute-definitions"),
            query_params=[
                param[str | None]("NextToken", next_token),
                param[str | None]("AwsAccountId", aws_account_id),
                param[bool | None]("IncludeLinkedAccounts", include_linked_accounts),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroupingAttributeDefinitionsOutput],
            error_mapper=list_grouping_attribute_definitions_error_mapper,
            request_options=request_options,
        )

    async def list_groups2(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsResponse, ListGroups2ErrorBody]:
        """Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from
        all Regions are returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsRequest | GroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroupsResponse],
            error_mapper=list_groups2_error_mapper,
            request_options=request_options,
        )

    async def list_health_events(
        self,
        monitor_name: str,
        *,
        start_time: str | None = None,
        end_time: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        event_status: str | None = None,
        linked_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHealthEventsOutput, ListHealthEventsErrorBody]:
        """Lists all health events for a monitor in Amazon CloudWatch Internet Monitor. Returns information for health
        events including the event start and end times, and the status. Health events that have start times during the
        time frame that is requested are not included in the list of health events.

        Args:
            monitor_name: The name of the monitor.
            start_time: The time when a health event started.
            end_time: The time when a health event ended. If the health event is still ongoing, then the end time is not
                set.
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of health event objects that you want to return with this call.
            event_status: The status of a health event.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/HealthEvents"
            ),
            path_params=[param[str]("MonitorName", monitor_name)],
            query_params=[
                param[str | None]("StartTime", start_time),
                param[str | None]("EndTime", end_time),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
                param[str | None]("EventStatus", event_status),
                param[str | None]("LinkedAccountId", linked_account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListHealthEventsOutput],
            error_mapper=list_health_events_error_mapper,
            request_options=request_options,
        )

    async def list_instrumentation_configurations(
        self,
        *,
        body: ListInstrumentationConfigurationsRequest | ListInstrumentationConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InstrumentationConfigurationsPage, ListInstrumentationConfigurationsErrorBody]:
        """Returns all active instrumentation configurations for a service and environment. SDKs use this operation to
        sync configurations and apply client-side filters locally. Include the previous SyncedAt value to perform
        incremental syncs. When no changes are detected, the response sets Changed to false and omits configuration
        details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/list-instrumentation-configurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ListInstrumentationConfigurationsRequest | ListInstrumentationConfigurationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InstrumentationConfigurationsPage],
            error_mapper=list_instrumentation_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_internet_events(
        self,
        *,
        next_token: str | None = None,
        internet_event_max_results: int | None = None,
        start_time: str | None = None,
        end_time: str | None = None,
        event_status: str | None = None,
        event_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInternetEventsOutput, ListInternetEventsErrorBody]:
        """Lists internet events that cause performance or availability issues for client locations. Amazon CloudWatch
        Internet Monitor displays information about recent global health events, called internet events, on a global
        outages map that is available to all Amazon Web Services customers. You can constrain the list of internet
        events returned by providing a start time and end time to define a total time frame for events you want to list.
        Both start time and end time specify the time when an event started. End time is optional. If you don't include
        it, the default end time is the current time. You can also limit the events returned to a specific status
        (ACTIVE or RESOLVED) or type (PERFORMANCE or AVAILABILITY).

        Args:
            next_token: The token for the next set of results. You receive this token from a previous call.
            internet_event_max_results: The number of query results that you want to return with this call.
            start_time: The start time of the time window that you want to get a list of internet events for.
            end_time: The end time of the time window that you want to get a list of internet events for.
            event_status: The status of an internet event.
            event_type: The type of network impairment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/InternetEvents"),
            query_params=[
                param[str | None]("NextToken", next_token),
                param[int | None]("InternetEventMaxResults", internet_event_max_results),
                param[str | None]("StartTime", start_time),
                param[str | None]("EndTime", end_time),
                param[str | None]("EventStatus", event_status),
                param[str | None]("EventType", event_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInternetEventsOutput],
            error_mapper=list_internet_events_error_mapper,
            request_options=request_options,
        )

    async def list_links(
        self,
        *,
        body: ListLinksRequest | ListLinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLinksOutput, ListLinksErrorBody]:
        """Use this operation in a source account to return a list of links to monitoring account sinks that this source
        account has. To find a list of links for one monitoring account sink, use ListAttachedLinks from within the
        monitoring account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/ListLinks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLinksRequest | ListLinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLinksOutput],
            error_mapper=list_links_error_mapper,
            request_options=request_options,
        )

    async def list_log_pattern_sets(
        self,
        x_amz_target: XAmzTargetListLogPatternSetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLogPatternSetsErrorBody]:
        """Lists the log pattern sets in the specific application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListLogPatternSets"),
            headers=[
                param[XAmzTargetListLogPatternSetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_log_pattern_sets_error_mapper,
            request_options=request_options,
        )

    async def list_service_dependencies(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceDependenciesRequest | ServiceDependenciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceDependenciesOutput, ListServiceDependenciesErrorBody]:
        """Returns a list of service dependencies of the service that you specify. A dependency is an infrastructure
        component that an operation of this service connects with. Dependencies can include Amazon Web Services
        services, Amazon Web Services resources, and third-party services.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested end time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                dependencies.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/service-dependencies"),
            query_params=[
                param[str]("StartTime", start_time),
                param[str]("EndTime", end_time),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceDependenciesRequest | ServiceDependenciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListServiceDependenciesOutput],
            error_mapper=list_service_dependencies_error_mapper,
            request_options=request_options,
        )

    async def list_service_dependents(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceDependentsRequest | ServiceDependentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceDependentsOutput, ListServiceDependentsErrorBody]:
        """Returns the list of dependents that invoked the specified service during the provided time range. Dependents
        include other services, CloudWatch Synthetics canaries, and clients that are instrumented with CloudWatch RUM
        app monitors.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                dependents.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/service-dependents"),
            query_params=[
                param[str]("StartTime", start_time),
                param[str]("EndTime", end_time),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceDependentsRequest | ServiceDependentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListServiceDependentsOutput],
            error_mapper=list_service_dependents_error_mapper,
            request_options=request_options,
        )

    async def list_service_level_objective_exclusion_windows(
        self,
        id_: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceLevelObjectiveExclusionWindowsOutput, ListServiceLevelObjectiveExclusionWindowsErrorBody]:
        """Retrieves all exclusion windows configured for a specific SLO.

        Args:
            id_: The ID of the SLO to list exclusion windows for.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/slo/{Id}/exclusion-windows"),
            path_params=[param[str]("Id", id_)],
            query_params=[param[int | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListServiceLevelObjectiveExclusionWindowsOutput],
            error_mapper=list_service_level_objective_exclusion_windows_error_mapper,
            request_options=request_options,
        )

    async def list_service_level_objectives(
        self,
        *,
        operation_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        slo_owner_aws_account_id: str | None = None,
        body: SlosRequest | SlosRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceLevelObjectivesOutput, ListServiceLevelObjectivesErrorBody]:
        """Returns a list of SLOs created in this account.

        Args:
            operation_name: The name of the operation that this SLO is associated with.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                SLO from source accounts in the returned data. When you are monitoring an account, you can use Amazon
                Web Services account ID in KeyAttribute filter for service source account and SloOwnerawsaccountID for
                SLO source account with IncludeLinkedAccounts to filter the returned data to only a single source
                account.
            slo_owner_aws_account_id: SLO's Amazon Web Services account ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/slos"),
            query_params=[
                param[str | None]("OperationName", operation_name),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
                param[bool | None]("IncludeLinkedAccounts", include_linked_accounts),
                param[str | None]("SloOwnerAwsAccountId", slo_owner_aws_account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SlosRequest | SlosRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListServiceLevelObjectivesOutput],
            error_mapper=list_service_level_objectives_error_mapper,
            request_options=request_options,
        )

    async def list_service_operations(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ServiceOperationsRequest | ServiceOperationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceOperationsOutput, ListServiceOperationsErrorBody]:
        """Returns a list of the operations of this service that have been discovered by Application Signals. Only the
        operations that were invoked during the specified time range are returned.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested end time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                operations.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/service-operations"),
            query_params=[
                param[str]("StartTime", start_time),
                param[str]("EndTime", end_time),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceOperationsRequest | ServiceOperationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListServiceOperationsOutput],
            error_mapper=list_service_operations_error_mapper,
            request_options=request_options,
        )

    async def list_service_states(
        self,
        *,
        body: ServiceStatesRequest | ServiceStatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceStatesOutput, ListServiceStatesErrorBody]:
        """Returns information about the last deployment and other change states of services. This API provides
        visibility into recent changes that may have affected service performance, helping with troubleshooting and
        change correlation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/service/states"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ServiceStatesRequest | ServiceStatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListServiceStatesOutput],
            error_mapper=list_service_states_error_mapper,
            request_options=request_options,
        )

    async def list_services(
        self,
        start_time: str,
        end_time: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        aws_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServicesOutput, ListServicesErrorBody]:
        """Returns a list of services that have been discovered by Application Signals. A service represents a minimum
        logical and transactional unit that completes a business function. Services are discovered through Application
        Signals instrumentation.

        Args:
            start_time: The start of the time period to retrieve information about. When used in a raw HTTP Query API,
                it is formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be
                rounded to the nearest hour.
            end_time: The end of the time period to retrieve information about. When used in a raw HTTP Query API, it is
                formatted as be epoch time in seconds. For example: 1698778057 Your requested start time will be rounded
                to the nearest hour.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of
                services.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                services from source accounts in the returned data.
            aws_account_id: Amazon Web Services Account ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/services"),
            query_params=[
                param[str]("StartTime", start_time),
                param[str]("EndTime", end_time),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
                param[bool | None]("IncludeLinkedAccounts", include_linked_accounts),
                param[str | None]("AwsAccountId", aws_account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListServicesOutput],
            error_mapper=list_services_error_mapper,
            request_options=request_options,
        )

    async def list_sinks(
        self,
        *,
        body: ListSinksRequest | ListSinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSinksOutput, ListSinksErrorBody]:
        """Use this operation in a monitoring account to return the list of sinks created in that account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/ListSinks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListSinksRequest | ListSinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSinksOutput],
            error_mapper=list_sinks_error_mapper,
            request_options=request_options,
        )

    async def list_tags_log_group(
        self, x_amz_target: XAmzTargetListTagsLogGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsLogGroupErrorBody]:
        """The ListTagsLogGroup operation is on the path to deprecation. We recommend that you use ListTagsForResource
        instead. Lists the tags for the specified log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsLogGroup"),
            headers=[
                param[XAmzTargetListTagsLogGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_log_group_error_mapper,
            request_options=request_options,
        )

    async def put_bearer_token_authentication(
        self,
        x_amz_target: XAmzTargetPutBearerTokenAuthenticationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutBearerTokenAuthenticationErrorBody]:
        """Enables or disables bearer token authentication for the specified log group. When enabled on a log group,
        bearer token authentication is enabled on operations until it is explicitly disabled. For information about the
        parameters that are common to all actions, see Common Parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutBearerTokenAuthentication"),
            headers=[
                param[XAmzTargetPutBearerTokenAuthenticationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_bearer_token_authentication_error_mapper,
            request_options=request_options,
        )

    async def put_destination_policy(
        self,
        x_amz_target: XAmzTargetPutDestinationPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutDestinationPolicyErrorBody]:
        """Creates or updates an access policy associated with an existing destination. An access policy is an IAM
        policy document that is used to authorize claims to register a subscription filter against a given destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDestinationPolicy"),
            headers=[
                param[XAmzTargetPutDestinationPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_destination_policy_error_mapper,
            request_options=request_options,
        )

    async def put_grouping_configuration(
        self,
        *,
        body: GroupingConfigurationRequest | GroupingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutGroupingConfigurationOutput, PutGroupingConfigurationErrorBody]:
        """Creates or updates the grouping configuration for this account. This operation allows you to define custom
        grouping attributes that determine how services are logically grouped based on telemetry attributes, Amazon Web
        Services tags, or predefined mappings. These grouping attributes can then be used to organize and filter
        services in the Application Signals console and APIs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.quaternary("/grouping-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupingConfigurationRequest | GroupingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutGroupingConfigurationOutput],
            error_mapper=put_grouping_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_log_events(
        self, x_amz_target: XAmzTargetPutLogEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutLogEventsErrorBody]:
        """Uploads a batch of log events to the specified log stream. The sequence token is now ignored in PutLogEvents
        actions. PutLogEvents actions are always accepted and never return InvalidSequenceTokenException or
        DataAlreadyAcceptedException even if the sequence token is not valid. You can use parallel PutLogEvents actions
        on the same log stream. The batch of events must satisfy the following constraints: The maximum batch size is
        1,048,576 bytes. This size is calculated as the sum of all event messages in UTF-8, plus 26 bytes for each log
        event. Events more than 2 hours in the future are rejected while processing remaining valid events. Events older
        than 14 days or preceding the log group's retention period are rejected while processing remaining valid events.
        The log events in the batch must be in chronological order by their timestamp. The timestamp is the time that
        the event occurred, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. (In Amazon Web
        Services Tools for PowerShell and the Amazon Web Services SDK for .NET, the timestamp is specified in .NET
        format: yyyy-mm-ddThh:mm:ss. For example, 2017-09-15T13:45:30.) A batch of log events in a single request mu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLogEvents"),
            headers=[
                param[XAmzTargetPutLogEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_log_events_error_mapper,
            request_options=request_options,
        )

    async def put_log_group_deletion_protection(
        self,
        x_amz_target: XAmzTargetPutLogGroupDeletionProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutLogGroupDeletionProtectionErrorBody]:
        """Enables or disables deletion protection for the specified log group. When enabled on a log group, deletion
        protection blocks all deletion operations until it is explicitly disabled. For information about the parameters
        that are common to all actions, see Common Parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLogGroupDeletionProtection"),
            headers=[
                param[XAmzTargetPutLogGroupDeletionProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_log_group_deletion_protection_error_mapper,
            request_options=request_options,
        )

    async def put_retention_policy(
        self,
        x_amz_target: XAmzTargetPutRetentionPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRetentionPolicyErrorBody]:
        """Sets the retention of the specified log group. With a retention policy, you can configure the number of days
        for which to retain log events in the specified log group. Account-level retention policies created with
        PutAccountPolicy override the retention that you set with PutRetentionPolicy. If an account-level retention
        policy applies to the log group, this operation succeeds and CloudWatch Logs saves the retention period that you
        specify, but the retention period from the account-level policy continues to determine when log events in the
        log group expire. DescribeLogGroups returns the retention period from the policy in retentionInDays and the name
        of the policy in retentionPolicyName. The retention period that you set with this operation takes effect if the
        account-level policy no longer applies to the log group. CloudWatch Logs doesn't immediately delete log events
        when they reach their retention setting. It typically takes up to 72 hours after that before log events are
        deleted, but in rare situations might take longer. To illustrate, imagine that you change a log group to have a
        longer retention setting when it contains log events that are past the expiration date, but haven't

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRetentionPolicy"),
            headers=[
                param[XAmzTargetPutRetentionPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_retention_policy_error_mapper,
            request_options=request_options,
        )

    async def put_rum_events2(
        self,
        id_: str,
        *,
        body: AppmonitorsRequest | AppmonitorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutRumEvents2ErrorBody]:
        """Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code
        snippet that RUM generates for you to add to your application includes PutRumEvents operations to send this data
        to RUM. Each PutRumEvents operation can send a batch of events from one user session.

        Args:
            id_: The ID of the app monitor that is sending this data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitors/{Id}/"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorsRequest | AppmonitorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_rum_events2_error_mapper,
            request_options=request_options,
        )

    async def put_sink_policy(
        self,
        *,
        body: PutSinkPolicyRequest | PutSinkPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutSinkPolicyOutput, PutSinkPolicyErrorBody]:
        """Creates or updates the resource policy that grants permissions to source accounts to link to the monitoring
        account sink. When you create a sink policy, you can grant permissions to all accounts in an organization or to
        individual accounts. You can also use a sink policy to limit the types of data that is shared. The six types of
        services with their respective resource types that you can allow or deny are: Metrics - Specify with
        AWS::CloudWatch::Metric Log groups - Specify with AWS::Logs::LogGroup Traces - Specify with AWS::XRay::Trace
        Application Insights - Applications - Specify with AWS::ApplicationInsights::Application Internet Monitor -
        Specify with AWS::InternetMonitor::Monitor Application Signals - Specify with AWS::ApplicationSignals::Service
        and AWS::ApplicationSignals::ServiceLevelObjective See the examples in this section to see how to specify
        permitted source accounts and data types.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/PutSinkPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutSinkPolicyRequest | PutSinkPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutSinkPolicyOutput],
            error_mapper=put_sink_policy_error_mapper,
            request_options=request_options,
        )

    async def put_storage_tier_policy(
        self,
        x_amz_target: XAmzTargetPutStorageTierPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutStorageTierPolicyErrorBody]:
        """Sets the storage tier policy for the account. When you set the storage tier to INTELLIGENT_TIERING, the
        service automatically moves log data to the most cost-effective storage tier based on access frequency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutStorageTierPolicy"),
            headers=[
                param[XAmzTargetPutStorageTierPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_storage_tier_policy_error_mapper,
            request_options=request_options,
        )

    async def report_instrumentation_configuration_status(
        self,
        *,
        body: (
            ReportInstrumentationConfigurationStatusRequest | ReportInstrumentationConfigurationStatusRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReportInstrumentationConfigurationStatusResponse, ReportInstrumentationConfigurationStatusErrorBody]:
        """Reports the status of one or more instrumentation configurations from SDK instances. Use this to record when
        configurations become ready, hit errors, become active, or are disabled by limits. Report READY, ERROR, and
        DISABLED when the status changes. Report ACTIVE periodically (for example, every minute) while instrumentation
        is running.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/report-instrumentation-configuration-status"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ReportInstrumentationConfigurationStatusRequest
                    | ReportInstrumentationConfigurationStatusRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ReportInstrumentationConfigurationStatusResponse],
            error_mapper=report_instrumentation_configuration_status_error_mapper,
            request_options=request_options,
        )

    async def start_canary(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartCanaryErrorBody]:
        """Use this operation to run a canary that has already been created. The frequency of the canary runs is
        determined by the value of the canary's Schedule. To see a canary's schedule, use GetCanary.

        Args:
            name: The name of the canary that you want to run. To find canary names, use DescribeCanaries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canary/{Name}/start"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_canary_error_mapper,
            request_options=request_options,
        )

    async def start_canary_dry_run(
        self,
        name: str,
        *,
        body: CanaryDryRunStartRequest | CanaryDryRunStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartCanaryDryRunResponse, StartCanaryDryRunErrorBody]:
        """Use this operation to start a dry run for a canary that has already been created

        Args:
            name: The name of the canary that you want to dry run. To find canary names, use DescribeCanaries.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canary/{Name}/dry-run/start"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanaryDryRunStartRequest | CanaryDryRunStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartCanaryDryRunResponse],
            error_mapper=start_canary_dry_run_error_mapper,
            request_options=request_options,
        )

    async def start_discovery(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartDiscoveryErrorBody]:
        """Enables this Amazon Web Services account to be able to use CloudWatch Application Signals by creating the
        AWSServiceRoleForCloudWatchApplicationSignals service-linked role. This service- linked role has the following
        permissions: xray:GetServiceGraph logs:StartQuery logs:GetQueryResults cloudwatch:GetMetricData
        cloudwatch:ListMetrics tag:GetResources autoscaling:DescribeAutoScalingGroups A service-linked CloudTrail event
        channel is created to process CloudTrail events and return change event information. This includes last
        deployment time, userName, eventName, and other event metadata. After completing this step, you still need to
        instrument your Java and Python applications to send data to Application Signals. For more information, see
        Enabling Application Signals.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/start-discovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_discovery_error_mapper,
            request_options=request_options,
        )

    async def start_live_tail(
        self, x_amz_target: XAmzTargetStartLiveTailOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartLiveTailErrorBody]:
        """Starts a Live Tail streaming session for one or more log groups. A Live Tail session returns a stream of log
        events that have been recently ingested in the log groups. For more information, see Use Live Tail to view logs
        in near real time. The response to this operation is a response stream, over which the server sends live log
        events and the client receives them. The following objects are sent over the stream: A single
        LiveTailSessionStart object is sent at the start of the session. Every second, a LiveTailSessionUpdate object is
        sent. Each of these objects contains an array of the actual log events. If no new log events were ingested in
        the past second, the LiveTailSessionUpdate object will contain an empty array. The array of log events contained
        in a LiveTailSessionUpdate can include as many as 500 log events. If the number of log events matching the
        request exceeds 500 per second, the log events are sampled down to 500 log events to be included in each
        LiveTailSessionUpdate object. If your client consumes the log events slower than the server produces them,
        CloudWatch Logs buffers up to 10 LiveTailSessionUpdate events or 5000 log events, after which it starts dropping
        the olde

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartLiveTail"),
            headers=[
                param[XAmzTargetStartLiveTailOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_live_tail_error_mapper,
            request_options=request_options,
        )

    async def start_query(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartQueryErrorBody]:
        """Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log
        groups or data sources and time range to query and the query string to use. You can query up to 10 data sources
        in a single query. For more information, see CloudWatch Logs Insights Query Syntax. After you run a query using
        StartQuery, the query results are stored by CloudWatch Logs. You can use GetQueryResults to retrieve the results
        of a query, using the queryId that StartQuery returns. Interactive queries started with StartQuery share
        concurrency limits with automated scheduled query executions. Both types of queries count toward the same
        regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent
        slots for interactive queries. To specify the log groups to query, a StartQuery operation must include one of
        the following: Either exactly one of the following parameters: logGroupName, logGroupNames, or
        logGroupIdentifiers Or the queryString must include a SOURCE command to select log groups for the query. The
        SOURCE command can select log groups based on log group name prefix, account ID, and log class, or select data
        sources us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartQuery"),
            headers=[
                param[XAmzTargetStartQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_query_error_mapper,
            request_options=request_options,
        )

    async def start_query_amazon_cloud_watch_operations_api(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartQueryOutput, StartQueryAmazonCloudWatchOperationsApiErrorBody]:
        """Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query
        interface. Specify a time period for the data that you want returned by using StartTime and EndTime. You filter
        the query results to return by providing parameters that you specify with FilterParameters. For more information
        about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query
        interface in the Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries"
            ),
            path_params=[param[str]("MonitorName", monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartQueryOutput],
            error_mapper=start_query_amazon_cloud_watch_operations_api_error_mapper,
            request_options=request_options,
        )

    async def stop_canary(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopCanaryErrorBody]:
        """Stops the canary to prevent all future runs. If the canary is currently running,the run that is in progress
        completes on its own, publishes metrics, and uploads artifacts, but it is not recorded in Synthetics as a
        completed run. You can use StartCanary to start it running again with the canary’s current schedule at any point
        in the future.

        Args:
            name: The name of the canary that you want to stop. To find the names of your canaries, use ListCanaries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canary/{Name}/stop"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_canary_error_mapper,
            request_options=request_options,
        )

    async def stop_query(
        self, x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopQueryErrorBody]:
        """Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation
        returns an error indicating that the specified query is not running. This operation can be used to cancel both
        interactive queries and individual scheduled query executions. When used with scheduled queries, StopQuery
        cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopQuery"),
            headers=[
                param[XAmzTargetStopQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_query_error_mapper,
            request_options=request_options,
        )

    async def stop_query_amazon_cloud_watch_operations_api(
        self, monitor_name: str, query_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopQueryAmazonCloudWatchOperationsApiErrorBody]:
        """Stop a query that is progress for a specific monitor.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to stop. A QueryId is an internally-generated identifier for a
                specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries/{QueryId}"
            ),
            path_params=[param[str]("MonitorName", monitor_name), param[str]("QueryId", query_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_query_amazon_cloud_watch_operations_api_error_mapper,
            request_options=request_options,
        )

    async def update_anomaly(
        self, x_amz_target: XAmzTargetUpdateAnomalyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateAnomalyErrorBody]:
        """Use this operation to suppress anomaly detection for a specified anomaly or pattern. If you suppress an
        anomaly, CloudWatch Logs won't report new occurrences of that anomaly and won't update that anomaly with new
        data. If you suppress a pattern, CloudWatch Logs won't report any anomalies related to that pattern. You must
        specify either anomalyId or patternId, but you can't specify both parameters in the same operation. If you have
        previously used this operation to suppress detection of a pattern or anomaly, you can use it again to cause
        CloudWatch Logs to end the suppression. To do this, use this operation and specify the anomaly or pattern to
        stop suppressing, and omit the suppressionType and suppressionPeriod parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAnomaly"),
            headers=[
                param[XAmzTargetUpdateAnomalyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_anomaly_error_mapper,
            request_options=request_options,
        )

    async def update_component_configuration(
        self,
        x_amz_target: XAmzTargetUpdateComponentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateComponentConfigurationErrorBody]:
        """Updates the monitoring configurations for the component. The configuration input parameter is an escaped JSON
        of the configuration and should match the schema of what is returned by
        DescribeComponentConfigurationRecommendation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateComponentConfiguration"),
            headers=[
                param[XAmzTargetUpdateComponentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_component_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_delivery_configuration(
        self,
        x_amz_target: XAmzTargetUpdateDeliveryConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDeliveryConfigurationErrorBody]:
        """Use this operation to update the configuration of a delivery to change either the S3 path pattern or the
        format of the delivered logs. You can't use this operation to change the source or destination of the delivery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDeliveryConfiguration"),
            headers=[
                param[XAmzTargetUpdateDeliveryConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_delivery_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_link(
        self,
        *,
        body: UpdateLinkRequest | UpdateLinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateLinkOutput, UpdateLinkErrorBody]:
        """Use this operation to change what types of data are shared from a source account to its linked monitoring
        account sink. You can't change the sink or change the monitoring account with this operation. When you update a
        link, you can optionally specify filters that specify which metric namespaces and which log groups are shared
        from the source account to the monitoring account. To update the list of tags associated with the sink, use
        TagResource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/UpdateLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateLinkRequest | UpdateLinkRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateLinkOutput],
            error_mapper=update_link_error_mapper,
            request_options=request_options,
        )
