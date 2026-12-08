from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.associate_dataset_kms_key_error import (
    AssociateDatasetKmsKeyErrorBody,
    associate_dataset_kms_key_error_mapper,
)
from ..errors.describe_alarm_contributors_error import (
    DescribeAlarmContributorsErrorBody,
    describe_alarm_contributors_error_mapper,
)
from ..errors.describe_alarm_history_error import DescribeAlarmHistoryErrorBody, describe_alarm_history_error_mapper
from ..errors.disassociate_dataset_kms_key_error import (
    DisassociateDatasetKmsKeyErrorBody,
    disassociate_dataset_kms_key_error_mapper,
)
from ..errors.get_dataset_error import GetDatasetErrorBody, get_dataset_error_mapper
from ..errors.get_insight_rule_report_error import GetInsightRuleReportErrorBody, get_insight_rule_report_error_mapper
from ..errors.get_metric_data_error import GetMetricDataErrorBody, get_metric_data_error_mapper
from ..errors.get_metric_statistics_error import GetMetricStatisticsErrorBody, get_metric_statistics_error_mapper
from ..errors.list_managed_insight_rules_error import (
    ListManagedInsightRulesErrorBody,
    list_managed_insight_rules_error_mapper,
)
from ..errors.list_tags_for_resource1_error import ListTagsForResource1ErrorBody, list_tags_for_resource1_error_mapper
from ..errors.list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error import (
    ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody,
    list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.put_composite_alarm_error import PutCompositeAlarmErrorBody, put_composite_alarm_error_mapper
from ..errors.put_log_alarm_error import PutLogAlarmErrorBody, put_log_alarm_error_mapper
from ..errors.put_managed_insight_rules_error import (
    PutManagedInsightRulesErrorBody,
    put_managed_insight_rules_error_mapper,
)
from ..errors.put_metric_alarm2_error import PutMetricAlarm2ErrorBody, put_metric_alarm2_error_mapper
from ..errors.put_metric_data_error import PutMetricDataErrorBody, put_metric_data_error_mapper
from ..errors.set_alarm_state_error import SetAlarmStateErrorBody, set_alarm_state_error_mapper
from ..errors.tag_resource1_error import TagResource1ErrorBody, tag_resource1_error_mapper
from ..errors.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error import (
    TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody,
    tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
)
from ..errors.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error import (
    TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody,
    tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error import (
    UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody,
    untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
)
from ..errors.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error import (
    UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody,
    untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error_mapper,
)
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.application_signals_list_tags_for_resource_response import ApplicationSignalsListTagsForResourceResponse
from ..models.enums.x_amz_target_amazon_cloud_watch_amazon_cloudwatch_api_api import (
    XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr,
)
from ..models.enums.x_amz_target_describe_alarm_contributors import XAmzTargetDescribeAlarmContributorsOrStr
from ..models.enums.x_amz_target_describe_alarm_history import XAmzTargetDescribeAlarmHistoryOrStr
from ..models.enums.x_amz_target_disable_alarm_actions import XAmzTargetDisableAlarmActionsOrStr
from ..models.enums.x_amz_target_disassociate_dataset_kms_key import XAmzTargetDisassociateDatasetKmsKeyOrStr
from ..models.enums.x_amz_target_enable_alarm_actions import XAmzTargetEnableAlarmActionsOrStr
from ..models.enums.x_amz_target_get_dataset import XAmzTargetGetDatasetOrStr
from ..models.enums.x_amz_target_get_insight_rule_report import XAmzTargetGetInsightRuleReportOrStr
from ..models.enums.x_amz_target_get_metric_data import XAmzTargetGetMetricDataOrStr
from ..models.enums.x_amz_target_get_metric_statistics import XAmzTargetGetMetricStatisticsOrStr
from ..models.enums.x_amz_target_get_metric_widget_image import XAmzTargetGetMetricWidgetImageOrStr
from ..models.enums.x_amz_target_list_managed_insight_rules import XAmzTargetListManagedInsightRulesOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_put_composite_alarm import XAmzTargetPutCompositeAlarmOrStr
from ..models.enums.x_amz_target_put_log_alarm import XAmzTargetPutLogAlarmOrStr
from ..models.enums.x_amz_target_put_managed_insight_rules import XAmzTargetPutManagedInsightRulesOrStr
from ..models.enums.x_amz_target_put_metric_alarm import XAmzTargetPutMetricAlarmOrStr
from ..models.enums.x_amz_target_put_metric_data import XAmzTargetPutMetricDataOrStr
from ..models.enums.x_amz_target_set_alarm_state import XAmzTargetSetAlarmStateOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.synthetics_list_tags_for_resource_response import SyntheticsListTagsForResourceResponse
from ..models.tag_resource_request import TagResourceRequest, TagResourceRequestDict
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..models.untag_resource_request import UntagResourceRequest, UntagResourceRequestDict
from ..server.server import Server


class AmazonCloudwatchApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AmazonCloudwatchApiWithRawResponse(client, server, auth)

    def associate_dataset_kms_key(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates an Amazon Web Services Key Management Service (Amazon Web Services KMS) customer managed key with
        the specified dataset. After this operation completes, all data published to the dataset is encrypted at rest
        using the specified KMS key. Callers must have kms:Decrypt permission on the key to read the encrypted data.
        Only the default dataset is supported. The default dataset is implicit for every account in every Region — you
        do not need to create it before calling this operation. You can call AssociateDatasetKmsKey on a dataset that is
        already associated with a KMS key to replace the existing key with a different one. The caller must have
        kms:Decrypt permission on both the current key and the new key. If the currently associated key has been
        deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon CloudWatch
        does not require kms:Decrypt permission on the current key and the rotation proceeds. If the key was only
        disabled, consider re-enabling it instead of rotating, because re-enabling allows Amazon CloudWatch to resume
        decrypting your existing metric data encrypted with that key. The KMS key that you specify must meet all of the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException KmsAccessDeniedException; KmsKeyDisabledException; KmsKeyNotFoundException
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_dataset_kms_key(x_amz_target, request_options=request_options))

    def describe_alarm_contributors(
        self,
        x_amz_target: XAmzTargetDescribeAlarmContributorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the information of the current alarm contributors that are in ALARM state. This operation returns
        details about the individual time series that contribute to the alarm's state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_alarm_contributors(x_amz_target, request_options=request_options)
        )

    def describe_alarm_history(
        self, x_amz_target: XAmzTargetDescribeAlarmHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the history for the specified alarm. You can filter the results by date range or item type. If an
        alarm name is not specified, the histories for either all metric alarms or all composite alarms are returned.
        CloudWatch retains the history of an alarm even if you delete the alarm. To use this operation and return
        information about a composite alarm, you must be signed on with the cloudwatch:DescribeAlarmHistory permission
        that is scoped to *. You can't return information about composite alarms if your cloudwatch:DescribeAlarmHistory
        permission has a narrower scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_alarm_history(x_amz_target, request_options=request_options))

    def disable_alarm_actions(
        self, x_amz_target: XAmzTargetDisableAlarmActionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disables the actions for the specified alarms. When an alarm's actions are disabled, the alarm actions do not
        execute when the alarm state changes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_alarm_actions(x_amz_target, request_options=request_options))

    def disassociate_dataset_kms_key(
        self,
        x_amz_target: XAmzTargetDisassociateDatasetKmsKeyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key
        association from the specified dataset. After this operation completes, data that you publish to the dataset is
        encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch. Only the default dataset
        is supported. To call this operation, the dataset must currently have a customer managed KMS key associated with
        it. If the dataset has no associated KMS key, the operation fails with ResourceNotFoundException. Amazon
        CloudWatch performs a dry-run kms:Decrypt call on the currently associated key as part of this operation. The
        caller must have kms:Decrypt permission on the currently associated key. If the key is accessible but the caller
        lacks kms:Decrypt permission, the operation fails with AccessDeniedException. If the currently associated key
        has been deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon
        CloudWatch does not require kms:Decrypt permission on that key and the disassociation proceeds. If the key was
        only disabled, consider re-enabling it instead of disassociating, because re-enabling allows Amazon Clo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_dataset_kms_key(x_amz_target, request_options=request_options)
        )

    def enable_alarm_actions(
        self, x_amz_target: XAmzTargetEnableAlarmActionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables the actions for the specified alarms.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_alarm_actions(x_amz_target, request_options=request_options))

    def get_dataset(
        self, x_amz_target: XAmzTargetGetDatasetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified dataset. This includes its identifier, Amazon Resource Name (ARN),
        and any customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that is
        currently associated with it. Only the default dataset is supported. The default dataset is implicit for every
        account in every Region — you can call GetDataset for it without first creating it. If no customer managed KMS
        key has been associated with the dataset, the response omits the KmsKeyArn field, indicating that data is
        encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch. To associate a customer
        managed KMS key with a dataset, use AssociateDatasetKmsKey. To remove the association, use
        DisassociateDatasetKmsKey.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_dataset(x_amz_target, request_options=request_options))

    def get_insight_rule_report(
        self, x_amz_target: XAmzTargetGetInsightRuleReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This operation returns the time series data collected by a Contributor Insights rule. The data includes the
        identity and number of contributors to the log group. You can also optionally return one or more statistics
        about each data point in the time series. These statistics can include the following: UniqueContributors -- the
        number of unique contributors for each data point. MaxContributorValue -- the value of the top contributor for
        each data point. The identity of the contributor might change for each data point in the graph. If this rule
        aggregates by COUNT, the top contributor for each data point is the contributor with the most occurrences in
        that period. If the rule aggregates by SUM, the top contributor is the contributor with the highest sum in the
        log field specified by the rule's Value, during that period. SampleCount -- the number of data points matched by
        the rule. Sum -- the sum of the values from all contributors during the time period represented by that data
        point. Minimum -- the minimum value from a single observation during the time period represented by that data
        point. Maximum -- the maximum value from a single observation during the time period represented by

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; MissingRequiredParameterException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_insight_rule_report(x_amz_target, request_options=request_options))

    def get_metric_data(
        self, x_amz_target: XAmzTargetGetMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """You can use the GetMetricData API to retrieve CloudWatch metric values. The operation can also include a
        CloudWatch Metrics Insights query, and one or more metric math functions. A GetMetricData operation that does
        not include a query can retrieve as many as 500 different metrics in a single request, with a total of as many
        as 100,800 data points. You can also optionally perform metric math expressions on the values of the returned
        statistics, to create new time series that represent new insights into your data. For example, using Lambda
        metrics, you could divide the Errors metric by the Invocations metric to get an error rate time series. For more
        information about metric math expressions, see Metric Math Syntax and Functions in the Amazon CloudWatch User
        Guide. If you include a Metrics Insights query, each GetMetricData operation can include only one query. But the
        same GetMetricData operation can also retrieve other metrics. Metrics Insights queries can query the most recent
        two weeks of metric data. For alarm condition evaluations, Metrics Insights queries can query only the most
        recent three hours of metric data. For more information about Metrics Insights, see Query your metr

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_metric_data(x_amz_target, request_options=request_options))

    def get_metric_statistics(
        self, x_amz_target: XAmzTargetGetMetricStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets statistics for the specified metric. The maximum number of data points returned from a single call is
        1,440. If you request more than 1,440 data points, CloudWatch returns an error. To reduce the number of data
        points, you can narrow the specified time range and make multiple requests across adjacent time ranges, or you
        can increase the specified period. Data points are not returned in chronological order. CloudWatch aggregates
        data points based on the length of the period that you specify. For example, if you request statistics with a
        one-hour period, CloudWatch aggregates all data points with time stamps that fall within each one-hour period.
        Therefore, the number of values aggregated by CloudWatch is larger than the number of data points returned.
        CloudWatch needs raw data points to calculate percentile statistics. If you publish data using a statistic set
        instead, you can only retrieve percentile statistics for this data if one of the following conditions is true:
        The SampleCount value of the statistic set is 1. The Min and the Max values of the statistic set are equal.
        Percentile statistics are not available for metrics when any of the metric values are negative numbers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterCombinationException; InvalidParameterValueException;
                MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_metric_statistics(x_amz_target, request_options=request_options))

    def get_metric_widget_image(
        self, x_amz_target: XAmzTargetGetMetricWidgetImageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """You can use the GetMetricWidgetImage API to retrieve a snapshot graph of one or more Amazon CloudWatch
        metrics as a bitmap image. You can then embed this image into your services and products, such as wiki pages,
        reports, and documents. You could also retrieve images regularly, such as every minute, and create your own
        custom live dashboard. GetMetricWidgetImage is not available in the Amazon Web Services GovCloud (US) Regions.
        In those Regions, calls to this operation fail. For the list of Amazon CloudWatch features that are not
        available in Amazon Web Services GovCloud (US), see Amazon CloudWatch in Amazon Web Services GovCloud (US). The
        graph you retrieve can include all CloudWatch metric graph features, including metric math and horizontal and
        vertical annotations. There is a limit of 20 transactions per second for this API. Each GetMetricWidgetImage
        action has the following limits: As many as 100 metrics in the graph. Up to 100 KB uncompressed payload.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_metric_widget_image(x_amz_target, request_options=request_options))

    def list_managed_insight_rules(
        self,
        x_amz_target: XAmzTargetListManagedInsightRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list that contains the number of managed Contributor Insights rules in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken; InvalidParameterValueException; MissingRequiredParameterException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_managed_insight_rules(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Displays the tags associated with a CloudWatch resource. Currently, alarms, dashboards, metric streams and
        Contributor Insights rules support tagging.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def list_tags_for_resource1(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApplicationSignalsListTagsForResourceResponse:
        """Displays the tags associated with a CloudWatch resource. Tags can be assigned to service level objectives.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the CloudWatch resource that you want to view tags for. The
                ARN format of an Application Signals SLO is arn:aws:cloudwatch:Region:account-id:slo:slo-name For more
                information about ARN format, see Resource Types Defined by Amazon CloudWatch in the Amazon Web Services
                General Reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ``error`` is
                ``ApplicationSignalsResourceNotFoundException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource1(resource_arn, request_options=request_options))

    def list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SyntheticsListTagsForResourceResponse:
        """Displays the tags associated with a canary or group.

        Args:
            resource_arn: The ARN of the canary or group that you want to view tags for. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException InternalFailureException NotFoundException
                TooManyRequestsException ``error`` is ``BadRequestException | NotFoundException | ConflictException |
                TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
                resource_arn, request_options=request_options
            ),
        )

    def put_composite_alarm(
        self, x_amz_target: XAmzTargetPutCompositeAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a composite alarm. When you create a composite alarm, you specify a rule expression for
        the alarm that takes into account the alarm states of other alarms that you have created. The composite alarm
        goes into ALARM state only if all conditions of the rule are met. The alarms specified in a composite alarm's
        rule expression can include metric alarms and other composite alarms. The rule expression of a composite alarm
        can include as many as 100 underlying alarms. Any single alarm can be included in the rule expressions of as
        many as 150 composite alarms. Using composite alarms can reduce alarm noise. You can create multiple metric
        alarms, and also create a composite alarm and set up alerts only for the composite alarm. For example, you could
        create a composite alarm that goes into ALARM state only when more than one of the underlying metric alarms are
        in ALARM state. Composite alarms can take the following actions: Notify Amazon SNS topics. Invoke Lambda
        functions. Create OpsItems in Systems Manager Ops Center. Create incidents in Systems Manager Incident Manager.
        It is possible to create a loop or cycle of composite alarms, where composite alarm A depends on compos

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_composite_alarm(x_amz_target, request_options=request_options))

    def put_log_alarm(
        self, x_amz_target: XAmzTargetPutLogAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a log alarm. A log alarm evaluates the results of a CloudWatch Logs scheduled query
        against the configured threshold and comparison operator to determine its state. When you create a log alarm,
        the operation creates a service-managed CloudWatch Logs scheduled query that runs the query string you provide
        on the schedule you configure. Each scheduled query execution returns one or more aggregated values determined
        by the AggregationExpression, and each aggregated value is compared against the alarm Threshold to determine the
        alarm state. The alarm uses M-out-of-N evaluation: if QueryResultsToAlarm out of the most recent
        QueryResultsToEvaluate query results breach the threshold, the alarm transitions to ALARM. Log alarms support
        the alarm states (OK, ALARM, INSUFFICIENT_DATA). Configure transition actions using OKActions, AlarmActions, and
        InsufficientDataActions. If you call this operation with the name of an existing log alarm, the operation
        replaces the previous configuration of that alarm. Permissions To create or update a log alarm, you must have
        the cloudwatch:PutLogAlarm permission. The IAM role specified in ScheduledQueryRoleARN must grant the CloudWatch
        Ala

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ResourceConflict ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_log_alarm(x_amz_target, request_options=request_options))

    def put_managed_insight_rules(
        self,
        x_amz_target: XAmzTargetPutManagedInsightRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a managed Contributor Insights rule for a specified Amazon Web Services resource. When you enable a
        managed rule, you create a Contributor Insights rule that collects data from Amazon Web Services services. You
        cannot edit these rules with PutInsightRule. The rules can be enabled, disabled, and deleted using
        EnableInsightRules, DisableInsightRules, and DeleteInsightRules. If a previously created managed rule is
        currently disabled, a subsequent call to this API will re-enable it. Use ListManagedInsightRules to describe all
        available rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_managed_insight_rules(x_amz_target, request_options=request_options))

    def put_metric_alarm2(
        self, x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly
        detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights
        query for an alarm, see Create alarms on Metrics Insights queries. Alarms based on anomaly detection models
        cannot have Auto Scaling actions. When this operation creates an alarm, the alarm state is immediately set to
        INSUFFICIENT_DATA. For PromQL alarms, the alarm state is instead immediately set to OK. The alarm is then
        evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When
        you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous
        configuration of the alarm. If you are an IAM user, you must have Amazon EC2 permissions for some alarm
        operations: The iam:CreateServiceLinkedRole permission for all alarms with EC2 actions The
        iam:CreateServiceLinkedRole permissions to create an alarm with Systems Manager OpsItem or response plan
        actions. The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using
        the PutMetricAlarm API, Clou

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_metric_alarm2(x_amz_target, request_options=request_options))

    def put_metric_data(
        self, x_amz_target: XAmzTargetPutMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Publishes metric data to Amazon CloudWatch. CloudWatch associates the data with the specified metric. If the
        specified metric does not exist, CloudWatch creates the metric. When CloudWatch creates a metric, it can take up
        to fifteen minutes for the metric to appear in calls to ListMetrics. You can publish metrics with associated
        entity data (so that related telemetry can be found and viewed together), or publish metric data by itself. To
        send entity data with your metrics, use the EntityMetricData parameter. To send metrics without entity data, use
        the MetricData parameter. The EntityMetricData structure includes MetricData structures for the metric data. You
        can publish either individual values in the Value field, or arrays of values and the number of times each value
        occurred during the period by using the Values and Counts fields in the MetricData structure. Using the Values
        and Counts method enables you to publish up to 150 values per metric with one PutMetricData request, and
        supports retrieving percentile statistics on this data. Each PutMetricData request is limited to 1 MB in size
        for HTTP POST requests. You can send a payload compressed by gzip. Each request is also limite

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterCombinationException; InvalidParameterValueException;
                MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_metric_data(x_amz_target, request_options=request_options))

    def set_alarm_state(
        self, x_amz_target: XAmzTargetSetAlarmStateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Temporarily sets the state of an alarm for testing purposes. When the updated state differs from the previous
        value, the action configured for the appropriate state is invoked. For example, if your alarm is configured to
        send an Amazon SNS message when an alarm is triggered, temporarily changing the alarm state to ALARM sends an
        SNS message. Metric alarms returns to their actual state quickly, often within seconds. Because the metric alarm
        state change happens quickly, it is typically only visible in the alarm's History tab in the Amazon CloudWatch
        console or through DescribeAlarmHistory. If you use SetAlarmState on a composite alarm, the composite alarm is
        not guaranteed to return to its actual state. It returns to its actual state only once any of its children
        alarms change state. It is also reevaluated if you update its configuration. If an alarm triggers EC2 Auto
        Scaling policies or application Auto Scaling policies, you must include information in the StateReasonData
        parameter to enable the policy to take the correct action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidFormatFault ResourceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_alarm_state(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Assigns one or more tags (key-value pairs) to the specified CloudWatch resource. Currently, the only
        CloudWatch resources that can be tagged are alarms, dashboards, metric streams and Contributor Insights rules.
        Tags can help you organize and categorize your resources. You can also use them to scope user permissions by
        granting a user permission to access or change only resources with certain tag values. Tags don't have any
        semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the
        TagResource action with an alarm that already has tags. If you specify a new tag key for the alarm, this tag is
        appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with
        the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate as
        many as 50 tags with a CloudWatch resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException ConflictException InternalServiceFault
                InvalidParameterValueException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns one or more tags (key-value pairs) to the specified resource. Both sinks and links can be tagged.
        Tags can help you organize and categorize your resources. You can also use them to scope user permissions by
        granting a user permission to access or change only resources with certain tag values. Tags don't have any
        semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the
        TagResource action with a resource that already has tags. If you specify a new tag key for the alarm, this tag
        is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated
        with the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate
        as many as 50 tags with a resource. Unlike tagging permissions in other Amazon Web Services services, to tag or
        untag links and sinks you must have the oam:ResourceTag permission. The iam:ResourceTag permission does not
        allow you to tag and untag links and sinks.

        Args:
            resource_arn: The ARN of the resource that you're adding tags to. The ARN format of a sink is
                arn:aws:oam:Region:account-id:sink/sink-id The ARN format of a link is
                arn:aws:oam:Region:account-id:link/link-id For more information about ARN format, see CloudWatch Logs
                resources and operations.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException TooManyTagsException; ValidationException ``error`` is
                ``TooManyTagsException | OamResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource1(resource_arn, body=body, request_options=request_options))

    def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns one or more tags (key-value pairs) to the specified canary or group. Tags can help you organize and
        categorize your resources. You can also use them to scope user permissions, by granting a user permission to
        access or change only resources with certain tag values. Tags don't have any semantic meaning to Amazon Web
        Services and are interpreted strictly as strings of characters. You can use the TagResource action with a
        resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list
        of tags associated with the resource. If you specify a tag key that is already associated with the resource, the
        new tag value that you specify replaces the previous value for that tag. You can associate as many as 50 tags
        with a canary or group.

        Args:
            resource_arn: The ARN of the canary or group that you're adding tags to. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException InternalFailureException NotFoundException
                TooManyRequestsException ``error`` is ``BadRequestException | NotFoundException | ConflictException |
                TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
                resource_arn, body=body, request_options=request_options
            ),
        )

    def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns one or more tags (key-value pairs) to the specified CloudWatch resource, such as a service level
        objective. Tags can help you organize and categorize your resources. You can also use them to scope user
        permissions by granting a user permission to access or change only resources with certain tag values. Tags don't
        have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can
        use the TagResource action with an alarm that already has tags. If you specify a new tag key for the alarm, this
        tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already
        associated with the alarm, the new tag value that you specify replaces the previous value for that tag. You can
        associate as many as 50 tags with a CloudWatch resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``ApplicationSignalsServiceQuotaExceededException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs(
                body=body, request_options=request_options
            ),
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes one or more tags from the specified resource. Currently, alarms, dashboards, metric streams and
        Contributor Insights rules support tagging.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException ConflictException InternalServiceFault
                InvalidParameterValueException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes one or more tags from the specified resource.

        Args:
            resource_arn: The ARN of the canary or group that you're removing tags from. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            tag_keys: The list of tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException InternalFailureException NotFoundException
                TooManyRequestsException ``error`` is ``BadRequestException | NotFoundException | ConflictException |
                TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
                resource_arn, tag_keys, request_options=request_options
            ),
        )

    def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes one or more tags from the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ``error`` is
                ``ApplicationSignalsResourceNotFoundException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AmazonCloudwatchApiWithRawResponse:
        return self._with_raw_response


class AsyncAmazonCloudwatchApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAmazonCloudwatchApiWithRawResponse(client, server, auth)

    async def associate_dataset_kms_key(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates an Amazon Web Services Key Management Service (Amazon Web Services KMS) customer managed key with
        the specified dataset. After this operation completes, all data published to the dataset is encrypted at rest
        using the specified KMS key. Callers must have kms:Decrypt permission on the key to read the encrypted data.
        Only the default dataset is supported. The default dataset is implicit for every account in every Region — you
        do not need to create it before calling this operation. You can call AssociateDatasetKmsKey on a dataset that is
        already associated with a KMS key to replace the existing key with a different one. The caller must have
        kms:Decrypt permission on both the current key and the new key. If the currently associated key has been
        deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon CloudWatch
        does not require kms:Decrypt permission on the current key and the rotation proceeds. If the key was only
        disabled, consider re-enabling it instead of rotating, because re-enabling allows Amazon CloudWatch to resume
        decrypting your existing metric data encrypted with that key. The KMS key that you specify must meet all of the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException KmsAccessDeniedException; KmsKeyDisabledException; KmsKeyNotFoundException
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_dataset_kms_key(x_amz_target, request_options=request_options)
        )

    async def describe_alarm_contributors(
        self,
        x_amz_target: XAmzTargetDescribeAlarmContributorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the information of the current alarm contributors that are in ALARM state. This operation returns
        details about the individual time series that contribute to the alarm's state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_alarm_contributors(x_amz_target, request_options=request_options)
        )

    async def describe_alarm_history(
        self,
        x_amz_target: XAmzTargetDescribeAlarmHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the history for the specified alarm. You can filter the results by date range or item type. If an
        alarm name is not specified, the histories for either all metric alarms or all composite alarms are returned.
        CloudWatch retains the history of an alarm even if you delete the alarm. To use this operation and return
        information about a composite alarm, you must be signed on with the cloudwatch:DescribeAlarmHistory permission
        that is scoped to *. You can't return information about composite alarms if your cloudwatch:DescribeAlarmHistory
        permission has a narrower scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_alarm_history(x_amz_target, request_options=request_options)
        )

    async def disable_alarm_actions(
        self,
        x_amz_target: XAmzTargetDisableAlarmActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the actions for the specified alarms. When an alarm's actions are disabled, the alarm actions do not
        execute when the alarm state changes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_alarm_actions(x_amz_target, request_options=request_options)
        )

    async def disassociate_dataset_kms_key(
        self,
        x_amz_target: XAmzTargetDisassociateDatasetKmsKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key
        association from the specified dataset. After this operation completes, data that you publish to the dataset is
        encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch. Only the default dataset
        is supported. To call this operation, the dataset must currently have a customer managed KMS key associated with
        it. If the dataset has no associated KMS key, the operation fails with ResourceNotFoundException. Amazon
        CloudWatch performs a dry-run kms:Decrypt call on the currently associated key as part of this operation. The
        caller must have kms:Decrypt permission on the currently associated key. If the key is accessible but the caller
        lacks kms:Decrypt permission, the operation fails with AccessDeniedException. If the currently associated key
        has been deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon
        CloudWatch does not require kms:Decrypt permission on that key and the disassociation proceeds. If the key was
        only disabled, consider re-enabling it instead of disassociating, because re-enabling allows Amazon Clo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_dataset_kms_key(x_amz_target, request_options=request_options)
        )

    async def enable_alarm_actions(
        self,
        x_amz_target: XAmzTargetEnableAlarmActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the actions for the specified alarms.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_alarm_actions(x_amz_target, request_options=request_options))

    async def get_dataset(
        self, x_amz_target: XAmzTargetGetDatasetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified dataset. This includes its identifier, Amazon Resource Name (ARN),
        and any customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that is
        currently associated with it. Only the default dataset is supported. The default dataset is implicit for every
        account in every Region — you can call GetDataset for it without first creating it. If no customer managed KMS
        key has been associated with the dataset, the response omits the KmsKeyArn field, indicating that data is
        encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch. To associate a customer
        managed KMS key with a dataset, use AssociateDatasetKmsKey. To remove the association, use
        DisassociateDatasetKmsKey.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_dataset(x_amz_target, request_options=request_options))

    async def get_insight_rule_report(
        self,
        x_amz_target: XAmzTargetGetInsightRuleReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This operation returns the time series data collected by a Contributor Insights rule. The data includes the
        identity and number of contributors to the log group. You can also optionally return one or more statistics
        about each data point in the time series. These statistics can include the following: UniqueContributors -- the
        number of unique contributors for each data point. MaxContributorValue -- the value of the top contributor for
        each data point. The identity of the contributor might change for each data point in the graph. If this rule
        aggregates by COUNT, the top contributor for each data point is the contributor with the most occurrences in
        that period. If the rule aggregates by SUM, the top contributor is the contributor with the highest sum in the
        log field specified by the rule's Value, during that period. SampleCount -- the number of data points matched by
        the rule. Sum -- the sum of the values from all contributors during the time period represented by that data
        point. Minimum -- the minimum value from a single observation during the time period represented by that data
        point. Maximum -- the maximum value from a single observation during the time period represented by

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; MissingRequiredParameterException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_insight_rule_report(x_amz_target, request_options=request_options)
        )

    async def get_metric_data(
        self, x_amz_target: XAmzTargetGetMetricDataOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """You can use the GetMetricData API to retrieve CloudWatch metric values. The operation can also include a
        CloudWatch Metrics Insights query, and one or more metric math functions. A GetMetricData operation that does
        not include a query can retrieve as many as 500 different metrics in a single request, with a total of as many
        as 100,800 data points. You can also optionally perform metric math expressions on the values of the returned
        statistics, to create new time series that represent new insights into your data. For example, using Lambda
        metrics, you could divide the Errors metric by the Invocations metric to get an error rate time series. For more
        information about metric math expressions, see Metric Math Syntax and Functions in the Amazon CloudWatch User
        Guide. If you include a Metrics Insights query, each GetMetricData operation can include only one query. But the
        same GetMetricData operation can also retrieve other metrics. Metrics Insights queries can query the most recent
        two weeks of metric data. For alarm condition evaluations, Metrics Insights queries can query only the most
        recent three hours of metric data. For more information about Metrics Insights, see Query your metr

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_metric_data(x_amz_target, request_options=request_options))

    async def get_metric_statistics(
        self,
        x_amz_target: XAmzTargetGetMetricStatisticsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets statistics for the specified metric. The maximum number of data points returned from a single call is
        1,440. If you request more than 1,440 data points, CloudWatch returns an error. To reduce the number of data
        points, you can narrow the specified time range and make multiple requests across adjacent time ranges, or you
        can increase the specified period. Data points are not returned in chronological order. CloudWatch aggregates
        data points based on the length of the period that you specify. For example, if you request statistics with a
        one-hour period, CloudWatch aggregates all data points with time stamps that fall within each one-hour period.
        Therefore, the number of values aggregated by CloudWatch is larger than the number of data points returned.
        CloudWatch needs raw data points to calculate percentile statistics. If you publish data using a statistic set
        instead, you can only retrieve percentile statistics for this data if one of the following conditions is true:
        The SampleCount value of the statistic set is 1. The Min and the Max values of the statistic set are equal.
        Percentile statistics are not available for metrics when any of the metric values are negative numbers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterCombinationException; InvalidParameterValueException;
                MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_metric_statistics(x_amz_target, request_options=request_options)
        )

    async def get_metric_widget_image(
        self,
        x_amz_target: XAmzTargetGetMetricWidgetImageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """You can use the GetMetricWidgetImage API to retrieve a snapshot graph of one or more Amazon CloudWatch
        metrics as a bitmap image. You can then embed this image into your services and products, such as wiki pages,
        reports, and documents. You could also retrieve images regularly, such as every minute, and create your own
        custom live dashboard. GetMetricWidgetImage is not available in the Amazon Web Services GovCloud (US) Regions.
        In those Regions, calls to this operation fail. For the list of Amazon CloudWatch features that are not
        available in Amazon Web Services GovCloud (US), see Amazon CloudWatch in Amazon Web Services GovCloud (US). The
        graph you retrieve can include all CloudWatch metric graph features, including metric math and horizontal and
        vertical annotations. There is a limit of 20 transactions per second for this API. Each GetMetricWidgetImage
        action has the following limits: As many as 100 metrics in the graph. Up to 100 KB uncompressed payload.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_metric_widget_image(x_amz_target, request_options=request_options)
        )

    async def list_managed_insight_rules(
        self,
        x_amz_target: XAmzTargetListManagedInsightRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list that contains the number of managed Contributor Insights rules in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken; InvalidParameterValueException; MissingRequiredParameterException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_managed_insight_rules(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Displays the tags associated with a CloudWatch resource. Currently, alarms, dashboards, metric streams and
        Contributor Insights rules support tagging.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource1(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApplicationSignalsListTagsForResourceResponse:
        """Displays the tags associated with a CloudWatch resource. Tags can be assigned to service level objectives.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the CloudWatch resource that you want to view tags for. The
                ARN format of an Application Signals SLO is arn:aws:cloudwatch:Region:account-id:slo:slo-name For more
                information about ARN format, see Resource Types Defined by Amazon CloudWatch in the Amazon Web Services
                General Reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ``error`` is
                ``ApplicationSignalsResourceNotFoundException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource1(resource_arn, request_options=request_options)
        )

    async def list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SyntheticsListTagsForResourceResponse:
        """Displays the tags associated with a canary or group.

        Args:
            resource_arn: The ARN of the canary or group that you want to view tags for. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException InternalFailureException NotFoundException
                TooManyRequestsException ``error`` is ``BadRequestException | NotFoundException | ConflictException |
                TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
                resource_arn, request_options=request_options
            ),
        )

    async def put_composite_alarm(
        self,
        x_amz_target: XAmzTargetPutCompositeAlarmOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a composite alarm. When you create a composite alarm, you specify a rule expression for
        the alarm that takes into account the alarm states of other alarms that you have created. The composite alarm
        goes into ALARM state only if all conditions of the rule are met. The alarms specified in a composite alarm's
        rule expression can include metric alarms and other composite alarms. The rule expression of a composite alarm
        can include as many as 100 underlying alarms. Any single alarm can be included in the rule expressions of as
        many as 150 composite alarms. Using composite alarms can reduce alarm noise. You can create multiple metric
        alarms, and also create a composite alarm and set up alerts only for the composite alarm. For example, you could
        create a composite alarm that goes into ALARM state only when more than one of the underlying metric alarms are
        in ALARM state. Composite alarms can take the following actions: Notify Amazon SNS topics. Invoke Lambda
        functions. Create OpsItems in Systems Manager Ops Center. Create incidents in Systems Manager Incident Manager.
        It is possible to create a loop or cycle of composite alarms, where composite alarm A depends on compos

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_composite_alarm(x_amz_target, request_options=request_options))

    async def put_log_alarm(
        self, x_amz_target: XAmzTargetPutLogAlarmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a log alarm. A log alarm evaluates the results of a CloudWatch Logs scheduled query
        against the configured threshold and comparison operator to determine its state. When you create a log alarm,
        the operation creates a service-managed CloudWatch Logs scheduled query that runs the query string you provide
        on the schedule you configure. Each scheduled query execution returns one or more aggregated values determined
        by the AggregationExpression, and each aggregated value is compared against the alarm Threshold to determine the
        alarm state. The alarm uses M-out-of-N evaluation: if QueryResultsToAlarm out of the most recent
        QueryResultsToEvaluate query results breach the threshold, the alarm transitions to ALARM. Log alarms support
        the alarm states (OK, ALARM, INSUFFICIENT_DATA). Configure transition actions using OKActions, AlarmActions, and
        InsufficientDataActions. If you call this operation with the name of an existing log alarm, the operation
        replaces the previous configuration of that alarm. Permissions To create or update a log alarm, you must have
        the cloudwatch:PutLogAlarm permission. The IAM role specified in ScheduledQueryRoleARN must grant the CloudWatch
        Ala

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ResourceConflict ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_log_alarm(x_amz_target, request_options=request_options))

    async def put_managed_insight_rules(
        self,
        x_amz_target: XAmzTargetPutManagedInsightRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a managed Contributor Insights rule for a specified Amazon Web Services resource. When you enable a
        managed rule, you create a Contributor Insights rule that collects data from Amazon Web Services services. You
        cannot edit these rules with PutInsightRule. The rules can be enabled, disabled, and deleted using
        EnableInsightRules, DisableInsightRules, and DeleteInsightRules. If a previously created managed rule is
        currently disabled, a subsequent call to this API will re-enable it. Use ListManagedInsightRules to describe all
        available rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_managed_insight_rules(x_amz_target, request_options=request_options)
        )

    async def put_metric_alarm2(
        self, x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly
        detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights
        query for an alarm, see Create alarms on Metrics Insights queries. Alarms based on anomaly detection models
        cannot have Auto Scaling actions. When this operation creates an alarm, the alarm state is immediately set to
        INSUFFICIENT_DATA. For PromQL alarms, the alarm state is instead immediately set to OK. The alarm is then
        evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When
        you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous
        configuration of the alarm. If you are an IAM user, you must have Amazon EC2 permissions for some alarm
        operations: The iam:CreateServiceLinkedRole permission for all alarms with EC2 actions The
        iam:CreateServiceLinkedRole permissions to create an alarm with Systems Manager OpsItem or response plan
        actions. The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using
        the PutMetricAlarm API, Clou

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_metric_alarm2(x_amz_target, request_options=request_options))

    async def put_metric_data(
        self, x_amz_target: XAmzTargetPutMetricDataOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Publishes metric data to Amazon CloudWatch. CloudWatch associates the data with the specified metric. If the
        specified metric does not exist, CloudWatch creates the metric. When CloudWatch creates a metric, it can take up
        to fifteen minutes for the metric to appear in calls to ListMetrics. You can publish metrics with associated
        entity data (so that related telemetry can be found and viewed together), or publish metric data by itself. To
        send entity data with your metrics, use the EntityMetricData parameter. To send metrics without entity data, use
        the MetricData parameter. The EntityMetricData structure includes MetricData structures for the metric data. You
        can publish either individual values in the Value field, or arrays of values and the number of times each value
        occurred during the period by using the Values and Counts fields in the MetricData structure. Using the Values
        and Counts method enables you to publish up to 150 values per metric with one PutMetricData request, and
        supports retrieving percentile statistics on this data. Each PutMetricData request is limited to 1 MB in size
        for HTTP POST requests. You can send a payload compressed by gzip. Each request is also limite

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterCombinationException; InvalidParameterValueException;
                MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_metric_data(x_amz_target, request_options=request_options))

    async def set_alarm_state(
        self, x_amz_target: XAmzTargetSetAlarmStateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Temporarily sets the state of an alarm for testing purposes. When the updated state differs from the previous
        value, the action configured for the appropriate state is invoked. For example, if your alarm is configured to
        send an Amazon SNS message when an alarm is triggered, temporarily changing the alarm state to ALARM sends an
        SNS message. Metric alarms returns to their actual state quickly, often within seconds. Because the metric alarm
        state change happens quickly, it is typically only visible in the alarm's History tab in the Amazon CloudWatch
        console or through DescribeAlarmHistory. If you use SetAlarmState on a composite alarm, the composite alarm is
        not guaranteed to return to its actual state. It returns to its actual state only once any of its children
        alarms change state. It is also reevaluated if you update its configuration. If an alarm triggers EC2 Auto
        Scaling policies or application Auto Scaling policies, you must include information in the StateReasonData
        parameter to enable the policy to take the correct action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidFormatFault ResourceNotFound ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_alarm_state(x_amz_target, request_options=request_options))

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Assigns one or more tags (key-value pairs) to the specified CloudWatch resource. Currently, the only
        CloudWatch resources that can be tagged are alarms, dashboards, metric streams and Contributor Insights rules.
        Tags can help you organize and categorize your resources. You can also use them to scope user permissions by
        granting a user permission to access or change only resources with certain tag values. Tags don't have any
        semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the
        TagResource action with an alarm that already has tags. If you specify a new tag key for the alarm, this tag is
        appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with
        the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate as
        many as 50 tags with a CloudWatch resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException ConflictException InternalServiceFault
                InvalidParameterValueException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns one or more tags (key-value pairs) to the specified resource. Both sinks and links can be tagged.
        Tags can help you organize and categorize your resources. You can also use them to scope user permissions by
        granting a user permission to access or change only resources with certain tag values. Tags don't have any
        semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the
        TagResource action with a resource that already has tags. If you specify a new tag key for the alarm, this tag
        is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated
        with the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate
        as many as 50 tags with a resource. Unlike tagging permissions in other Amazon Web Services services, to tag or
        untag links and sinks you must have the oam:ResourceTag permission. The iam:ResourceTag permission does not
        allow you to tag and untag links and sinks.

        Args:
            resource_arn: The ARN of the resource that you're adding tags to. The ARN format of a sink is
                arn:aws:oam:Region:account-id:sink/sink-id The ARN format of a link is
                arn:aws:oam:Region:account-id:link/link-id For more information about ARN format, see CloudWatch Logs
                resources and operations.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException TooManyTagsException; ValidationException ``error`` is
                ``TooManyTagsException | OamResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource1(resource_arn, body=body, request_options=request_options)
        )

    async def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns one or more tags (key-value pairs) to the specified canary or group. Tags can help you organize and
        categorize your resources. You can also use them to scope user permissions, by granting a user permission to
        access or change only resources with certain tag values. Tags don't have any semantic meaning to Amazon Web
        Services and are interpreted strictly as strings of characters. You can use the TagResource action with a
        resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list
        of tags associated with the resource. If you specify a tag key that is already associated with the resource, the
        new tag value that you specify replaces the previous value for that tag. You can associate as many as 50 tags
        with a canary or group.

        Args:
            resource_arn: The ARN of the canary or group that you're adding tags to. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException InternalFailureException NotFoundException
                TooManyRequestsException ``error`` is ``BadRequestException | NotFoundException | ConflictException |
                TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
                resource_arn, body=body, request_options=request_options
            ),
        )

    async def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns one or more tags (key-value pairs) to the specified CloudWatch resource, such as a service level
        objective. Tags can help you organize and categorize your resources. You can also use them to scope user
        permissions by granting a user permission to access or change only resources with certain tag values. Tags don't
        have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can
        use the TagResource action with an alarm that already has tags. If you specify a new tag key for the alarm, this
        tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already
        associated with the alarm, the new tag value that you specify replaces the previous value for that tag. You can
        associate as many as 50 tags with a CloudWatch resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``ApplicationSignalsServiceQuotaExceededException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs(
                body=body, request_options=request_options
            ),
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes one or more tags from the specified resource. Currently, alarms, dashboards, metric streams and
        Contributor Insights rules support tagging.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException ConflictException InternalServiceFault
                InvalidParameterValueException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes one or more tags from the specified resource.

        Args:
            resource_arn: The ARN of the canary or group that you're removing tags from. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            tag_keys: The list of tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException InternalFailureException NotFoundException
                TooManyRequestsException ``error`` is ``BadRequestException | NotFoundException | ConflictException |
                TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
                resource_arn, tag_keys, request_options=request_options
            ),
        )

    async def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes one or more tags from the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ``error`` is
                ``ApplicationSignalsResourceNotFoundException | ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAmazonCloudwatchApiWithRawResponse:
        return self._with_raw_response


class AmazonCloudwatchApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_dataset_kms_key(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateDatasetKmsKeyErrorBody]:
        """Associates an Amazon Web Services Key Management Service (Amazon Web Services KMS) customer managed key with
        the specified dataset. After this operation completes, all data published to the dataset is encrypted at rest
        using the specified KMS key. Callers must have kms:Decrypt permission on the key to read the encrypted data.
        Only the default dataset is supported. The default dataset is implicit for every account in every Region — you
        do not need to create it before calling this operation. You can call AssociateDatasetKmsKey on a dataset that is
        already associated with a KMS key to replace the existing key with a different one. The caller must have
        kms:Decrypt permission on both the current key and the new key. If the currently associated key has been
        deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon CloudWatch
        does not require kms:Decrypt permission on the current key and the rotation proceeds. If the key was only
        disabled, consider re-enabling it instead of rotating, because re-enabling allows Amazon CloudWatch to resume
        decrypting your existing metric data encrypted with that key. The KMS key that you specify must meet all of the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#AssociateDatasetKmsKey"),
            headers=[
                param[XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_dataset_kms_key_error_mapper,
            request_options=request_options,
        )

    def describe_alarm_contributors(
        self,
        x_amz_target: XAmzTargetDescribeAlarmContributorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAlarmContributorsErrorBody]:
        """Returns the information of the current alarm contributors that are in ALARM state. This operation returns
        details about the individual time series that contribute to the alarm's state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeAlarmContributors"),
            headers=[
                param[XAmzTargetDescribeAlarmContributorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_alarm_contributors_error_mapper,
            request_options=request_options,
        )

    def describe_alarm_history(
        self, x_amz_target: XAmzTargetDescribeAlarmHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeAlarmHistoryErrorBody]:
        """Retrieves the history for the specified alarm. You can filter the results by date range or item type. If an
        alarm name is not specified, the histories for either all metric alarms or all composite alarms are returned.
        CloudWatch retains the history of an alarm even if you delete the alarm. To use this operation and return
        information about a composite alarm, you must be signed on with the cloudwatch:DescribeAlarmHistory permission
        that is scoped to *. You can't return information about composite alarms if your cloudwatch:DescribeAlarmHistory
        permission has a narrower scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeAlarmHistory"),
            headers=[
                param[XAmzTargetDescribeAlarmHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_alarm_history_error_mapper,
            request_options=request_options,
        )

    def disable_alarm_actions(
        self, x_amz_target: XAmzTargetDisableAlarmActionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Disables the actions for the specified alarms. When an alarm's actions are disabled, the alarm actions do not
        execute when the alarm state changes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DisableAlarmActions"),
            headers=[
                param[XAmzTargetDisableAlarmActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_dataset_kms_key(
        self,
        x_amz_target: XAmzTargetDisassociateDatasetKmsKeyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateDatasetKmsKeyErrorBody]:
        """Removes the customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key
        association from the specified dataset. After this operation completes, data that you publish to the dataset is
        encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch. Only the default dataset
        is supported. To call this operation, the dataset must currently have a customer managed KMS key associated with
        it. If the dataset has no associated KMS key, the operation fails with ResourceNotFoundException. Amazon
        CloudWatch performs a dry-run kms:Decrypt call on the currently associated key as part of this operation. The
        caller must have kms:Decrypt permission on the currently associated key. If the key is accessible but the caller
        lacks kms:Decrypt permission, the operation fails with AccessDeniedException. If the currently associated key
        has been deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon
        CloudWatch does not require kms:Decrypt permission on that key and the disassociation proceeds. If the key was
        only disabled, consider re-enabling it instead of disassociating, because re-enabling allows Amazon Clo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DisassociateDatasetKmsKey"),
            headers=[
                param[XAmzTargetDisassociateDatasetKmsKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_dataset_kms_key_error_mapper,
            request_options=request_options,
        )

    def enable_alarm_actions(
        self, x_amz_target: XAmzTargetEnableAlarmActionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Enables the actions for the specified alarms.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#EnableAlarmActions"),
            headers=[
                param[XAmzTargetEnableAlarmActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_dataset(
        self, x_amz_target: XAmzTargetGetDatasetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDatasetErrorBody]:
        """Returns information about the specified dataset. This includes its identifier, Amazon Resource Name (ARN),
        and any customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that is
        currently associated with it. Only the default dataset is supported. The default dataset is implicit for every
        account in every Region — you can call GetDataset for it without first creating it. If no customer managed KMS
        key has been associated with the dataset, the response omits the KmsKeyArn field, indicating that data is
        encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch. To associate a customer
        managed KMS key with a dataset, use AssociateDatasetKmsKey. To remove the association, use
        DisassociateDatasetKmsKey.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetDataset"),
            headers=[
                param[XAmzTargetGetDatasetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_dataset_error_mapper,
            request_options=request_options,
        )

    def get_insight_rule_report(
        self, x_amz_target: XAmzTargetGetInsightRuleReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInsightRuleReportErrorBody]:
        """This operation returns the time series data collected by a Contributor Insights rule. The data includes the
        identity and number of contributors to the log group. You can also optionally return one or more statistics
        about each data point in the time series. These statistics can include the following: UniqueContributors -- the
        number of unique contributors for each data point. MaxContributorValue -- the value of the top contributor for
        each data point. The identity of the contributor might change for each data point in the graph. If this rule
        aggregates by COUNT, the top contributor for each data point is the contributor with the most occurrences in
        that period. If the rule aggregates by SUM, the top contributor is the contributor with the highest sum in the
        log field specified by the rule's Value, during that period. SampleCount -- the number of data points matched by
        the rule. Sum -- the sum of the values from all contributors during the time period represented by that data
        point. Minimum -- the minimum value from a single observation during the time period represented by that data
        point. Maximum -- the maximum value from a single observation during the time period represented by

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetInsightRuleReport"),
            headers=[
                param[XAmzTargetGetInsightRuleReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_insight_rule_report_error_mapper,
            request_options=request_options,
        )

    def get_metric_data(
        self, x_amz_target: XAmzTargetGetMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMetricDataErrorBody]:
        """You can use the GetMetricData API to retrieve CloudWatch metric values. The operation can also include a
        CloudWatch Metrics Insights query, and one or more metric math functions. A GetMetricData operation that does
        not include a query can retrieve as many as 500 different metrics in a single request, with a total of as many
        as 100,800 data points. You can also optionally perform metric math expressions on the values of the returned
        statistics, to create new time series that represent new insights into your data. For example, using Lambda
        metrics, you could divide the Errors metric by the Invocations metric to get an error rate time series. For more
        information about metric math expressions, see Metric Math Syntax and Functions in the Amazon CloudWatch User
        Guide. If you include a Metrics Insights query, each GetMetricData operation can include only one query. But the
        same GetMetricData operation can also retrieve other metrics. Metrics Insights queries can query the most recent
        two weeks of metric data. For alarm condition evaluations, Metrics Insights queries can query only the most
        recent three hours of metric data. For more information about Metrics Insights, see Query your metr

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetMetricData"),
            headers=[
                param[XAmzTargetGetMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_metric_data_error_mapper,
            request_options=request_options,
        )

    def get_metric_statistics(
        self, x_amz_target: XAmzTargetGetMetricStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMetricStatisticsErrorBody]:
        """Gets statistics for the specified metric. The maximum number of data points returned from a single call is
        1,440. If you request more than 1,440 data points, CloudWatch returns an error. To reduce the number of data
        points, you can narrow the specified time range and make multiple requests across adjacent time ranges, or you
        can increase the specified period. Data points are not returned in chronological order. CloudWatch aggregates
        data points based on the length of the period that you specify. For example, if you request statistics with a
        one-hour period, CloudWatch aggregates all data points with time stamps that fall within each one-hour period.
        Therefore, the number of values aggregated by CloudWatch is larger than the number of data points returned.
        CloudWatch needs raw data points to calculate percentile statistics. If you publish data using a statistic set
        instead, you can only retrieve percentile statistics for this data if one of the following conditions is true:
        The SampleCount value of the statistic set is 1. The Min and the Max values of the statistic set are equal.
        Percentile statistics are not available for metrics when any of the metric values are negative numbers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetMetricStatistics"),
            headers=[
                param[XAmzTargetGetMetricStatisticsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_metric_statistics_error_mapper,
            request_options=request_options,
        )

    def get_metric_widget_image(
        self, x_amz_target: XAmzTargetGetMetricWidgetImageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """You can use the GetMetricWidgetImage API to retrieve a snapshot graph of one or more Amazon CloudWatch
        metrics as a bitmap image. You can then embed this image into your services and products, such as wiki pages,
        reports, and documents. You could also retrieve images regularly, such as every minute, and create your own
        custom live dashboard. GetMetricWidgetImage is not available in the Amazon Web Services GovCloud (US) Regions.
        In those Regions, calls to this operation fail. For the list of Amazon CloudWatch features that are not
        available in Amazon Web Services GovCloud (US), see Amazon CloudWatch in Amazon Web Services GovCloud (US). The
        graph you retrieve can include all CloudWatch metric graph features, including metric math and horizontal and
        vertical annotations. There is a limit of 20 transactions per second for this API. Each GetMetricWidgetImage
        action has the following limits: As many as 100 metrics in the graph. Up to 100 KB uncompressed payload.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetMetricWidgetImage"),
            headers=[
                param[XAmzTargetGetMetricWidgetImageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_managed_insight_rules(
        self,
        x_amz_target: XAmzTargetListManagedInsightRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListManagedInsightRulesErrorBody]:
        """Returns a list that contains the number of managed Contributor Insights rules in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListManagedInsightRules"),
            headers=[
                param[XAmzTargetListManagedInsightRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_managed_insight_rules_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Displays the tags associated with a CloudWatch resource. Currently, alarms, dashboards, metric streams and
        Contributor Insights rules support tagging.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource1(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApplicationSignalsListTagsForResourceResponse, ListTagsForResource1ErrorBody]:
        """Displays the tags associated with a CloudWatch resource. Tags can be assigned to service level objectives.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the CloudWatch resource that you want to view tags for. The
                ARN format of an Application Signals SLO is arn:aws:cloudwatch:Region:account-id:slo:slo-name For more
                information about ARN format, see Resource Types Defined by Amazon CloudWatch in the Amazon Web Services
                General Reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/tags"),
            query_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ApplicationSignalsListTagsForResourceResponse],
            error_mapper=list_tags_for_resource1_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        SyntheticsListTagsForResourceResponse, ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody
    ]:
        """Displays the tags associated with a canary or group.

        Args:
            resource_arn: The ARN of the canary or group that you want to view tags for. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SyntheticsListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
            request_options=request_options,
        )

    def put_composite_alarm(
        self, x_amz_target: XAmzTargetPutCompositeAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutCompositeAlarmErrorBody]:
        """Creates or updates a composite alarm. When you create a composite alarm, you specify a rule expression for
        the alarm that takes into account the alarm states of other alarms that you have created. The composite alarm
        goes into ALARM state only if all conditions of the rule are met. The alarms specified in a composite alarm's
        rule expression can include metric alarms and other composite alarms. The rule expression of a composite alarm
        can include as many as 100 underlying alarms. Any single alarm can be included in the rule expressions of as
        many as 150 composite alarms. Using composite alarms can reduce alarm noise. You can create multiple metric
        alarms, and also create a composite alarm and set up alerts only for the composite alarm. For example, you could
        create a composite alarm that goes into ALARM state only when more than one of the underlying metric alarms are
        in ALARM state. Composite alarms can take the following actions: Notify Amazon SNS topics. Invoke Lambda
        functions. Create OpsItems in Systems Manager Ops Center. Create incidents in Systems Manager Incident Manager.
        It is possible to create a loop or cycle of composite alarms, where composite alarm A depends on compos

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutCompositeAlarm"),
            headers=[
                param[XAmzTargetPutCompositeAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_composite_alarm_error_mapper,
            request_options=request_options,
        )

    def put_log_alarm(
        self, x_amz_target: XAmzTargetPutLogAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutLogAlarmErrorBody]:
        """Creates or updates a log alarm. A log alarm evaluates the results of a CloudWatch Logs scheduled query
        against the configured threshold and comparison operator to determine its state. When you create a log alarm,
        the operation creates a service-managed CloudWatch Logs scheduled query that runs the query string you provide
        on the schedule you configure. Each scheduled query execution returns one or more aggregated values determined
        by the AggregationExpression, and each aggregated value is compared against the alarm Threshold to determine the
        alarm state. The alarm uses M-out-of-N evaluation: if QueryResultsToAlarm out of the most recent
        QueryResultsToEvaluate query results breach the threshold, the alarm transitions to ALARM. Log alarms support
        the alarm states (OK, ALARM, INSUFFICIENT_DATA). Configure transition actions using OKActions, AlarmActions, and
        InsufficientDataActions. If you call this operation with the name of an existing log alarm, the operation
        replaces the previous configuration of that alarm. Permissions To create or update a log alarm, you must have
        the cloudwatch:PutLogAlarm permission. The IAM role specified in ScheduledQueryRoleARN must grant the CloudWatch
        Ala

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutLogAlarm"),
            headers=[
                param[XAmzTargetPutLogAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_log_alarm_error_mapper,
            request_options=request_options,
        )

    def put_managed_insight_rules(
        self,
        x_amz_target: XAmzTargetPutManagedInsightRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutManagedInsightRulesErrorBody]:
        """Creates a managed Contributor Insights rule for a specified Amazon Web Services resource. When you enable a
        managed rule, you create a Contributor Insights rule that collects data from Amazon Web Services services. You
        cannot edit these rules with PutInsightRule. The rules can be enabled, disabled, and deleted using
        EnableInsightRules, DisableInsightRules, and DeleteInsightRules. If a previously created managed rule is
        currently disabled, a subsequent call to this API will re-enable it. Use ListManagedInsightRules to describe all
        available rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutManagedInsightRules"),
            headers=[
                param[XAmzTargetPutManagedInsightRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_managed_insight_rules_error_mapper,
            request_options=request_options,
        )

    def put_metric_alarm2(
        self, x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricAlarm2ErrorBody]:
        """Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly
        detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights
        query for an alarm, see Create alarms on Metrics Insights queries. Alarms based on anomaly detection models
        cannot have Auto Scaling actions. When this operation creates an alarm, the alarm state is immediately set to
        INSUFFICIENT_DATA. For PromQL alarms, the alarm state is instead immediately set to OK. The alarm is then
        evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When
        you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous
        configuration of the alarm. If you are an IAM user, you must have Amazon EC2 permissions for some alarm
        operations: The iam:CreateServiceLinkedRole permission for all alarms with EC2 actions The
        iam:CreateServiceLinkedRole permissions to create an alarm with Systems Manager OpsItem or response plan
        actions. The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using
        the PutMetricAlarm API, Clou

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutMetricAlarm"),
            headers=[
                param[XAmzTargetPutMetricAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_metric_alarm2_error_mapper,
            request_options=request_options,
        )

    def put_metric_data(
        self, x_amz_target: XAmzTargetPutMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricDataErrorBody]:
        """Publishes metric data to Amazon CloudWatch. CloudWatch associates the data with the specified metric. If the
        specified metric does not exist, CloudWatch creates the metric. When CloudWatch creates a metric, it can take up
        to fifteen minutes for the metric to appear in calls to ListMetrics. You can publish metrics with associated
        entity data (so that related telemetry can be found and viewed together), or publish metric data by itself. To
        send entity data with your metrics, use the EntityMetricData parameter. To send metrics without entity data, use
        the MetricData parameter. The EntityMetricData structure includes MetricData structures for the metric data. You
        can publish either individual values in the Value field, or arrays of values and the number of times each value
        occurred during the period by using the Values and Counts fields in the MetricData structure. Using the Values
        and Counts method enables you to publish up to 150 values per metric with one PutMetricData request, and
        supports retrieving percentile statistics on this data. Each PutMetricData request is limited to 1 MB in size
        for HTTP POST requests. You can send a payload compressed by gzip. Each request is also limite

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutMetricData"),
            headers=[
                param[XAmzTargetPutMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_metric_data_error_mapper,
            request_options=request_options,
        )

    def set_alarm_state(
        self, x_amz_target: XAmzTargetSetAlarmStateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetAlarmStateErrorBody]:
        """Temporarily sets the state of an alarm for testing purposes. When the updated state differs from the previous
        value, the action configured for the appropriate state is invoked. For example, if your alarm is configured to
        send an Amazon SNS message when an alarm is triggered, temporarily changing the alarm state to ALARM sends an
        SNS message. Metric alarms returns to their actual state quickly, often within seconds. Because the metric alarm
        state change happens quickly, it is typically only visible in the alarm's History tab in the Amazon CloudWatch
        console or through DescribeAlarmHistory. If you use SetAlarmState on a composite alarm, the composite alarm is
        not guaranteed to return to its actual state. It returns to its actual state only once any of its children
        alarms change state. It is also reevaluated if you update its configuration. If an alarm triggers EC2 Auto
        Scaling policies or application Auto Scaling policies, you must include information in the StateReasonData
        parameter to enable the policy to take the correct action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#SetAlarmState"),
            headers=[
                param[XAmzTargetSetAlarmStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_alarm_state_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified CloudWatch resource. Currently, the only
        CloudWatch resources that can be tagged are alarms, dashboards, metric streams and Contributor Insights rules.
        Tags can help you organize and categorize your resources. You can also use them to scope user permissions by
        granting a user permission to access or change only resources with certain tag values. Tags don't have any
        semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the
        TagResource action with an alarm that already has tags. If you specify a new tag key for the alarm, this tag is
        appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with
        the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate as
        many as 50 tags with a CloudWatch resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource1ErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified resource. Both sinks and links can be tagged.
        Tags can help you organize and categorize your resources. You can also use them to scope user permissions by
        granting a user permission to access or change only resources with certain tag values. Tags don't have any
        semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the
        TagResource action with a resource that already has tags. If you specify a new tag key for the alarm, this tag
        is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated
        with the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate
        as many as 50 tags with a resource. Unlike tagging permissions in other Amazon Web Services services, to tag or
        untag links and sinks you must have the oam:ResourceTag permission. The iam:ResourceTag permission does not
        allow you to tag and untag links and sinks.

        Args:
            resource_arn: The ARN of the resource that you're adding tags to. The ARN format of a sink is
                arn:aws:oam:Region:account-id:sink/sink-id The ARN format of a link is
                arn:aws:oam:Region:account-id:link/link-id For more information about ARN format, see CloudWatch Logs
                resources and operations.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.tertiary("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource1_error_mapper,
            request_options=request_options,
        )

    def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified canary or group. Tags can help you organize and
        categorize your resources. You can also use them to scope user permissions, by granting a user permission to
        access or change only resources with certain tag values. Tags don't have any semantic meaning to Amazon Web
        Services and are interpreted strictly as strings of characters. You can use the TagResource action with a
        resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list
        of tags associated with the resource. If you specify a tag key that is already associated with the resource, the
        new tag value that you specify replaces the previous value for that tag. You can associate as many as 50 tags
        with a canary or group.

        Args:
            resource_arn: The ARN of the canary or group that you're adding tags to. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
            request_options=request_options,
        )

    def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified CloudWatch resource, such as a service level
        objective. Tags can help you organize and categorize your resources. You can also use them to scope user
        permissions by granting a user permission to access or change only resources with certain tag values. Tags don't
        have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can
        use the TagResource action with an alarm that already has tags. If you specify a new tag key for the alarm, this
        tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already
        associated with the alarm, the new tag value that you specify replaces the previous value for that tag. You can
        associate as many as 50 tags with a CloudWatch resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/tag-resource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagResourceRequest | TagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes one or more tags from the specified resource. Currently, alarms, dashboards, metric streams and
        Contributor Insights rules support tagging.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]:
        """Removes one or more tags from the specified resource.

        Args:
            resource_arn: The ARN of the canary or group that you're removing tags from. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            tag_keys: The list of tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
            request_options=request_options,
        )

    def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody]:
        """Removes one or more tags from the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/untag-resource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagResourceRequest | UntagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error_mapper,
            request_options=request_options,
        )


class AsyncAmazonCloudwatchApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_dataset_kms_key(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateDatasetKmsKeyErrorBody]:
        """Associates an Amazon Web Services Key Management Service (Amazon Web Services KMS) customer managed key with
        the specified dataset. After this operation completes, all data published to the dataset is encrypted at rest
        using the specified KMS key. Callers must have kms:Decrypt permission on the key to read the encrypted data.
        Only the default dataset is supported. The default dataset is implicit for every account in every Region — you
        do not need to create it before calling this operation. You can call AssociateDatasetKmsKey on a dataset that is
        already associated with a KMS key to replace the existing key with a different one. The caller must have
        kms:Decrypt permission on both the current key and the new key. If the currently associated key has been
        deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon CloudWatch
        does not require kms:Decrypt permission on the current key and the rotation proceeds. If the key was only
        disabled, consider re-enabling it instead of rotating, because re-enabling allows Amazon CloudWatch to resume
        decrypting your existing metric data encrypted with that key. The KMS key that you specify must meet all of the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#AssociateDatasetKmsKey"),
            headers=[
                param[XAmzTargetAmazonCloudWatchAmazonCloudwatchApiApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_dataset_kms_key_error_mapper,
            request_options=request_options,
        )

    async def describe_alarm_contributors(
        self,
        x_amz_target: XAmzTargetDescribeAlarmContributorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAlarmContributorsErrorBody]:
        """Returns the information of the current alarm contributors that are in ALARM state. This operation returns
        details about the individual time series that contribute to the alarm's state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeAlarmContributors"),
            headers=[
                param[XAmzTargetDescribeAlarmContributorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_alarm_contributors_error_mapper,
            request_options=request_options,
        )

    async def describe_alarm_history(
        self,
        x_amz_target: XAmzTargetDescribeAlarmHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAlarmHistoryErrorBody]:
        """Retrieves the history for the specified alarm. You can filter the results by date range or item type. If an
        alarm name is not specified, the histories for either all metric alarms or all composite alarms are returned.
        CloudWatch retains the history of an alarm even if you delete the alarm. To use this operation and return
        information about a composite alarm, you must be signed on with the cloudwatch:DescribeAlarmHistory permission
        that is scoped to *. You can't return information about composite alarms if your cloudwatch:DescribeAlarmHistory
        permission has a narrower scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeAlarmHistory"),
            headers=[
                param[XAmzTargetDescribeAlarmHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_alarm_history_error_mapper,
            request_options=request_options,
        )

    async def disable_alarm_actions(
        self,
        x_amz_target: XAmzTargetDisableAlarmActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables the actions for the specified alarms. When an alarm's actions are disabled, the alarm actions do not
        execute when the alarm state changes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DisableAlarmActions"),
            headers=[
                param[XAmzTargetDisableAlarmActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_dataset_kms_key(
        self,
        x_amz_target: XAmzTargetDisassociateDatasetKmsKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateDatasetKmsKeyErrorBody]:
        """Removes the customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key
        association from the specified dataset. After this operation completes, data that you publish to the dataset is
        encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch. Only the default dataset
        is supported. To call this operation, the dataset must currently have a customer managed KMS key associated with
        it. If the dataset has no associated KMS key, the operation fails with ResourceNotFoundException. Amazon
        CloudWatch performs a dry-run kms:Decrypt call on the currently associated key as part of this operation. The
        caller must have kms:Decrypt permission on the currently associated key. If the key is accessible but the caller
        lacks kms:Decrypt permission, the operation fails with AccessDeniedException. If the currently associated key
        has been deleted, is scheduled for deletion, is pending import, is unavailable, or has been disabled, Amazon
        CloudWatch does not require kms:Decrypt permission on that key and the disassociation proceeds. If the key was
        only disabled, consider re-enabling it instead of disassociating, because re-enabling allows Amazon Clo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DisassociateDatasetKmsKey"),
            headers=[
                param[XAmzTargetDisassociateDatasetKmsKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_dataset_kms_key_error_mapper,
            request_options=request_options,
        )

    async def enable_alarm_actions(
        self,
        x_amz_target: XAmzTargetEnableAlarmActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables the actions for the specified alarms.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#EnableAlarmActions"),
            headers=[
                param[XAmzTargetEnableAlarmActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_dataset(
        self, x_amz_target: XAmzTargetGetDatasetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDatasetErrorBody]:
        """Returns information about the specified dataset. This includes its identifier, Amazon Resource Name (ARN),
        and any customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that is
        currently associated with it. Only the default dataset is supported. The default dataset is implicit for every
        account in every Region — you can call GetDataset for it without first creating it. If no customer managed KMS
        key has been associated with the dataset, the response omits the KmsKeyArn field, indicating that data is
        encrypted at rest using an Amazon Web Services owned key managed by Amazon CloudWatch. To associate a customer
        managed KMS key with a dataset, use AssociateDatasetKmsKey. To remove the association, use
        DisassociateDatasetKmsKey.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetDataset"),
            headers=[
                param[XAmzTargetGetDatasetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_dataset_error_mapper,
            request_options=request_options,
        )

    async def get_insight_rule_report(
        self,
        x_amz_target: XAmzTargetGetInsightRuleReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInsightRuleReportErrorBody]:
        """This operation returns the time series data collected by a Contributor Insights rule. The data includes the
        identity and number of contributors to the log group. You can also optionally return one or more statistics
        about each data point in the time series. These statistics can include the following: UniqueContributors -- the
        number of unique contributors for each data point. MaxContributorValue -- the value of the top contributor for
        each data point. The identity of the contributor might change for each data point in the graph. If this rule
        aggregates by COUNT, the top contributor for each data point is the contributor with the most occurrences in
        that period. If the rule aggregates by SUM, the top contributor is the contributor with the highest sum in the
        log field specified by the rule's Value, during that period. SampleCount -- the number of data points matched by
        the rule. Sum -- the sum of the values from all contributors during the time period represented by that data
        point. Minimum -- the minimum value from a single observation during the time period represented by that data
        point. Maximum -- the maximum value from a single observation during the time period represented by

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetInsightRuleReport"),
            headers=[
                param[XAmzTargetGetInsightRuleReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_insight_rule_report_error_mapper,
            request_options=request_options,
        )

    async def get_metric_data(
        self, x_amz_target: XAmzTargetGetMetricDataOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMetricDataErrorBody]:
        """You can use the GetMetricData API to retrieve CloudWatch metric values. The operation can also include a
        CloudWatch Metrics Insights query, and one or more metric math functions. A GetMetricData operation that does
        not include a query can retrieve as many as 500 different metrics in a single request, with a total of as many
        as 100,800 data points. You can also optionally perform metric math expressions on the values of the returned
        statistics, to create new time series that represent new insights into your data. For example, using Lambda
        metrics, you could divide the Errors metric by the Invocations metric to get an error rate time series. For more
        information about metric math expressions, see Metric Math Syntax and Functions in the Amazon CloudWatch User
        Guide. If you include a Metrics Insights query, each GetMetricData operation can include only one query. But the
        same GetMetricData operation can also retrieve other metrics. Metrics Insights queries can query the most recent
        two weeks of metric data. For alarm condition evaluations, Metrics Insights queries can query only the most
        recent three hours of metric data. For more information about Metrics Insights, see Query your metr

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetMetricData"),
            headers=[
                param[XAmzTargetGetMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_metric_data_error_mapper,
            request_options=request_options,
        )

    async def get_metric_statistics(
        self,
        x_amz_target: XAmzTargetGetMetricStatisticsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetMetricStatisticsErrorBody]:
        """Gets statistics for the specified metric. The maximum number of data points returned from a single call is
        1,440. If you request more than 1,440 data points, CloudWatch returns an error. To reduce the number of data
        points, you can narrow the specified time range and make multiple requests across adjacent time ranges, or you
        can increase the specified period. Data points are not returned in chronological order. CloudWatch aggregates
        data points based on the length of the period that you specify. For example, if you request statistics with a
        one-hour period, CloudWatch aggregates all data points with time stamps that fall within each one-hour period.
        Therefore, the number of values aggregated by CloudWatch is larger than the number of data points returned.
        CloudWatch needs raw data points to calculate percentile statistics. If you publish data using a statistic set
        instead, you can only retrieve percentile statistics for this data if one of the following conditions is true:
        The SampleCount value of the statistic set is 1. The Min and the Max values of the statistic set are equal.
        Percentile statistics are not available for metrics when any of the metric values are negative numbers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetMetricStatistics"),
            headers=[
                param[XAmzTargetGetMetricStatisticsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_metric_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_metric_widget_image(
        self,
        x_amz_target: XAmzTargetGetMetricWidgetImageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """You can use the GetMetricWidgetImage API to retrieve a snapshot graph of one or more Amazon CloudWatch
        metrics as a bitmap image. You can then embed this image into your services and products, such as wiki pages,
        reports, and documents. You could also retrieve images regularly, such as every minute, and create your own
        custom live dashboard. GetMetricWidgetImage is not available in the Amazon Web Services GovCloud (US) Regions.
        In those Regions, calls to this operation fail. For the list of Amazon CloudWatch features that are not
        available in Amazon Web Services GovCloud (US), see Amazon CloudWatch in Amazon Web Services GovCloud (US). The
        graph you retrieve can include all CloudWatch metric graph features, including metric math and horizontal and
        vertical annotations. There is a limit of 20 transactions per second for this API. Each GetMetricWidgetImage
        action has the following limits: As many as 100 metrics in the graph. Up to 100 KB uncompressed payload.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetMetricWidgetImage"),
            headers=[
                param[XAmzTargetGetMetricWidgetImageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_managed_insight_rules(
        self,
        x_amz_target: XAmzTargetListManagedInsightRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListManagedInsightRulesErrorBody]:
        """Returns a list that contains the number of managed Contributor Insights rules in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListManagedInsightRules"),
            headers=[
                param[XAmzTargetListManagedInsightRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_managed_insight_rules_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Displays the tags associated with a CloudWatch resource. Currently, alarms, dashboards, metric streams and
        Contributor Insights rules support tagging.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource1(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApplicationSignalsListTagsForResourceResponse, ListTagsForResource1ErrorBody]:
        """Displays the tags associated with a CloudWatch resource. Tags can be assigned to service level objectives.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the CloudWatch resource that you want to view tags for. The
                ARN format of an Application Signals SLO is arn:aws:cloudwatch:Region:account-id:slo:slo-name For more
                information about ARN format, see Resource Types Defined by Amazon CloudWatch in the Amazon Web Services
                General Reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/tags"),
            query_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ApplicationSignalsListTagsForResourceResponse],
            error_mapper=list_tags_for_resource1_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        SyntheticsListTagsForResourceResponse, ListTagsForResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody
    ]:
        """Displays the tags associated with a canary or group.

        Args:
            resource_arn: The ARN of the canary or group that you want to view tags for. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SyntheticsListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
            request_options=request_options,
        )

    async def put_composite_alarm(
        self,
        x_amz_target: XAmzTargetPutCompositeAlarmOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutCompositeAlarmErrorBody]:
        """Creates or updates a composite alarm. When you create a composite alarm, you specify a rule expression for
        the alarm that takes into account the alarm states of other alarms that you have created. The composite alarm
        goes into ALARM state only if all conditions of the rule are met. The alarms specified in a composite alarm's
        rule expression can include metric alarms and other composite alarms. The rule expression of a composite alarm
        can include as many as 100 underlying alarms. Any single alarm can be included in the rule expressions of as
        many as 150 composite alarms. Using composite alarms can reduce alarm noise. You can create multiple metric
        alarms, and also create a composite alarm and set up alerts only for the composite alarm. For example, you could
        create a composite alarm that goes into ALARM state only when more than one of the underlying metric alarms are
        in ALARM state. Composite alarms can take the following actions: Notify Amazon SNS topics. Invoke Lambda
        functions. Create OpsItems in Systems Manager Ops Center. Create incidents in Systems Manager Incident Manager.
        It is possible to create a loop or cycle of composite alarms, where composite alarm A depends on compos

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutCompositeAlarm"),
            headers=[
                param[XAmzTargetPutCompositeAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_composite_alarm_error_mapper,
            request_options=request_options,
        )

    async def put_log_alarm(
        self, x_amz_target: XAmzTargetPutLogAlarmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutLogAlarmErrorBody]:
        """Creates or updates a log alarm. A log alarm evaluates the results of a CloudWatch Logs scheduled query
        against the configured threshold and comparison operator to determine its state. When you create a log alarm,
        the operation creates a service-managed CloudWatch Logs scheduled query that runs the query string you provide
        on the schedule you configure. Each scheduled query execution returns one or more aggregated values determined
        by the AggregationExpression, and each aggregated value is compared against the alarm Threshold to determine the
        alarm state. The alarm uses M-out-of-N evaluation: if QueryResultsToAlarm out of the most recent
        QueryResultsToEvaluate query results breach the threshold, the alarm transitions to ALARM. Log alarms support
        the alarm states (OK, ALARM, INSUFFICIENT_DATA). Configure transition actions using OKActions, AlarmActions, and
        InsufficientDataActions. If you call this operation with the name of an existing log alarm, the operation
        replaces the previous configuration of that alarm. Permissions To create or update a log alarm, you must have
        the cloudwatch:PutLogAlarm permission. The IAM role specified in ScheduledQueryRoleARN must grant the CloudWatch
        Ala

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutLogAlarm"),
            headers=[
                param[XAmzTargetPutLogAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_log_alarm_error_mapper,
            request_options=request_options,
        )

    async def put_managed_insight_rules(
        self,
        x_amz_target: XAmzTargetPutManagedInsightRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutManagedInsightRulesErrorBody]:
        """Creates a managed Contributor Insights rule for a specified Amazon Web Services resource. When you enable a
        managed rule, you create a Contributor Insights rule that collects data from Amazon Web Services services. You
        cannot edit these rules with PutInsightRule. The rules can be enabled, disabled, and deleted using
        EnableInsightRules, DisableInsightRules, and DeleteInsightRules. If a previously created managed rule is
        currently disabled, a subsequent call to this API will re-enable it. Use ListManagedInsightRules to describe all
        available rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutManagedInsightRules"),
            headers=[
                param[XAmzTargetPutManagedInsightRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_managed_insight_rules_error_mapper,
            request_options=request_options,
        )

    async def put_metric_alarm2(
        self, x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricAlarm2ErrorBody]:
        """Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly
        detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights
        query for an alarm, see Create alarms on Metrics Insights queries. Alarms based on anomaly detection models
        cannot have Auto Scaling actions. When this operation creates an alarm, the alarm state is immediately set to
        INSUFFICIENT_DATA. For PromQL alarms, the alarm state is instead immediately set to OK. The alarm is then
        evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When
        you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous
        configuration of the alarm. If you are an IAM user, you must have Amazon EC2 permissions for some alarm
        operations: The iam:CreateServiceLinkedRole permission for all alarms with EC2 actions The
        iam:CreateServiceLinkedRole permissions to create an alarm with Systems Manager OpsItem or response plan
        actions. The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using
        the PutMetricAlarm API, Clou

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutMetricAlarm"),
            headers=[
                param[XAmzTargetPutMetricAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_metric_alarm2_error_mapper,
            request_options=request_options,
        )

    async def put_metric_data(
        self, x_amz_target: XAmzTargetPutMetricDataOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricDataErrorBody]:
        """Publishes metric data to Amazon CloudWatch. CloudWatch associates the data with the specified metric. If the
        specified metric does not exist, CloudWatch creates the metric. When CloudWatch creates a metric, it can take up
        to fifteen minutes for the metric to appear in calls to ListMetrics. You can publish metrics with associated
        entity data (so that related telemetry can be found and viewed together), or publish metric data by itself. To
        send entity data with your metrics, use the EntityMetricData parameter. To send metrics without entity data, use
        the MetricData parameter. The EntityMetricData structure includes MetricData structures for the metric data. You
        can publish either individual values in the Value field, or arrays of values and the number of times each value
        occurred during the period by using the Values and Counts fields in the MetricData structure. Using the Values
        and Counts method enables you to publish up to 150 values per metric with one PutMetricData request, and
        supports retrieving percentile statistics on this data. Each PutMetricData request is limited to 1 MB in size
        for HTTP POST requests. You can send a payload compressed by gzip. Each request is also limite

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutMetricData"),
            headers=[
                param[XAmzTargetPutMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_metric_data_error_mapper,
            request_options=request_options,
        )

    async def set_alarm_state(
        self, x_amz_target: XAmzTargetSetAlarmStateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetAlarmStateErrorBody]:
        """Temporarily sets the state of an alarm for testing purposes. When the updated state differs from the previous
        value, the action configured for the appropriate state is invoked. For example, if your alarm is configured to
        send an Amazon SNS message when an alarm is triggered, temporarily changing the alarm state to ALARM sends an
        SNS message. Metric alarms returns to their actual state quickly, often within seconds. Because the metric alarm
        state change happens quickly, it is typically only visible in the alarm's History tab in the Amazon CloudWatch
        console or through DescribeAlarmHistory. If you use SetAlarmState on a composite alarm, the composite alarm is
        not guaranteed to return to its actual state. It returns to its actual state only once any of its children
        alarms change state. It is also reevaluated if you update its configuration. If an alarm triggers EC2 Auto
        Scaling policies or application Auto Scaling policies, you must include information in the StateReasonData
        parameter to enable the policy to take the correct action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#SetAlarmState"),
            headers=[
                param[XAmzTargetSetAlarmStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_alarm_state_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified CloudWatch resource. Currently, the only
        CloudWatch resources that can be tagged are alarms, dashboards, metric streams and Contributor Insights rules.
        Tags can help you organize and categorize your resources. You can also use them to scope user permissions by
        granting a user permission to access or change only resources with certain tag values. Tags don't have any
        semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the
        TagResource action with an alarm that already has tags. If you specify a new tag key for the alarm, this tag is
        appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with
        the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate as
        many as 50 tags with a CloudWatch resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource1ErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified resource. Both sinks and links can be tagged.
        Tags can help you organize and categorize your resources. You can also use them to scope user permissions by
        granting a user permission to access or change only resources with certain tag values. Tags don't have any
        semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the
        TagResource action with a resource that already has tags. If you specify a new tag key for the alarm, this tag
        is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated
        with the alarm, the new tag value that you specify replaces the previous value for that tag. You can associate
        as many as 50 tags with a resource. Unlike tagging permissions in other Amazon Web Services services, to tag or
        untag links and sinks you must have the oam:ResourceTag permission. The iam:ResourceTag permission does not
        allow you to tag and untag links and sinks.

        Args:
            resource_arn: The ARN of the resource that you're adding tags to. The ARN format of a sink is
                arn:aws:oam:Region:account-id:sink/sink-id The ARN format of a link is
                arn:aws:oam:Region:account-id:link/link-id For more information about ARN format, see CloudWatch Logs
                resources and operations.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.tertiary("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource1_error_mapper,
            request_options=request_options,
        )

    async def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified canary or group. Tags can help you organize and
        categorize your resources. You can also use them to scope user permissions, by granting a user permission to
        access or change only resources with certain tag values. Tags don't have any semantic meaning to Amazon Web
        Services and are interpreted strictly as strings of characters. You can use the TagResource action with a
        resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list
        of tags associated with the resource. If you specify a tag key that is already associated with the resource, the
        new tag value that you specify replaces the previous value for that tag. You can associate as many as 50 tags
        with a canary or group.

        Args:
            resource_arn: The ARN of the canary or group that you're adding tags to. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
            request_options=request_options,
        )

    async def tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs(
        self,
        *,
        body: TagResourceRequest | TagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAmazonCloudWatchAmazonCloudwatchApiApiVariantLlulzsErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified CloudWatch resource, such as a service level
        objective. Tags can help you organize and categorize your resources. You can also use them to scope user
        permissions by granting a user permission to access or change only resources with certain tag values. Tags don't
        have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can
        use the TagResource action with an alarm that already has tags. If you specify a new tag key for the alarm, this
        tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already
        associated with the alarm, the new tag value that you specify replaces the previous value for that tag. You can
        associate as many as 50 tags with a CloudWatch resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/tag-resource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagResourceRequest | TagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_variant_llulzs_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes one or more tags from the specified resource. Currently, alarms, dashboards, metric streams and
        Contributor Insights rules support tagging.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiErrorBody]:
        """Removes one or more tags from the specified resource.

        Args:
            resource_arn: The ARN of the canary or group that you're removing tags from. The ARN format of a canary is
                arn:aws:synthetics:Region:account-id:canary:canary-name . The ARN format of a group is
                arn:aws:synthetics:Region:account-id:group:group-name
            tag_keys: The list of tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_error_mapper,
            request_options=request_options,
        )

    async def untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post(
        self,
        *,
        body: UntagResourceRequest | UntagResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceAmazonCloudWatchAmazonCloudwatchApiApiPostErrorBody]:
        """Removes one or more tags from the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/untag-resource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagResourceRequest | UntagResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_amazon_cloud_watch_amazon_cloudwatch_api_api_post_error_mapper,
            request_options=request_options,
        )
