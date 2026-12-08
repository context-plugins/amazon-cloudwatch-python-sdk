from .add_workload_error import AddWorkloadErrorBody, add_workload_error_mapper
from .associate_dataset_kms_key_error import AssociateDatasetKmsKeyErrorBody, associate_dataset_kms_key_error_mapper
from .associate_kms_key_error import AssociateKmsKeyErrorBody, associate_kms_key_error_mapper
from .associate_resource_error import AssociateResourceErrorBody, associate_resource_error_mapper
from .associate_source_to_s3_table_integration_error import (
    AssociateSourceToS3TableIntegrationErrorBody,
    associate_source_to_s3_table_integration_error_mapper,
)
from .batch_create_rum_metric_definitions_error import (
    BatchCreateRumMetricDefinitionsErrorBody,
    batch_create_rum_metric_definitions_error_mapper,
)
from .batch_delete_instrumentation_configurations_error import (
    BatchDeleteInstrumentationConfigurationsErrorBody,
    batch_delete_instrumentation_configurations_error_mapper,
)
from .batch_delete_rum_metric_definitions_error import (
    BatchDeleteRumMetricDefinitionsErrorBody,
    batch_delete_rum_metric_definitions_error_mapper,
)
from .batch_get_rum_metric_definitions_error import (
    BatchGetRumMetricDefinitionsErrorBody,
    batch_get_rum_metric_definitions_error_mapper,
)
from .batch_get_service_level_objective_budget_report_error import (
    BatchGetServiceLevelObjectiveBudgetReportErrorBody,
    batch_get_service_level_objective_budget_report_error_mapper,
)
from .batch_update_exclusion_windows_error import (
    BatchUpdateExclusionWindowsErrorBody,
    batch_update_exclusion_windows_error_mapper,
)
from .cancel_export_task_error import CancelExportTaskErrorBody, cancel_export_task_error_mapper
from .cancel_import_task_error import CancelImportTaskErrorBody, cancel_import_task_error_mapper
from .create_app_monitor_error import CreateAppMonitorErrorBody, create_app_monitor_error_mapper
from .create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from .create_canary_error import CreateCanaryErrorBody, create_canary_error_mapper
from .create_component_error import CreateComponentErrorBody, create_component_error_mapper
from .create_delivery_error import CreateDeliveryErrorBody, create_delivery_error_mapper
from .create_export_task_error import CreateExportTaskErrorBody, create_export_task_error_mapper
from .create_group_error import CreateGroupErrorBody, create_group_error_mapper
from .create_import_task_error import CreateImportTaskErrorBody, create_import_task_error_mapper
from .create_instrumentation_configuration_error import (
    CreateInstrumentationConfigurationErrorBody,
    create_instrumentation_configuration_error_mapper,
)
from .create_link_error import CreateLinkErrorBody, create_link_error_mapper
from .create_log_anomaly_detector_error import (
    CreateLogAnomalyDetectorErrorBody,
    create_log_anomaly_detector_error_mapper,
)
from .create_log_group_error import CreateLogGroupErrorBody, create_log_group_error_mapper
from .create_log_pattern_error import CreateLogPatternErrorBody, create_log_pattern_error_mapper
from .create_log_stream_error import CreateLogStreamErrorBody, create_log_stream_error_mapper
from .create_lookup_table_error import CreateLookupTableErrorBody, create_lookup_table_error_mapper
from .create_monitor_error import CreateMonitorErrorBody, create_monitor_error_mapper
from .create_resource_metrics_configuration_error import (
    CreateResourceMetricsConfigurationErrorBody,
    create_resource_metrics_configuration_error_mapper,
)
from .create_scheduled_query_error import CreateScheduledQueryErrorBody, create_scheduled_query_error_mapper
from .create_service_level_objective_error import (
    CreateServiceLevelObjectiveErrorBody,
    create_service_level_objective_error_mapper,
)
from .create_sink_error import CreateSinkErrorBody, create_sink_error_mapper
from .delete_account_policy_error import DeleteAccountPolicyErrorBody, delete_account_policy_error_mapper
from .delete_alarms_error import DeleteAlarmsErrorBody, delete_alarms_error_mapper
from .delete_anomaly_detector_error import DeleteAnomalyDetectorErrorBody, delete_anomaly_detector_error_mapper
from .delete_app_monitor_error import DeleteAppMonitorErrorBody, delete_app_monitor_error_mapper
from .delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from .delete_canary_error import DeleteCanaryErrorBody, delete_canary_error_mapper
from .delete_component_error import DeleteComponentErrorBody, delete_component_error_mapper
from .delete_dashboards_error import DeleteDashboardsErrorBody, delete_dashboards_error_mapper
from .delete_data_protection_policy_error import (
    DeleteDataProtectionPolicyErrorBody,
    delete_data_protection_policy_error_mapper,
)
from .delete_delivery_destination_error import (
    DeleteDeliveryDestinationErrorBody,
    delete_delivery_destination_error_mapper,
)
from .delete_delivery_destination_policy_error import (
    DeleteDeliveryDestinationPolicyErrorBody,
    delete_delivery_destination_policy_error_mapper,
)
from .delete_delivery_error import DeleteDeliveryErrorBody, delete_delivery_error_mapper
from .delete_delivery_source_error import DeleteDeliverySourceErrorBody, delete_delivery_source_error_mapper
from .delete_destination_error import DeleteDestinationErrorBody, delete_destination_error_mapper
from .delete_group_error import DeleteGroupErrorBody, delete_group_error_mapper
from .delete_grouping_configuration_error import (
    DeleteGroupingConfigurationErrorBody,
    delete_grouping_configuration_error_mapper,
)
from .delete_index_policy_error import DeleteIndexPolicyErrorBody, delete_index_policy_error_mapper
from .delete_insight_rules_error import DeleteInsightRulesErrorBody, delete_insight_rules_error_mapper
from .delete_instrumentation_configuration_error import (
    DeleteInstrumentationConfigurationErrorBody,
    delete_instrumentation_configuration_error_mapper,
)
from .delete_integration_error import DeleteIntegrationErrorBody, delete_integration_error_mapper
from .delete_link_error import DeleteLinkErrorBody, delete_link_error_mapper
from .delete_log_anomaly_detector_error import (
    DeleteLogAnomalyDetectorErrorBody,
    delete_log_anomaly_detector_error_mapper,
)
from .delete_log_group_error import DeleteLogGroupErrorBody, delete_log_group_error_mapper
from .delete_log_pattern_error import DeleteLogPatternErrorBody, delete_log_pattern_error_mapper
from .delete_log_stream_error import DeleteLogStreamErrorBody, delete_log_stream_error_mapper
from .delete_lookup_table_error import DeleteLookupTableErrorBody, delete_lookup_table_error_mapper
from .delete_metric_filter_error import DeleteMetricFilterErrorBody, delete_metric_filter_error_mapper
from .delete_metric_stream_error import DeleteMetricStreamErrorBody, delete_metric_stream_error_mapper
from .delete_monitor_error import DeleteMonitorErrorBody, delete_monitor_error_mapper
from .delete_query_definition_error import DeleteQueryDefinitionErrorBody, delete_query_definition_error_mapper
from .delete_resource_metrics_configuration_error import (
    DeleteResourceMetricsConfigurationErrorBody,
    delete_resource_metrics_configuration_error_mapper,
)
from .delete_resource_policy2_error import DeleteResourcePolicy2ErrorBody, delete_resource_policy2_error_mapper
from .delete_resource_policy_error import DeleteResourcePolicyErrorBody, delete_resource_policy_error_mapper
from .delete_retention_policy_error import DeleteRetentionPolicyErrorBody, delete_retention_policy_error_mapper
from .delete_rum_metrics_destination_error import (
    DeleteRumMetricsDestinationErrorBody,
    delete_rum_metrics_destination_error_mapper,
)
from .delete_scheduled_query_error import DeleteScheduledQueryErrorBody, delete_scheduled_query_error_mapper
from .delete_service_level_objective_error import (
    DeleteServiceLevelObjectiveErrorBody,
    delete_service_level_objective_error_mapper,
)
from .delete_sink_error import DeleteSinkErrorBody, delete_sink_error_mapper
from .delete_subscription_filter_error import DeleteSubscriptionFilterErrorBody, delete_subscription_filter_error_mapper
from .delete_syslog_configuration_error import (
    DeleteSyslogConfigurationErrorBody,
    delete_syslog_configuration_error_mapper,
)
from .delete_transformer_error import DeleteTransformerErrorBody, delete_transformer_error_mapper
from .describe_account_policies_error import DescribeAccountPoliciesErrorBody, describe_account_policies_error_mapper
from .describe_alarm_contributors_error import (
    DescribeAlarmContributorsErrorBody,
    describe_alarm_contributors_error_mapper,
)
from .describe_alarm_history_error import DescribeAlarmHistoryErrorBody, describe_alarm_history_error_mapper
from .describe_alarms_error import DescribeAlarmsErrorBody, describe_alarms_error_mapper
from .describe_anomaly_detectors_error import DescribeAnomalyDetectorsErrorBody, describe_anomaly_detectors_error_mapper
from .describe_application_error import DescribeApplicationErrorBody, describe_application_error_mapper
from .describe_canaries2_error import DescribeCanaries2ErrorBody, describe_canaries2_error_mapper
from .describe_canaries_error import DescribeCanariesErrorBody, describe_canaries_error_mapper
from .describe_canaries_last_run2_error import (
    DescribeCanariesLastRun2ErrorBody,
    describe_canaries_last_run2_error_mapper,
)
from .describe_canaries_last_run_error import DescribeCanariesLastRunErrorBody, describe_canaries_last_run_error_mapper
from .describe_component_configuration_error import (
    DescribeComponentConfigurationErrorBody,
    describe_component_configuration_error_mapper,
)
from .describe_component_configuration_recommendation_error import (
    DescribeComponentConfigurationRecommendationErrorBody,
    describe_component_configuration_recommendation_error_mapper,
)
from .describe_component_error import DescribeComponentErrorBody, describe_component_error_mapper
from .describe_configuration_templates_error import (
    DescribeConfigurationTemplatesErrorBody,
    describe_configuration_templates_error_mapper,
)
from .describe_deliveries_error import DescribeDeliveriesErrorBody, describe_deliveries_error_mapper
from .describe_delivery_destinations_error import (
    DescribeDeliveryDestinationsErrorBody,
    describe_delivery_destinations_error_mapper,
)
from .describe_delivery_sources_error import DescribeDeliverySourcesErrorBody, describe_delivery_sources_error_mapper
from .describe_destinations_error import DescribeDestinationsErrorBody, describe_destinations_error_mapper
from .describe_export_tasks_error import DescribeExportTasksErrorBody, describe_export_tasks_error_mapper
from .describe_field_indexes_error import DescribeFieldIndexesErrorBody, describe_field_indexes_error_mapper
from .describe_import_task_batches_error import (
    DescribeImportTaskBatchesErrorBody,
    describe_import_task_batches_error_mapper,
)
from .describe_import_tasks_error import DescribeImportTasksErrorBody, describe_import_tasks_error_mapper
from .describe_index_policies_error import DescribeIndexPoliciesErrorBody, describe_index_policies_error_mapper
from .describe_insight_rules_error import DescribeInsightRulesErrorBody, describe_insight_rules_error_mapper
from .describe_log_groups_error import DescribeLogGroupsErrorBody, describe_log_groups_error_mapper
from .describe_log_pattern_error import DescribeLogPatternErrorBody, describe_log_pattern_error_mapper
from .describe_log_streams_error import DescribeLogStreamsErrorBody, describe_log_streams_error_mapper
from .describe_lookup_tables_error import DescribeLookupTablesErrorBody, describe_lookup_tables_error_mapper
from .describe_metric_filters_error import DescribeMetricFiltersErrorBody, describe_metric_filters_error_mapper
from .describe_observation_error import DescribeObservationErrorBody, describe_observation_error_mapper
from .describe_problem_error import DescribeProblemErrorBody, describe_problem_error_mapper
from .describe_problem_observations_error import (
    DescribeProblemObservationsErrorBody,
    describe_problem_observations_error_mapper,
)
from .describe_queries_error import DescribeQueriesErrorBody, describe_queries_error_mapper
from .describe_query_definitions_error import DescribeQueryDefinitionsErrorBody, describe_query_definitions_error_mapper
from .describe_resource_policies_error import DescribeResourcePoliciesErrorBody, describe_resource_policies_error_mapper
from .describe_runtime_versions_error import DescribeRuntimeVersionsErrorBody, describe_runtime_versions_error_mapper
from .describe_subscription_filters_error import (
    DescribeSubscriptionFiltersErrorBody,
    describe_subscription_filters_error_mapper,
)
from .describe_workload_error import DescribeWorkloadErrorBody, describe_workload_error_mapper
from .disable_insight_rules_error import DisableInsightRulesErrorBody, disable_insight_rules_error_mapper
from .disassociate_dataset_kms_key_error import (
    DisassociateDatasetKmsKeyErrorBody,
    disassociate_dataset_kms_key_error_mapper,
)
from .disassociate_kms_key_error import DisassociateKmsKeyErrorBody, disassociate_kms_key_error_mapper
from .disassociate_resource_error import DisassociateResourceErrorBody, disassociate_resource_error_mapper
from .disassociate_source_from_s3_table_integration_error import (
    DisassociateSourceFromS3TableIntegrationErrorBody,
    disassociate_source_from_s3_table_integration_error_mapper,
)
from .enable_insight_rules_error import EnableInsightRulesErrorBody, enable_insight_rules_error_mapper
from .filter_log_events_error import FilterLogEventsErrorBody, filter_log_events_error_mapper
from .get_alarm_mute_rule_error import GetAlarmMuteRuleErrorBody, get_alarm_mute_rule_error_mapper
from .get_app_monitor_data_error import GetAppMonitorDataErrorBody, get_app_monitor_data_error_mapper
from .get_app_monitor_error import GetAppMonitorErrorBody, get_app_monitor_error_mapper
from .get_canary_error import GetCanaryErrorBody, get_canary_error_mapper
from .get_canary_runs_error import GetCanaryRunsErrorBody, get_canary_runs_error_mapper
from .get_dashboard_error import GetDashboardErrorBody, get_dashboard_error_mapper
from .get_data_protection_policy_error import GetDataProtectionPolicyErrorBody, get_data_protection_policy_error_mapper
from .get_dataset_error import GetDatasetErrorBody, get_dataset_error_mapper
from .get_delivery_destination_error import GetDeliveryDestinationErrorBody, get_delivery_destination_error_mapper
from .get_delivery_destination_policy_error import (
    GetDeliveryDestinationPolicyErrorBody,
    get_delivery_destination_policy_error_mapper,
)
from .get_delivery_error import GetDeliveryErrorBody, get_delivery_error_mapper
from .get_delivery_source_error import GetDeliverySourceErrorBody, get_delivery_source_error_mapper
from .get_group_error import GetGroupErrorBody, get_group_error_mapper
from .get_health_event_error import GetHealthEventErrorBody, get_health_event_error_mapper
from .get_insight_rule_report_error import GetInsightRuleReportErrorBody, get_insight_rule_report_error_mapper
from .get_instrumentation_configuration_error import (
    GetInstrumentationConfigurationErrorBody,
    get_instrumentation_configuration_error_mapper,
)
from .get_instrumentation_configuration_status_error import (
    GetInstrumentationConfigurationStatusErrorBody,
    get_instrumentation_configuration_status_error_mapper,
)
from .get_integration_error import GetIntegrationErrorBody, get_integration_error_mapper
from .get_internet_event_error import GetInternetEventErrorBody, get_internet_event_error_mapper
from .get_link_error import GetLinkErrorBody, get_link_error_mapper
from .get_log_anomaly_detector_error import GetLogAnomalyDetectorErrorBody, get_log_anomaly_detector_error_mapper
from .get_log_events_error import GetLogEventsErrorBody, get_log_events_error_mapper
from .get_log_fields_error import GetLogFieldsErrorBody, get_log_fields_error_mapper
from .get_log_group_fields_error import GetLogGroupFieldsErrorBody, get_log_group_fields_error_mapper
from .get_log_object_error import GetLogObjectErrorBody, get_log_object_error_mapper
from .get_log_record_error import GetLogRecordErrorBody, get_log_record_error_mapper
from .get_lookup_table_error import GetLookupTableErrorBody, get_lookup_table_error_mapper
from .get_metric_data2_error import GetMetricData2ErrorBody, get_metric_data2_error_mapper
from .get_metric_data_error import GetMetricDataErrorBody, get_metric_data_error_mapper
from .get_metric_statistics2_error import GetMetricStatistics2ErrorBody, get_metric_statistics2_error_mapper
from .get_metric_statistics_error import GetMetricStatisticsErrorBody, get_metric_statistics_error_mapper
from .get_metric_stream_error import GetMetricStreamErrorBody, get_metric_stream_error_mapper
from .get_monitor_error import GetMonitorErrorBody, get_monitor_error_mapper
from .get_query_results_amazon_cloud_watch_operations_api_error import (
    GetQueryResultsAmazonCloudWatchOperationsApiErrorBody,
    get_query_results_amazon_cloud_watch_operations_api_error_mapper,
)
from .get_query_results_error import GetQueryResultsErrorBody, get_query_results_error_mapper
from .get_query_status_error import GetQueryStatusErrorBody, get_query_status_error_mapper
from .get_resource_metrics_configuration_error import (
    GetResourceMetricsConfigurationErrorBody,
    get_resource_metrics_configuration_error_mapper,
)
from .get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from .get_scheduled_query_error import GetScheduledQueryErrorBody, get_scheduled_query_error_mapper
from .get_scheduled_query_history_error import (
    GetScheduledQueryHistoryErrorBody,
    get_scheduled_query_history_error_mapper,
)
from .get_service_error import GetServiceErrorBody, get_service_error_mapper
from .get_service_level_objective_error import (
    GetServiceLevelObjectiveErrorBody,
    get_service_level_objective_error_mapper,
)
from .get_sink_error import GetSinkErrorBody, get_sink_error_mapper
from .get_sink_policy_error import GetSinkPolicyErrorBody, get_sink_policy_error_mapper
from .get_storage_tier_policy_error import GetStorageTierPolicyErrorBody, get_storage_tier_policy_error_mapper
from .get_transformer_error import GetTransformerErrorBody, get_transformer_error_mapper
from .list_aggregate_log_group_summaries_error import (
    ListAggregateLogGroupSummariesErrorBody,
    list_aggregate_log_group_summaries_error_mapper,
)
from .list_alarm_mute_rules_error import ListAlarmMuteRulesErrorBody, list_alarm_mute_rules_error_mapper
from .list_anomalies_error import ListAnomaliesErrorBody, list_anomalies_error_mapper
from .list_app_monitors2_error import ListAppMonitors2ErrorBody, list_app_monitors2_error_mapper
from .list_app_monitors_error import ListAppMonitorsErrorBody, list_app_monitors_error_mapper
from .list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from .list_associated_groups2_error import ListAssociatedGroups2ErrorBody, list_associated_groups2_error_mapper
from .list_associated_groups_error import ListAssociatedGroupsErrorBody, list_associated_groups_error_mapper
from .list_attached_links_error import ListAttachedLinksErrorBody, list_attached_links_error_mapper
from .list_audit_findings_error import ListAuditFindingsErrorBody, list_audit_findings_error_mapper
from .list_components_error import ListComponentsErrorBody, list_components_error_mapper
from .list_configuration_history_error import ListConfigurationHistoryErrorBody, list_configuration_history_error_mapper
from .list_dashboards_error import ListDashboardsErrorBody, list_dashboards_error_mapper
from .list_entity_events_error import ListEntityEventsErrorBody, list_entity_events_error_mapper
from .list_group_resources_error import ListGroupResourcesErrorBody, list_group_resources_error_mapper
from .list_grouping_attribute_definitions_error import (
    ListGroupingAttributeDefinitionsErrorBody,
    list_grouping_attribute_definitions_error_mapper,
)
from .list_groups2_error import ListGroups2ErrorBody, list_groups2_error_mapper
from .list_groups_error import ListGroupsErrorBody, list_groups_error_mapper
from .list_health_events_error import ListHealthEventsErrorBody, list_health_events_error_mapper
from .list_instrumentation_configurations_error import (
    ListInstrumentationConfigurationsErrorBody,
    list_instrumentation_configurations_error_mapper,
)
from .list_integrations_error import ListIntegrationsErrorBody, list_integrations_error_mapper
from .list_internet_events_error import ListInternetEventsErrorBody, list_internet_events_error_mapper
from .list_links_error import ListLinksErrorBody, list_links_error_mapper
from .list_log_anomaly_detectors_error import ListLogAnomalyDetectorsErrorBody, list_log_anomaly_detectors_error_mapper
from .list_log_groups_error import ListLogGroupsErrorBody, list_log_groups_error_mapper
from .list_log_groups_for_query_error import ListLogGroupsForQueryErrorBody, list_log_groups_for_query_error_mapper
from .list_log_pattern_sets_error import ListLogPatternSetsErrorBody, list_log_pattern_sets_error_mapper
from .list_log_patterns_error import ListLogPatternsErrorBody, list_log_patterns_error_mapper
from .list_managed_insight_rules_error import ListManagedInsightRulesErrorBody, list_managed_insight_rules_error_mapper
from .list_metric_streams_error import ListMetricStreamsErrorBody, list_metric_streams_error_mapper
from .list_metrics_error import ListMetricsErrorBody, list_metrics_error_mapper
from .list_monitors_error import ListMonitorsErrorBody, list_monitors_error_mapper
from .list_problems_error import ListProblemsErrorBody, list_problems_error_mapper
from .list_rum_metrics_destinations_error import (
    ListRumMetricsDestinationsErrorBody,
    list_rum_metrics_destinations_error_mapper,
)
from .list_scheduled_queries_error import ListScheduledQueriesErrorBody, list_scheduled_queries_error_mapper
from .list_service_dependencies_error import ListServiceDependenciesErrorBody, list_service_dependencies_error_mapper
from .list_service_dependents_error import ListServiceDependentsErrorBody, list_service_dependents_error_mapper
from .list_service_level_objective_exclusion_windows_error import (
    ListServiceLevelObjectiveExclusionWindowsErrorBody,
    list_service_level_objective_exclusion_windows_error_mapper,
)
from .list_service_level_objectives2_error import (
    ListServiceLevelObjectives2ErrorBody,
    list_service_level_objectives2_error_mapper,
)
from .list_service_level_objectives_error import (
    ListServiceLevelObjectivesErrorBody,
    list_service_level_objectives_error_mapper,
)
from .list_service_operations_error import ListServiceOperationsErrorBody, list_service_operations_error_mapper
from .list_service_states_error import ListServiceStatesErrorBody, list_service_states_error_mapper
from .list_services_error import ListServicesErrorBody, list_services_error_mapper
from .list_sinks_error import ListSinksErrorBody, list_sinks_error_mapper
from .list_sources_for_s3_table_integration_error import (
    ListSourcesForS3TableIntegrationErrorBody,
    list_sources_for_s3_table_integration_error_mapper,
)
from .list_syslog_configurations_error import ListSyslogConfigurationsErrorBody, list_syslog_configurations_error_mapper
from .list_tags_for_resource1_error import ListTagsForResource1ErrorBody, list_tags_for_resource1_error_mapper
from .list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error import (
    ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody,
    list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
)
from .list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from .list_tags_log_group_error import ListTagsLogGroupErrorBody, list_tags_log_group_error_mapper
from .list_workloads_error import ListWorkloadsErrorBody, list_workloads_error_mapper
from .put_account_policy_error import PutAccountPolicyErrorBody, put_account_policy_error_mapper
from .put_alarm_mute_rule_error import PutAlarmMuteRuleErrorBody, put_alarm_mute_rule_error_mapper
from .put_anomaly_detector_error import PutAnomalyDetectorErrorBody, put_anomaly_detector_error_mapper
from .put_bearer_token_authentication_error import (
    PutBearerTokenAuthenticationErrorBody,
    put_bearer_token_authentication_error_mapper,
)
from .put_composite_alarm_error import PutCompositeAlarmErrorBody, put_composite_alarm_error_mapper
from .put_dashboard_error import PutDashboardErrorBody, put_dashboard_error_mapper
from .put_data_protection_policy_error import PutDataProtectionPolicyErrorBody, put_data_protection_policy_error_mapper
from .put_delivery_destination_error import PutDeliveryDestinationErrorBody, put_delivery_destination_error_mapper
from .put_delivery_destination_policy_error import (
    PutDeliveryDestinationPolicyErrorBody,
    put_delivery_destination_policy_error_mapper,
)
from .put_delivery_source_error import PutDeliverySourceErrorBody, put_delivery_source_error_mapper
from .put_destination_error import PutDestinationErrorBody, put_destination_error_mapper
from .put_destination_policy_error import PutDestinationPolicyErrorBody, put_destination_policy_error_mapper
from .put_grouping_configuration_error import PutGroupingConfigurationErrorBody, put_grouping_configuration_error_mapper
from .put_index_policy_error import PutIndexPolicyErrorBody, put_index_policy_error_mapper
from .put_insight_rule_error import PutInsightRuleErrorBody, put_insight_rule_error_mapper
from .put_integration_error import PutIntegrationErrorBody, put_integration_error_mapper
from .put_log_alarm_error import PutLogAlarmErrorBody, put_log_alarm_error_mapper
from .put_log_events_error import PutLogEventsErrorBody, put_log_events_error_mapper
from .put_log_group_deletion_protection_error import (
    PutLogGroupDeletionProtectionErrorBody,
    put_log_group_deletion_protection_error_mapper,
)
from .put_managed_insight_rules_error import PutManagedInsightRulesErrorBody, put_managed_insight_rules_error_mapper
from .put_metric_alarm2_error import PutMetricAlarm2ErrorBody, put_metric_alarm2_error_mapper
from .put_metric_alarm_error import PutMetricAlarmErrorBody, put_metric_alarm_error_mapper
from .put_metric_data2_error import PutMetricData2ErrorBody, put_metric_data2_error_mapper
from .put_metric_data_error import PutMetricDataErrorBody, put_metric_data_error_mapper
from .put_metric_filter_error import PutMetricFilterErrorBody, put_metric_filter_error_mapper
from .put_metric_stream_error import PutMetricStreamErrorBody, put_metric_stream_error_mapper
from .put_query_definition_error import PutQueryDefinitionErrorBody, put_query_definition_error_mapper
from .put_resource_policy2_error import PutResourcePolicy2ErrorBody, put_resource_policy2_error_mapper
from .put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from .put_retention_policy_error import PutRetentionPolicyErrorBody, put_retention_policy_error_mapper
from .put_rum_events2_error import PutRumEvents2ErrorBody, put_rum_events2_error_mapper
from .put_rum_events_error import PutRumEventsErrorBody, put_rum_events_error_mapper
from .put_rum_metrics_destination_error import (
    PutRumMetricsDestinationErrorBody,
    put_rum_metrics_destination_error_mapper,
)
from .put_sink_policy_error import PutSinkPolicyErrorBody, put_sink_policy_error_mapper
from .put_storage_tier_policy_error import PutStorageTierPolicyErrorBody, put_storage_tier_policy_error_mapper
from .put_subscription_filter_error import PutSubscriptionFilterErrorBody, put_subscription_filter_error_mapper
from .put_syslog_configuration_error import PutSyslogConfigurationErrorBody, put_syslog_configuration_error_mapper
from .put_transformer_error import PutTransformerErrorBody, put_transformer_error_mapper
from .remove_workload_error import RemoveWorkloadErrorBody, remove_workload_error_mapper
from .report_instrumentation_configuration_status_error import (
    ReportInstrumentationConfigurationStatusErrorBody,
    report_instrumentation_configuration_status_error_mapper,
)
from .set_alarm_state_error import SetAlarmStateErrorBody, set_alarm_state_error_mapper
from .start_canary_dry_run_error import StartCanaryDryRunErrorBody, start_canary_dry_run_error_mapper
from .start_canary_error import StartCanaryErrorBody, start_canary_error_mapper
from .start_discovery_error import StartDiscoveryErrorBody, start_discovery_error_mapper
from .start_live_tail_error import StartLiveTailErrorBody, start_live_tail_error_mapper
from .start_metric_streams_error import StartMetricStreamsErrorBody, start_metric_streams_error_mapper
from .start_o_tel_enrichment_error import StartOTelEnrichmentErrorBody, start_o_tel_enrichment_error_mapper
from .start_query2_error import StartQuery2ErrorBody, start_query2_error_mapper
from .start_query_amazon_cloud_watch_operations_api_error import (
    StartQueryAmazonCloudWatchOperationsApiErrorBody,
    start_query_amazon_cloud_watch_operations_api_error_mapper,
)
from .start_query_amazon_cloud_watch_query_api_error import (
    StartQueryAmazonCloudWatchQueryApiErrorBody,
    start_query_amazon_cloud_watch_query_api_error_mapper,
)
from .start_query_error import StartQueryErrorBody, start_query_error_mapper
from .stop_canary_error import StopCanaryErrorBody, stop_canary_error_mapper
from .stop_metric_streams_error import StopMetricStreamsErrorBody, stop_metric_streams_error_mapper
from .stop_query2_error import StopQuery2ErrorBody, stop_query2_error_mapper
from .stop_query_amazon_cloud_watch_operations_api_error import (
    StopQueryAmazonCloudWatchOperationsApiErrorBody,
    stop_query_amazon_cloud_watch_operations_api_error_mapper,
)
from .stop_query_amazon_cloud_watch_query_api_error import (
    StopQueryAmazonCloudWatchQueryApiErrorBody,
    stop_query_amazon_cloud_watch_query_api_error_mapper,
)
from .stop_query_error import StopQueryErrorBody, stop_query_error_mapper
from .tag_log_group_error import TagLogGroupErrorBody, tag_log_group_error_mapper
from .tag_resource1_error import TagResource1ErrorBody, tag_resource1_error_mapper
from .tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error import (
    TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody,
    tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
)
from .tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error import (
    TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody,
    tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error_mapper,
)
from .tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from .test_metric_filter_error import TestMetricFilterErrorBody, test_metric_filter_error_mapper
from .test_transformer_error import TestTransformerErrorBody, test_transformer_error_mapper
from .untag_log_group_error import UntagLogGroupErrorBody, untag_log_group_error_mapper
from .untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error import (
    UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody,
    untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
)
from .untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error import (
    UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody,
    untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error_mapper,
)
from .untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from .update_anomaly_error import UpdateAnomalyErrorBody, update_anomaly_error_mapper
from .update_app_monitor_error import UpdateAppMonitorErrorBody, update_app_monitor_error_mapper
from .update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from .update_canary_error import UpdateCanaryErrorBody, update_canary_error_mapper
from .update_component_configuration_error import (
    UpdateComponentConfigurationErrorBody,
    update_component_configuration_error_mapper,
)
from .update_component_error import UpdateComponentErrorBody, update_component_error_mapper
from .update_delivery_configuration_error import (
    UpdateDeliveryConfigurationErrorBody,
    update_delivery_configuration_error_mapper,
)
from .update_link_error import UpdateLinkErrorBody, update_link_error_mapper
from .update_log_anomaly_detector_error import (
    UpdateLogAnomalyDetectorErrorBody,
    update_log_anomaly_detector_error_mapper,
)
from .update_log_pattern_error import UpdateLogPatternErrorBody, update_log_pattern_error_mapper
from .update_lookup_table_error import UpdateLookupTableErrorBody, update_lookup_table_error_mapper
from .update_monitor_error import UpdateMonitorErrorBody, update_monitor_error_mapper
from .update_o_tel_enrichment_error import UpdateOTelEnrichmentErrorBody, update_o_tel_enrichment_error_mapper
from .update_problem_error import UpdateProblemErrorBody, update_problem_error_mapper
from .update_resource_metrics_configuration_error import (
    UpdateResourceMetricsConfigurationErrorBody,
    update_resource_metrics_configuration_error_mapper,
)
from .update_rum_metric_definition_error import (
    UpdateRumMetricDefinitionErrorBody,
    update_rum_metric_definition_error_mapper,
)
from .update_scheduled_query_error import UpdateScheduledQueryErrorBody, update_scheduled_query_error_mapper
from .update_service_level_objective_error import (
    UpdateServiceLevelObjectiveErrorBody,
    update_service_level_objective_error_mapper,
)
from .update_workload_error import UpdateWorkloadErrorBody, update_workload_error_mapper

__all__ = [
    "AddWorkloadErrorBody",
    "AssociateDatasetKmsKeyErrorBody",
    "AssociateKmsKeyErrorBody",
    "AssociateResourceErrorBody",
    "AssociateSourceToS3TableIntegrationErrorBody",
    "BatchCreateRumMetricDefinitionsErrorBody",
    "BatchDeleteInstrumentationConfigurationsErrorBody",
    "BatchDeleteRumMetricDefinitionsErrorBody",
    "BatchGetRumMetricDefinitionsErrorBody",
    "BatchGetServiceLevelObjectiveBudgetReportErrorBody",
    "BatchUpdateExclusionWindowsErrorBody",
    "CancelExportTaskErrorBody",
    "CancelImportTaskErrorBody",
    "CreateAppMonitorErrorBody",
    "CreateApplicationErrorBody",
    "CreateCanaryErrorBody",
    "CreateComponentErrorBody",
    "CreateDeliveryErrorBody",
    "CreateExportTaskErrorBody",
    "CreateGroupErrorBody",
    "CreateImportTaskErrorBody",
    "CreateInstrumentationConfigurationErrorBody",
    "CreateLinkErrorBody",
    "CreateLogAnomalyDetectorErrorBody",
    "CreateLogGroupErrorBody",
    "CreateLogPatternErrorBody",
    "CreateLogStreamErrorBody",
    "CreateLookupTableErrorBody",
    "CreateMonitorErrorBody",
    "CreateResourceMetricsConfigurationErrorBody",
    "CreateScheduledQueryErrorBody",
    "CreateServiceLevelObjectiveErrorBody",
    "CreateSinkErrorBody",
    "DeleteAccountPolicyErrorBody",
    "DeleteAlarmsErrorBody",
    "DeleteAnomalyDetectorErrorBody",
    "DeleteAppMonitorErrorBody",
    "DeleteApplicationErrorBody",
    "DeleteCanaryErrorBody",
    "DeleteComponentErrorBody",
    "DeleteDashboardsErrorBody",
    "DeleteDataProtectionPolicyErrorBody",
    "DeleteDeliveryDestinationErrorBody",
    "DeleteDeliveryDestinationPolicyErrorBody",
    "DeleteDeliveryErrorBody",
    "DeleteDeliverySourceErrorBody",
    "DeleteDestinationErrorBody",
    "DeleteGroupErrorBody",
    "DeleteGroupingConfigurationErrorBody",
    "DeleteIndexPolicyErrorBody",
    "DeleteInsightRulesErrorBody",
    "DeleteInstrumentationConfigurationErrorBody",
    "DeleteIntegrationErrorBody",
    "DeleteLinkErrorBody",
    "DeleteLogAnomalyDetectorErrorBody",
    "DeleteLogGroupErrorBody",
    "DeleteLogPatternErrorBody",
    "DeleteLogStreamErrorBody",
    "DeleteLookupTableErrorBody",
    "DeleteMetricFilterErrorBody",
    "DeleteMetricStreamErrorBody",
    "DeleteMonitorErrorBody",
    "DeleteQueryDefinitionErrorBody",
    "DeleteResourceMetricsConfigurationErrorBody",
    "DeleteResourcePolicy2ErrorBody",
    "DeleteResourcePolicyErrorBody",
    "DeleteRetentionPolicyErrorBody",
    "DeleteRumMetricsDestinationErrorBody",
    "DeleteScheduledQueryErrorBody",
    "DeleteServiceLevelObjectiveErrorBody",
    "DeleteSinkErrorBody",
    "DeleteSubscriptionFilterErrorBody",
    "DeleteSyslogConfigurationErrorBody",
    "DeleteTransformerErrorBody",
    "DescribeAccountPoliciesErrorBody",
    "DescribeAlarmContributorsErrorBody",
    "DescribeAlarmHistoryErrorBody",
    "DescribeAlarmsErrorBody",
    "DescribeAnomalyDetectorsErrorBody",
    "DescribeApplicationErrorBody",
    "DescribeCanaries2ErrorBody",
    "DescribeCanariesErrorBody",
    "DescribeCanariesLastRun2ErrorBody",
    "DescribeCanariesLastRunErrorBody",
    "DescribeComponentConfigurationErrorBody",
    "DescribeComponentConfigurationRecommendationErrorBody",
    "DescribeComponentErrorBody",
    "DescribeConfigurationTemplatesErrorBody",
    "DescribeDeliveriesErrorBody",
    "DescribeDeliveryDestinationsErrorBody",
    "DescribeDeliverySourcesErrorBody",
    "DescribeDestinationsErrorBody",
    "DescribeExportTasksErrorBody",
    "DescribeFieldIndexesErrorBody",
    "DescribeImportTaskBatchesErrorBody",
    "DescribeImportTasksErrorBody",
    "DescribeIndexPoliciesErrorBody",
    "DescribeInsightRulesErrorBody",
    "DescribeLogGroupsErrorBody",
    "DescribeLogPatternErrorBody",
    "DescribeLogStreamsErrorBody",
    "DescribeLookupTablesErrorBody",
    "DescribeMetricFiltersErrorBody",
    "DescribeObservationErrorBody",
    "DescribeProblemErrorBody",
    "DescribeProblemObservationsErrorBody",
    "DescribeQueriesErrorBody",
    "DescribeQueryDefinitionsErrorBody",
    "DescribeResourcePoliciesErrorBody",
    "DescribeRuntimeVersionsErrorBody",
    "DescribeSubscriptionFiltersErrorBody",
    "DescribeWorkloadErrorBody",
    "DisableInsightRulesErrorBody",
    "DisassociateDatasetKmsKeyErrorBody",
    "DisassociateKmsKeyErrorBody",
    "DisassociateResourceErrorBody",
    "DisassociateSourceFromS3TableIntegrationErrorBody",
    "EnableInsightRulesErrorBody",
    "FilterLogEventsErrorBody",
    "GetAlarmMuteRuleErrorBody",
    "GetAppMonitorDataErrorBody",
    "GetAppMonitorErrorBody",
    "GetCanaryErrorBody",
    "GetCanaryRunsErrorBody",
    "GetDashboardErrorBody",
    "GetDataProtectionPolicyErrorBody",
    "GetDatasetErrorBody",
    "GetDeliveryDestinationErrorBody",
    "GetDeliveryDestinationPolicyErrorBody",
    "GetDeliveryErrorBody",
    "GetDeliverySourceErrorBody",
    "GetGroupErrorBody",
    "GetHealthEventErrorBody",
    "GetInsightRuleReportErrorBody",
    "GetInstrumentationConfigurationErrorBody",
    "GetInstrumentationConfigurationStatusErrorBody",
    "GetIntegrationErrorBody",
    "GetInternetEventErrorBody",
    "GetLinkErrorBody",
    "GetLogAnomalyDetectorErrorBody",
    "GetLogEventsErrorBody",
    "GetLogFieldsErrorBody",
    "GetLogGroupFieldsErrorBody",
    "GetLogObjectErrorBody",
    "GetLogRecordErrorBody",
    "GetLookupTableErrorBody",
    "GetMetricData2ErrorBody",
    "GetMetricDataErrorBody",
    "GetMetricStatistics2ErrorBody",
    "GetMetricStatisticsErrorBody",
    "GetMetricStreamErrorBody",
    "GetMonitorErrorBody",
    "GetQueryResultsAmazonCloudWatchOperationsApiErrorBody",
    "GetQueryResultsErrorBody",
    "GetQueryStatusErrorBody",
    "GetResourceMetricsConfigurationErrorBody",
    "GetResourcePolicyErrorBody",
    "GetScheduledQueryErrorBody",
    "GetScheduledQueryHistoryErrorBody",
    "GetServiceErrorBody",
    "GetServiceLevelObjectiveErrorBody",
    "GetSinkErrorBody",
    "GetSinkPolicyErrorBody",
    "GetStorageTierPolicyErrorBody",
    "GetTransformerErrorBody",
    "ListAggregateLogGroupSummariesErrorBody",
    "ListAlarmMuteRulesErrorBody",
    "ListAnomaliesErrorBody",
    "ListAppMonitors2ErrorBody",
    "ListAppMonitorsErrorBody",
    "ListApplicationsErrorBody",
    "ListAssociatedGroups2ErrorBody",
    "ListAssociatedGroupsErrorBody",
    "ListAttachedLinksErrorBody",
    "ListAuditFindingsErrorBody",
    "ListComponentsErrorBody",
    "ListConfigurationHistoryErrorBody",
    "ListDashboardsErrorBody",
    "ListEntityEventsErrorBody",
    "ListGroupResourcesErrorBody",
    "ListGroupingAttributeDefinitionsErrorBody",
    "ListGroups2ErrorBody",
    "ListGroupsErrorBody",
    "ListHealthEventsErrorBody",
    "ListInstrumentationConfigurationsErrorBody",
    "ListIntegrationsErrorBody",
    "ListInternetEventsErrorBody",
    "ListLinksErrorBody",
    "ListLogAnomalyDetectorsErrorBody",
    "ListLogGroupsErrorBody",
    "ListLogGroupsForQueryErrorBody",
    "ListLogPatternSetsErrorBody",
    "ListLogPatternsErrorBody",
    "ListManagedInsightRulesErrorBody",
    "ListMetricStreamsErrorBody",
    "ListMetricsErrorBody",
    "ListMonitorsErrorBody",
    "ListProblemsErrorBody",
    "ListRumMetricsDestinationsErrorBody",
    "ListScheduledQueriesErrorBody",
    "ListServiceDependenciesErrorBody",
    "ListServiceDependentsErrorBody",
    "ListServiceLevelObjectiveExclusionWindowsErrorBody",
    "ListServiceLevelObjectives2ErrorBody",
    "ListServiceLevelObjectivesErrorBody",
    "ListServiceOperationsErrorBody",
    "ListServiceStatesErrorBody",
    "ListServicesErrorBody",
    "ListSinksErrorBody",
    "ListSourcesForS3TableIntegrationErrorBody",
    "ListSyslogConfigurationsErrorBody",
    "ListTagsForResource1ErrorBody",
    "ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody",
    "ListTagsForResourceErrorBody",
    "ListTagsLogGroupErrorBody",
    "ListWorkloadsErrorBody",
    "PutAccountPolicyErrorBody",
    "PutAlarmMuteRuleErrorBody",
    "PutAnomalyDetectorErrorBody",
    "PutBearerTokenAuthenticationErrorBody",
    "PutCompositeAlarmErrorBody",
    "PutDashboardErrorBody",
    "PutDataProtectionPolicyErrorBody",
    "PutDeliveryDestinationErrorBody",
    "PutDeliveryDestinationPolicyErrorBody",
    "PutDeliverySourceErrorBody",
    "PutDestinationErrorBody",
    "PutDestinationPolicyErrorBody",
    "PutGroupingConfigurationErrorBody",
    "PutIndexPolicyErrorBody",
    "PutInsightRuleErrorBody",
    "PutIntegrationErrorBody",
    "PutLogAlarmErrorBody",
    "PutLogEventsErrorBody",
    "PutLogGroupDeletionProtectionErrorBody",
    "PutManagedInsightRulesErrorBody",
    "PutMetricAlarm2ErrorBody",
    "PutMetricAlarmErrorBody",
    "PutMetricData2ErrorBody",
    "PutMetricDataErrorBody",
    "PutMetricFilterErrorBody",
    "PutMetricStreamErrorBody",
    "PutQueryDefinitionErrorBody",
    "PutResourcePolicy2ErrorBody",
    "PutResourcePolicyErrorBody",
    "PutRetentionPolicyErrorBody",
    "PutRumEvents2ErrorBody",
    "PutRumEventsErrorBody",
    "PutRumMetricsDestinationErrorBody",
    "PutSinkPolicyErrorBody",
    "PutStorageTierPolicyErrorBody",
    "PutSubscriptionFilterErrorBody",
    "PutSyslogConfigurationErrorBody",
    "PutTransformerErrorBody",
    "RemoveWorkloadErrorBody",
    "ReportInstrumentationConfigurationStatusErrorBody",
    "SetAlarmStateErrorBody",
    "StartCanaryDryRunErrorBody",
    "StartCanaryErrorBody",
    "StartDiscoveryErrorBody",
    "StartLiveTailErrorBody",
    "StartMetricStreamsErrorBody",
    "StartOTelEnrichmentErrorBody",
    "StartQuery2ErrorBody",
    "StartQueryAmazonCloudWatchOperationsApiErrorBody",
    "StartQueryAmazonCloudWatchQueryApiErrorBody",
    "StartQueryErrorBody",
    "StopCanaryErrorBody",
    "StopMetricStreamsErrorBody",
    "StopQuery2ErrorBody",
    "StopQueryAmazonCloudWatchOperationsApiErrorBody",
    "StopQueryAmazonCloudWatchQueryApiErrorBody",
    "StopQueryErrorBody",
    "TagLogGroupErrorBody",
    "TagResource1ErrorBody",
    "TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody",
    "TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody",
    "TagResourceErrorBody",
    "TestMetricFilterErrorBody",
    "TestTransformerErrorBody",
    "UntagLogGroupErrorBody",
    "UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody",
    "UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody",
    "UntagResourceErrorBody",
    "UpdateAnomalyErrorBody",
    "UpdateAppMonitorErrorBody",
    "UpdateApplicationErrorBody",
    "UpdateCanaryErrorBody",
    "UpdateComponentConfigurationErrorBody",
    "UpdateComponentErrorBody",
    "UpdateDeliveryConfigurationErrorBody",
    "UpdateLinkErrorBody",
    "UpdateLogAnomalyDetectorErrorBody",
    "UpdateLogPatternErrorBody",
    "UpdateLookupTableErrorBody",
    "UpdateMonitorErrorBody",
    "UpdateOTelEnrichmentErrorBody",
    "UpdateProblemErrorBody",
    "UpdateResourceMetricsConfigurationErrorBody",
    "UpdateRumMetricDefinitionErrorBody",
    "UpdateScheduledQueryErrorBody",
    "UpdateServiceLevelObjectiveErrorBody",
    "UpdateWorkloadErrorBody",
    "add_workload_error_mapper",
    "associate_dataset_kms_key_error_mapper",
    "associate_kms_key_error_mapper",
    "associate_resource_error_mapper",
    "associate_source_to_s3_table_integration_error_mapper",
    "batch_create_rum_metric_definitions_error_mapper",
    "batch_delete_instrumentation_configurations_error_mapper",
    "batch_delete_rum_metric_definitions_error_mapper",
    "batch_get_rum_metric_definitions_error_mapper",
    "batch_get_service_level_objective_budget_report_error_mapper",
    "batch_update_exclusion_windows_error_mapper",
    "cancel_export_task_error_mapper",
    "cancel_import_task_error_mapper",
    "create_app_monitor_error_mapper",
    "create_application_error_mapper",
    "create_canary_error_mapper",
    "create_component_error_mapper",
    "create_delivery_error_mapper",
    "create_export_task_error_mapper",
    "create_group_error_mapper",
    "create_import_task_error_mapper",
    "create_instrumentation_configuration_error_mapper",
    "create_link_error_mapper",
    "create_log_anomaly_detector_error_mapper",
    "create_log_group_error_mapper",
    "create_log_pattern_error_mapper",
    "create_log_stream_error_mapper",
    "create_lookup_table_error_mapper",
    "create_monitor_error_mapper",
    "create_resource_metrics_configuration_error_mapper",
    "create_scheduled_query_error_mapper",
    "create_service_level_objective_error_mapper",
    "create_sink_error_mapper",
    "delete_account_policy_error_mapper",
    "delete_alarms_error_mapper",
    "delete_anomaly_detector_error_mapper",
    "delete_app_monitor_error_mapper",
    "delete_application_error_mapper",
    "delete_canary_error_mapper",
    "delete_component_error_mapper",
    "delete_dashboards_error_mapper",
    "delete_data_protection_policy_error_mapper",
    "delete_delivery_destination_error_mapper",
    "delete_delivery_destination_policy_error_mapper",
    "delete_delivery_error_mapper",
    "delete_delivery_source_error_mapper",
    "delete_destination_error_mapper",
    "delete_group_error_mapper",
    "delete_grouping_configuration_error_mapper",
    "delete_index_policy_error_mapper",
    "delete_insight_rules_error_mapper",
    "delete_instrumentation_configuration_error_mapper",
    "delete_integration_error_mapper",
    "delete_link_error_mapper",
    "delete_log_anomaly_detector_error_mapper",
    "delete_log_group_error_mapper",
    "delete_log_pattern_error_mapper",
    "delete_log_stream_error_mapper",
    "delete_lookup_table_error_mapper",
    "delete_metric_filter_error_mapper",
    "delete_metric_stream_error_mapper",
    "delete_monitor_error_mapper",
    "delete_query_definition_error_mapper",
    "delete_resource_metrics_configuration_error_mapper",
    "delete_resource_policy2_error_mapper",
    "delete_resource_policy_error_mapper",
    "delete_retention_policy_error_mapper",
    "delete_rum_metrics_destination_error_mapper",
    "delete_scheduled_query_error_mapper",
    "delete_service_level_objective_error_mapper",
    "delete_sink_error_mapper",
    "delete_subscription_filter_error_mapper",
    "delete_syslog_configuration_error_mapper",
    "delete_transformer_error_mapper",
    "describe_account_policies_error_mapper",
    "describe_alarm_contributors_error_mapper",
    "describe_alarm_history_error_mapper",
    "describe_alarms_error_mapper",
    "describe_anomaly_detectors_error_mapper",
    "describe_application_error_mapper",
    "describe_canaries2_error_mapper",
    "describe_canaries_error_mapper",
    "describe_canaries_last_run2_error_mapper",
    "describe_canaries_last_run_error_mapper",
    "describe_component_configuration_error_mapper",
    "describe_component_configuration_recommendation_error_mapper",
    "describe_component_error_mapper",
    "describe_configuration_templates_error_mapper",
    "describe_deliveries_error_mapper",
    "describe_delivery_destinations_error_mapper",
    "describe_delivery_sources_error_mapper",
    "describe_destinations_error_mapper",
    "describe_export_tasks_error_mapper",
    "describe_field_indexes_error_mapper",
    "describe_import_task_batches_error_mapper",
    "describe_import_tasks_error_mapper",
    "describe_index_policies_error_mapper",
    "describe_insight_rules_error_mapper",
    "describe_log_groups_error_mapper",
    "describe_log_pattern_error_mapper",
    "describe_log_streams_error_mapper",
    "describe_lookup_tables_error_mapper",
    "describe_metric_filters_error_mapper",
    "describe_observation_error_mapper",
    "describe_problem_error_mapper",
    "describe_problem_observations_error_mapper",
    "describe_queries_error_mapper",
    "describe_query_definitions_error_mapper",
    "describe_resource_policies_error_mapper",
    "describe_runtime_versions_error_mapper",
    "describe_subscription_filters_error_mapper",
    "describe_workload_error_mapper",
    "disable_insight_rules_error_mapper",
    "disassociate_dataset_kms_key_error_mapper",
    "disassociate_kms_key_error_mapper",
    "disassociate_resource_error_mapper",
    "disassociate_source_from_s3_table_integration_error_mapper",
    "enable_insight_rules_error_mapper",
    "filter_log_events_error_mapper",
    "get_alarm_mute_rule_error_mapper",
    "get_app_monitor_data_error_mapper",
    "get_app_monitor_error_mapper",
    "get_canary_error_mapper",
    "get_canary_runs_error_mapper",
    "get_dashboard_error_mapper",
    "get_data_protection_policy_error_mapper",
    "get_dataset_error_mapper",
    "get_delivery_destination_error_mapper",
    "get_delivery_destination_policy_error_mapper",
    "get_delivery_error_mapper",
    "get_delivery_source_error_mapper",
    "get_group_error_mapper",
    "get_health_event_error_mapper",
    "get_insight_rule_report_error_mapper",
    "get_instrumentation_configuration_error_mapper",
    "get_instrumentation_configuration_status_error_mapper",
    "get_integration_error_mapper",
    "get_internet_event_error_mapper",
    "get_link_error_mapper",
    "get_log_anomaly_detector_error_mapper",
    "get_log_events_error_mapper",
    "get_log_fields_error_mapper",
    "get_log_group_fields_error_mapper",
    "get_log_object_error_mapper",
    "get_log_record_error_mapper",
    "get_lookup_table_error_mapper",
    "get_metric_data2_error_mapper",
    "get_metric_data_error_mapper",
    "get_metric_statistics2_error_mapper",
    "get_metric_statistics_error_mapper",
    "get_metric_stream_error_mapper",
    "get_monitor_error_mapper",
    "get_query_results_amazon_cloud_watch_operations_api_error_mapper",
    "get_query_results_error_mapper",
    "get_query_status_error_mapper",
    "get_resource_metrics_configuration_error_mapper",
    "get_resource_policy_error_mapper",
    "get_scheduled_query_error_mapper",
    "get_scheduled_query_history_error_mapper",
    "get_service_error_mapper",
    "get_service_level_objective_error_mapper",
    "get_sink_error_mapper",
    "get_sink_policy_error_mapper",
    "get_storage_tier_policy_error_mapper",
    "get_transformer_error_mapper",
    "list_aggregate_log_group_summaries_error_mapper",
    "list_alarm_mute_rules_error_mapper",
    "list_anomalies_error_mapper",
    "list_app_monitors2_error_mapper",
    "list_app_monitors_error_mapper",
    "list_applications_error_mapper",
    "list_associated_groups2_error_mapper",
    "list_associated_groups_error_mapper",
    "list_attached_links_error_mapper",
    "list_audit_findings_error_mapper",
    "list_components_error_mapper",
    "list_configuration_history_error_mapper",
    "list_dashboards_error_mapper",
    "list_entity_events_error_mapper",
    "list_group_resources_error_mapper",
    "list_grouping_attribute_definitions_error_mapper",
    "list_groups2_error_mapper",
    "list_groups_error_mapper",
    "list_health_events_error_mapper",
    "list_instrumentation_configurations_error_mapper",
    "list_integrations_error_mapper",
    "list_internet_events_error_mapper",
    "list_links_error_mapper",
    "list_log_anomaly_detectors_error_mapper",
    "list_log_groups_error_mapper",
    "list_log_groups_for_query_error_mapper",
    "list_log_pattern_sets_error_mapper",
    "list_log_patterns_error_mapper",
    "list_managed_insight_rules_error_mapper",
    "list_metric_streams_error_mapper",
    "list_metrics_error_mapper",
    "list_monitors_error_mapper",
    "list_problems_error_mapper",
    "list_rum_metrics_destinations_error_mapper",
    "list_scheduled_queries_error_mapper",
    "list_service_dependencies_error_mapper",
    "list_service_dependents_error_mapper",
    "list_service_level_objective_exclusion_windows_error_mapper",
    "list_service_level_objectives2_error_mapper",
    "list_service_level_objectives_error_mapper",
    "list_service_operations_error_mapper",
    "list_service_states_error_mapper",
    "list_services_error_mapper",
    "list_sinks_error_mapper",
    "list_sources_for_s3_table_integration_error_mapper",
    "list_syslog_configurations_error_mapper",
    "list_tags_for_resource1_error_mapper",
    "list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper",
    "list_tags_for_resource_error_mapper",
    "list_tags_log_group_error_mapper",
    "list_workloads_error_mapper",
    "put_account_policy_error_mapper",
    "put_alarm_mute_rule_error_mapper",
    "put_anomaly_detector_error_mapper",
    "put_bearer_token_authentication_error_mapper",
    "put_composite_alarm_error_mapper",
    "put_dashboard_error_mapper",
    "put_data_protection_policy_error_mapper",
    "put_delivery_destination_error_mapper",
    "put_delivery_destination_policy_error_mapper",
    "put_delivery_source_error_mapper",
    "put_destination_error_mapper",
    "put_destination_policy_error_mapper",
    "put_grouping_configuration_error_mapper",
    "put_index_policy_error_mapper",
    "put_insight_rule_error_mapper",
    "put_integration_error_mapper",
    "put_log_alarm_error_mapper",
    "put_log_events_error_mapper",
    "put_log_group_deletion_protection_error_mapper",
    "put_managed_insight_rules_error_mapper",
    "put_metric_alarm2_error_mapper",
    "put_metric_alarm_error_mapper",
    "put_metric_data2_error_mapper",
    "put_metric_data_error_mapper",
    "put_metric_filter_error_mapper",
    "put_metric_stream_error_mapper",
    "put_query_definition_error_mapper",
    "put_resource_policy2_error_mapper",
    "put_resource_policy_error_mapper",
    "put_retention_policy_error_mapper",
    "put_rum_events2_error_mapper",
    "put_rum_events_error_mapper",
    "put_rum_metrics_destination_error_mapper",
    "put_sink_policy_error_mapper",
    "put_storage_tier_policy_error_mapper",
    "put_subscription_filter_error_mapper",
    "put_syslog_configuration_error_mapper",
    "put_transformer_error_mapper",
    "remove_workload_error_mapper",
    "report_instrumentation_configuration_status_error_mapper",
    "set_alarm_state_error_mapper",
    "start_canary_dry_run_error_mapper",
    "start_canary_error_mapper",
    "start_discovery_error_mapper",
    "start_live_tail_error_mapper",
    "start_metric_streams_error_mapper",
    "start_o_tel_enrichment_error_mapper",
    "start_query2_error_mapper",
    "start_query_amazon_cloud_watch_operations_api_error_mapper",
    "start_query_amazon_cloud_watch_query_api_error_mapper",
    "start_query_error_mapper",
    "stop_canary_error_mapper",
    "stop_metric_streams_error_mapper",
    "stop_query2_error_mapper",
    "stop_query_amazon_cloud_watch_operations_api_error_mapper",
    "stop_query_amazon_cloud_watch_query_api_error_mapper",
    "stop_query_error_mapper",
    "tag_log_group_error_mapper",
    "tag_resource1_error_mapper",
    "tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper",
    "tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error_mapper",
    "tag_resource_error_mapper",
    "test_metric_filter_error_mapper",
    "test_transformer_error_mapper",
    "untag_log_group_error_mapper",
    "untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper",
    "untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error_mapper",
    "untag_resource_error_mapper",
    "update_anomaly_error_mapper",
    "update_app_monitor_error_mapper",
    "update_application_error_mapper",
    "update_canary_error_mapper",
    "update_component_configuration_error_mapper",
    "update_component_error_mapper",
    "update_delivery_configuration_error_mapper",
    "update_link_error_mapper",
    "update_log_anomaly_detector_error_mapper",
    "update_log_pattern_error_mapper",
    "update_lookup_table_error_mapper",
    "update_monitor_error_mapper",
    "update_o_tel_enrichment_error_mapper",
    "update_problem_error_mapper",
    "update_resource_metrics_configuration_error_mapper",
    "update_rum_metric_definition_error_mapper",
    "update_scheduled_query_error_mapper",
    "update_service_level_objective_error_mapper",
    "update_workload_error_mapper",
]
