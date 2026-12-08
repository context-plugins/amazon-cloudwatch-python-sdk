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
from ..errors.batch_create_rum_metric_definitions_error import (
    BatchCreateRumMetricDefinitionsErrorBody,
    batch_create_rum_metric_definitions_error_mapper,
)
from ..errors.batch_delete_rum_metric_definitions_error import (
    BatchDeleteRumMetricDefinitionsErrorBody,
    batch_delete_rum_metric_definitions_error_mapper,
)
from ..errors.batch_get_rum_metric_definitions_error import (
    BatchGetRumMetricDefinitionsErrorBody,
    batch_get_rum_metric_definitions_error_mapper,
)
from ..errors.get_metric_data2_error import GetMetricData2ErrorBody, get_metric_data2_error_mapper
from ..errors.get_metric_statistics2_error import GetMetricStatistics2ErrorBody, get_metric_statistics2_error_mapper
from ..errors.list_metrics_error import ListMetricsErrorBody, list_metrics_error_mapper
from ..errors.put_metric_data2_error import PutMetricData2ErrorBody, put_metric_data2_error_mapper
from ..errors.update_rum_metric_definition_error import (
    UpdateRumMetricDefinitionErrorBody,
    update_rum_metric_definition_error_mapper,
)
from ..models.batch_create_rum_metric_definitions_response import BatchCreateRumMetricDefinitionsResponse
from ..models.batch_delete_rum_metric_definitions_response import BatchDeleteRumMetricDefinitionsResponse
from ..models.batch_get_rum_metric_definitions_response import BatchGetRumMetricDefinitionsResponse
from ..models.enums.x_amz_target_amazon_cloud_watch_metrics_api import XAmzTargetAmazonCloudWatchMetricsApiOrStr
from ..models.enums.x_amz_target_get_metric_data import XAmzTargetGetMetricDataOrStr
from ..models.enums.x_amz_target_get_metric_statistics import XAmzTargetGetMetricStatisticsOrStr
from ..models.enums.x_amz_target_put_metric_data import XAmzTargetPutMetricDataOrStr
from ..models.rummetrics_metrics_request import RummetricsMetricsRequest, RummetricsMetricsRequestDict
from ..models.rummetrics_metrics_request_update_rum_metric_definition import (
    RummetricsMetricsRequestUpdateRumMetricDefinition,
    RummetricsMetricsRequestUpdateRumMetricDefinitionDict,
)
from ..server.server import Server


class Metrics:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetricsWithRawResponse(client, server, auth)

    def batch_create_rum_metric_definitions(
        self,
        app_monitor_name: str,
        *,
        body: RummetricsMetricsRequest | RummetricsMetricsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchCreateRumMetricDefinitionsResponse:
        """Specifies the extended metrics and custom metrics that you want a CloudWatch RUM app monitor to send to a
        destination. Valid destinations include CloudWatch and Evidently. By default, RUM app monitors send some metrics
        to CloudWatch. These default metrics are listed in CloudWatch metrics that you can collect with CloudWatch RUM.
        In addition to these default metrics, you can choose to send extended metrics, custom metrics, or both. Extended
        metrics let you send metrics with additional dimensions that aren't included in the default metrics. You can
        also send extended metrics to both Evidently and CloudWatch. The valid dimension names for the additional
        dimensions for extended metrics are BrowserName, CountryCode, DeviceType, FileType, OSName, and PageId. For more
        information, see Extended metrics that you can send to CloudWatch and CloudWatch Evidently. Custom metrics are
        metrics that you define. You can send custom metrics to CloudWatch. CloudWatch Evidently, or both. With custom
        metrics, you can use any metric name and namespace. To derive the metrics, you can use any custom events,
        built-in events, custom attributes, or default attributes. You can't send custom metrics to the AWS/

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is to send the metrics.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``RumValidationException | RumServiceQuotaExceededException | RumAccessDeniedException |
                RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.batch_create_rum_metric_definitions(
                app_monitor_name, body=body, request_options=request_options
            ),
        )

    def batch_delete_rum_metric_definitions(
        self,
        app_monitor_name: str,
        destination: str,
        metric_definition_ids: list[str],
        *,
        destination_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteRumMetricDefinitionsResponse:
        """Removes the specified metrics from being sent to an extended metrics destination. If some metric definition
        IDs specified in a BatchDeleteRumMetricDefinitions operations are not valid, those metric definitions fail and
        return errors, but all valid metric definition IDs in the same operation are still deleted. The maximum number
        of metric definitions that you can specify in one BatchDeleteRumMetricDefinitions operation is 200.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is sending these metrics.
            destination: Defines the destination where you want to stop sending the specified metrics. Valid values are
                CloudWatch and Evidently. If you specify Evidently, you must also specify the ARN of the
                CloudWatchEvidently experiment that is to be the destination and an IAM role that has permission to
                write to the experiment.
            metric_definition_ids: An array of structures which define the metrics that you want to stop sending.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that was receiving
                the metrics that are being deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException
                | RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException
                | RawError``."""
        return unwrap(
            self._with_raw_response.batch_delete_rum_metric_definitions(
                app_monitor_name,
                destination,
                metric_definition_ids,
                destination_arn=destination_arn,
                request_options=request_options,
            ),
        )

    def batch_get_rum_metric_definitions(
        self,
        app_monitor_name: str,
        destination: str,
        *,
        destination_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetRumMetricDefinitionsResponse:
        """Retrieves the list of metrics and dimensions that a RUM app monitor is sending to a single destination.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is sending the metrics.
            destination: The type of destination that you want to view metrics for. Valid values are CloudWatch and
                Evidently.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to
                the destination.
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100. To retrieve the remaining results, make another call with the returned NextToken
                value.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``RumValidationException | RumAccessDeniedException | RumResourceNotFoundException |
                RumInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_rum_metric_definitions(
                app_monitor_name,
                destination,
                destination_arn=destination_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_metric_data2(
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
        return unwrap(self._with_raw_response.get_metric_data2(x_amz_target, request_options=request_options))

    def get_metric_statistics2(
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
        return unwrap(self._with_raw_response.get_metric_statistics2(x_amz_target, request_options=request_options))

    def list_metrics(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """List the specified metrics. You can use the returned metrics with GetMetricData or GetMetricStatistics to get
        statistical data. Up to 500 results are returned for any one call. To retrieve additional results, use the
        returned token with subsequent calls. After you create a metric, allow up to 15 minutes for the metric to
        appear. To see metric statistics sooner, use GetMetricData or GetMetricStatistics. If you are using CloudWatch
        cross-account observability, you can use this operation in a monitoring account and view metrics from the linked
        source accounts. For more information, see CloudWatch cross-account observability. ListMetrics doesn't return
        information about metrics if those metrics haven't reported data in the past two weeks. To retrieve those
        metrics, use GetMetricData or GetMetricStatistics.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_metrics(x_amz_target, request_options=request_options))

    def put_metric_data2(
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
        return unwrap(self._with_raw_response.put_metric_data2(x_amz_target, request_options=request_options))

    def update_rum_metric_definition(
        self,
        app_monitor_name: str,
        *,
        body: (
            RummetricsMetricsRequestUpdateRumMetricDefinition
            | RummetricsMetricsRequestUpdateRumMetricDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Modifies one existing metric definition for CloudWatch RUM extended metrics. For more information about
        extended metrics, see BatchCreateRumMetricsDefinitions.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that sends these metrics.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``RumValidationException | RumServiceQuotaExceededException | RumAccessDeniedException |
                RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_rum_metric_definition(
                app_monitor_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MetricsWithRawResponse:
        return self._with_raw_response


class AsyncMetrics:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetricsWithRawResponse(client, server, auth)

    async def batch_create_rum_metric_definitions(
        self,
        app_monitor_name: str,
        *,
        body: RummetricsMetricsRequest | RummetricsMetricsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchCreateRumMetricDefinitionsResponse:
        """Specifies the extended metrics and custom metrics that you want a CloudWatch RUM app monitor to send to a
        destination. Valid destinations include CloudWatch and Evidently. By default, RUM app monitors send some metrics
        to CloudWatch. These default metrics are listed in CloudWatch metrics that you can collect with CloudWatch RUM.
        In addition to these default metrics, you can choose to send extended metrics, custom metrics, or both. Extended
        metrics let you send metrics with additional dimensions that aren't included in the default metrics. You can
        also send extended metrics to both Evidently and CloudWatch. The valid dimension names for the additional
        dimensions for extended metrics are BrowserName, CountryCode, DeviceType, FileType, OSName, and PageId. For more
        information, see Extended metrics that you can send to CloudWatch and CloudWatch Evidently. Custom metrics are
        metrics that you define. You can send custom metrics to CloudWatch. CloudWatch Evidently, or both. With custom
        metrics, you can use any metric name and namespace. To derive the metrics, you can use any custom events,
        built-in events, custom attributes, or default attributes. You can't send custom metrics to the AWS/

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is to send the metrics.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``RumValidationException | RumServiceQuotaExceededException | RumAccessDeniedException |
                RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.batch_create_rum_metric_definitions(
                app_monitor_name, body=body, request_options=request_options
            ),
        )

    async def batch_delete_rum_metric_definitions(
        self,
        app_monitor_name: str,
        destination: str,
        metric_definition_ids: list[str],
        *,
        destination_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteRumMetricDefinitionsResponse:
        """Removes the specified metrics from being sent to an extended metrics destination. If some metric definition
        IDs specified in a BatchDeleteRumMetricDefinitions operations are not valid, those metric definitions fail and
        return errors, but all valid metric definition IDs in the same operation are still deleted. The maximum number
        of metric definitions that you can specify in one BatchDeleteRumMetricDefinitions operation is 200.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is sending these metrics.
            destination: Defines the destination where you want to stop sending the specified metrics. Valid values are
                CloudWatch and Evidently. If you specify Evidently, you must also specify the ARN of the
                CloudWatchEvidently experiment that is to be the destination and an IAM role that has permission to
                write to the experiment.
            metric_definition_ids: An array of structures which define the metrics that you want to stop sending.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that was receiving
                the metrics that are being deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException
                | RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_rum_metric_definitions(
                app_monitor_name,
                destination,
                metric_definition_ids,
                destination_arn=destination_arn,
                request_options=request_options,
            ),
        )

    async def batch_get_rum_metric_definitions(
        self,
        app_monitor_name: str,
        destination: str,
        *,
        destination_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetRumMetricDefinitionsResponse:
        """Retrieves the list of metrics and dimensions that a RUM app monitor is sending to a single destination.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is sending the metrics.
            destination: The type of destination that you want to view metrics for. Valid values are CloudWatch and
                Evidently.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to
                the destination.
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100. To retrieve the remaining results, make another call with the returned NextToken
                value.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``RumValidationException | RumAccessDeniedException | RumResourceNotFoundException |
                RumInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_rum_metric_definitions(
                app_monitor_name,
                destination,
                destination_arn=destination_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_metric_data2(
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
        return unwrap(await self._with_raw_response.get_metric_data2(x_amz_target, request_options=request_options))

    async def get_metric_statistics2(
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
            await self._with_raw_response.get_metric_statistics2(x_amz_target, request_options=request_options)
        )

    async def list_metrics(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List the specified metrics. You can use the returned metrics with GetMetricData or GetMetricStatistics to get
        statistical data. Up to 500 results are returned for any one call. To retrieve additional results, use the
        returned token with subsequent calls. After you create a metric, allow up to 15 minutes for the metric to
        appear. To see metric statistics sooner, use GetMetricData or GetMetricStatistics. If you are using CloudWatch
        cross-account observability, you can use this operation in a monitoring account and view metrics from the linked
        source accounts. For more information, see CloudWatch cross-account observability. ListMetrics doesn't return
        information about metrics if those metrics haven't reported data in the past two weeks. To retrieve those
        metrics, use GetMetricData or GetMetricStatistics.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_metrics(x_amz_target, request_options=request_options))

    async def put_metric_data2(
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
        return unwrap(await self._with_raw_response.put_metric_data2(x_amz_target, request_options=request_options))

    async def update_rum_metric_definition(
        self,
        app_monitor_name: str,
        *,
        body: (
            RummetricsMetricsRequestUpdateRumMetricDefinition
            | RummetricsMetricsRequestUpdateRumMetricDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Modifies one existing metric definition for CloudWatch RUM extended metrics. For more information about
        extended metrics, see BatchCreateRumMetricsDefinitions.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that sends these metrics.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``RumValidationException | RumServiceQuotaExceededException | RumAccessDeniedException |
                RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_rum_metric_definition(
                app_monitor_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMetricsWithRawResponse:
        return self._with_raw_response


class MetricsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_create_rum_metric_definitions(
        self,
        app_monitor_name: str,
        *,
        body: RummetricsMetricsRequest | RummetricsMetricsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchCreateRumMetricDefinitionsResponse, BatchCreateRumMetricDefinitionsErrorBody]:
        """Specifies the extended metrics and custom metrics that you want a CloudWatch RUM app monitor to send to a
        destination. Valid destinations include CloudWatch and Evidently. By default, RUM app monitors send some metrics
        to CloudWatch. These default metrics are listed in CloudWatch metrics that you can collect with CloudWatch RUM.
        In addition to these default metrics, you can choose to send extended metrics, custom metrics, or both. Extended
        metrics let you send metrics with additional dimensions that aren't included in the default metrics. You can
        also send extended metrics to both Evidently and CloudWatch. The valid dimension names for the additional
        dimensions for extended metrics are BrowserName, CountryCode, DeviceType, FileType, OSName, and PageId. For more
        information, see Extended metrics that you can send to CloudWatch and CloudWatch Evidently. Custom metrics are
        metrics that you define. You can send custom metrics to CloudWatch. CloudWatch Evidently, or both. With custom
        metrics, you can use any metric name and namespace. To derive the metrics, you can use any custom events,
        built-in events, custom attributes, or default attributes. You can't send custom metrics to the AWS/

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is to send the metrics.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/rummetrics/{AppMonitorName}/metrics"),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RummetricsMetricsRequest | RummetricsMetricsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchCreateRumMetricDefinitionsResponse],
            error_mapper=batch_create_rum_metric_definitions_error_mapper,
            request_options=request_options,
        )

    def batch_delete_rum_metric_definitions(
        self,
        app_monitor_name: str,
        destination: str,
        metric_definition_ids: list[str],
        *,
        destination_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteRumMetricDefinitionsResponse, BatchDeleteRumMetricDefinitionsErrorBody]:
        """Removes the specified metrics from being sent to an extended metrics destination. If some metric definition
        IDs specified in a BatchDeleteRumMetricDefinitions operations are not valid, those metric definitions fail and
        return errors, but all valid metric definition IDs in the same operation are still deleted. The maximum number
        of metric definitions that you can specify in one BatchDeleteRumMetricDefinitions operation is 200.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is sending these metrics.
            destination: Defines the destination where you want to stop sending the specified metrics. Valid values are
                CloudWatch and Evidently. If you specify Evidently, you must also specify the ARN of the
                CloudWatchEvidently experiment that is to be the destination and an IAM role that has permission to
                write to the experiment.
            metric_definition_ids: An array of structures which define the metrics that you want to stop sending.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that was receiving
                the metrics that are being deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/rummetrics/{AppMonitorName}/metrics"),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            query_params=[
                param[str]("destination", destination),
                param[list[str]]("metricDefinitionIds", metric_definition_ids),
                param[str | None]("destinationArn", destination_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteRumMetricDefinitionsResponse],
            error_mapper=batch_delete_rum_metric_definitions_error_mapper,
            request_options=request_options,
        )

    def batch_get_rum_metric_definitions(
        self,
        app_monitor_name: str,
        destination: str,
        *,
        destination_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetRumMetricDefinitionsResponse, BatchGetRumMetricDefinitionsErrorBody]:
        """Retrieves the list of metrics and dimensions that a RUM app monitor is sending to a single destination.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is sending the metrics.
            destination: The type of destination that you want to view metrics for. Valid values are CloudWatch and
                Evidently.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to
                the destination.
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100. To retrieve the remaining results, make another call with the returned NextToken
                value.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/rummetrics/{AppMonitorName}/metrics"),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            query_params=[
                param[str]("destination", destination),
                param[str | None]("destinationArn", destination_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetRumMetricDefinitionsResponse],
            error_mapper=batch_get_rum_metric_definitions_error_mapper,
            request_options=request_options,
        )

    def get_metric_data2(
        self, x_amz_target: XAmzTargetGetMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMetricData2ErrorBody]:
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
            error_mapper=get_metric_data2_error_mapper,
            request_options=request_options,
        )

    def get_metric_statistics2(
        self, x_amz_target: XAmzTargetGetMetricStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMetricStatistics2ErrorBody]:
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
            error_mapper=get_metric_statistics2_error_mapper,
            request_options=request_options,
        )

    def list_metrics(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListMetricsErrorBody]:
        """List the specified metrics. You can use the returned metrics with GetMetricData or GetMetricStatistics to get
        statistical data. Up to 500 results are returned for any one call. To retrieve additional results, use the
        returned token with subsequent calls. After you create a metric, allow up to 15 minutes for the metric to
        appear. To see metric statistics sooner, use GetMetricData or GetMetricStatistics. If you are using CloudWatch
        cross-account observability, you can use this operation in a monitoring account and view metrics from the linked
        source accounts. For more information, see CloudWatch cross-account observability. ListMetrics doesn't return
        information about metrics if those metrics haven't reported data in the past two weeks. To retrieve those
        metrics, use GetMetricData or GetMetricStatistics.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListMetrics"),
            headers=[
                param[XAmzTargetAmazonCloudWatchMetricsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_metrics_error_mapper,
            request_options=request_options,
        )

    def put_metric_data2(
        self, x_amz_target: XAmzTargetPutMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricData2ErrorBody]:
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
            error_mapper=put_metric_data2_error_mapper,
            request_options=request_options,
        )

    def update_rum_metric_definition(
        self,
        app_monitor_name: str,
        *,
        body: (
            RummetricsMetricsRequestUpdateRumMetricDefinition
            | RummetricsMetricsRequestUpdateRumMetricDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateRumMetricDefinitionErrorBody]:
        """Modifies one existing metric definition for CloudWatch RUM extended metrics. For more information about
        extended metrics, see BatchCreateRumMetricsDefinitions.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that sends these metrics.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/rummetrics/{AppMonitorName}/metrics"),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RummetricsMetricsRequestUpdateRumMetricDefinition
                    | RummetricsMetricsRequestUpdateRumMetricDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_rum_metric_definition_error_mapper,
            request_options=request_options,
        )


class AsyncMetricsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_create_rum_metric_definitions(
        self,
        app_monitor_name: str,
        *,
        body: RummetricsMetricsRequest | RummetricsMetricsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchCreateRumMetricDefinitionsResponse, BatchCreateRumMetricDefinitionsErrorBody]:
        """Specifies the extended metrics and custom metrics that you want a CloudWatch RUM app monitor to send to a
        destination. Valid destinations include CloudWatch and Evidently. By default, RUM app monitors send some metrics
        to CloudWatch. These default metrics are listed in CloudWatch metrics that you can collect with CloudWatch RUM.
        In addition to these default metrics, you can choose to send extended metrics, custom metrics, or both. Extended
        metrics let you send metrics with additional dimensions that aren't included in the default metrics. You can
        also send extended metrics to both Evidently and CloudWatch. The valid dimension names for the additional
        dimensions for extended metrics are BrowserName, CountryCode, DeviceType, FileType, OSName, and PageId. For more
        information, see Extended metrics that you can send to CloudWatch and CloudWatch Evidently. Custom metrics are
        metrics that you define. You can send custom metrics to CloudWatch. CloudWatch Evidently, or both. With custom
        metrics, you can use any metric name and namespace. To derive the metrics, you can use any custom events,
        built-in events, custom attributes, or default attributes. You can't send custom metrics to the AWS/

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is to send the metrics.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/rummetrics/{AppMonitorName}/metrics"),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RummetricsMetricsRequest | RummetricsMetricsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchCreateRumMetricDefinitionsResponse],
            error_mapper=batch_create_rum_metric_definitions_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_rum_metric_definitions(
        self,
        app_monitor_name: str,
        destination: str,
        metric_definition_ids: list[str],
        *,
        destination_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteRumMetricDefinitionsResponse, BatchDeleteRumMetricDefinitionsErrorBody]:
        """Removes the specified metrics from being sent to an extended metrics destination. If some metric definition
        IDs specified in a BatchDeleteRumMetricDefinitions operations are not valid, those metric definitions fail and
        return errors, but all valid metric definition IDs in the same operation are still deleted. The maximum number
        of metric definitions that you can specify in one BatchDeleteRumMetricDefinitions operation is 200.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is sending these metrics.
            destination: Defines the destination where you want to stop sending the specified metrics. Valid values are
                CloudWatch and Evidently. If you specify Evidently, you must also specify the ARN of the
                CloudWatchEvidently experiment that is to be the destination and an IAM role that has permission to
                write to the experiment.
            metric_definition_ids: An array of structures which define the metrics that you want to stop sending.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that was receiving
                the metrics that are being deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/rummetrics/{AppMonitorName}/metrics"),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            query_params=[
                param[str]("destination", destination),
                param[list[str]]("metricDefinitionIds", metric_definition_ids),
                param[str | None]("destinationArn", destination_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteRumMetricDefinitionsResponse],
            error_mapper=batch_delete_rum_metric_definitions_error_mapper,
            request_options=request_options,
        )

    async def batch_get_rum_metric_definitions(
        self,
        app_monitor_name: str,
        destination: str,
        *,
        destination_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetRumMetricDefinitionsResponse, BatchGetRumMetricDefinitionsErrorBody]:
        """Retrieves the list of metrics and dimensions that a RUM app monitor is sending to a single destination.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that is sending the metrics.
            destination: The type of destination that you want to view metrics for. Valid values are CloudWatch and
                Evidently.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to
                the destination.
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100. To retrieve the remaining results, make another call with the returned NextToken
                value.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/rummetrics/{AppMonitorName}/metrics"),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            query_params=[
                param[str]("destination", destination),
                param[str | None]("destinationArn", destination_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetRumMetricDefinitionsResponse],
            error_mapper=batch_get_rum_metric_definitions_error_mapper,
            request_options=request_options,
        )

    async def get_metric_data2(
        self, x_amz_target: XAmzTargetGetMetricDataOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMetricData2ErrorBody]:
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
            error_mapper=get_metric_data2_error_mapper,
            request_options=request_options,
        )

    async def get_metric_statistics2(
        self,
        x_amz_target: XAmzTargetGetMetricStatisticsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetMetricStatistics2ErrorBody]:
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
            error_mapper=get_metric_statistics2_error_mapper,
            request_options=request_options,
        )

    async def list_metrics(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListMetricsErrorBody]:
        """List the specified metrics. You can use the returned metrics with GetMetricData or GetMetricStatistics to get
        statistical data. Up to 500 results are returned for any one call. To retrieve additional results, use the
        returned token with subsequent calls. After you create a metric, allow up to 15 minutes for the metric to
        appear. To see metric statistics sooner, use GetMetricData or GetMetricStatistics. If you are using CloudWatch
        cross-account observability, you can use this operation in a monitoring account and view metrics from the linked
        source accounts. For more information, see CloudWatch cross-account observability. ListMetrics doesn't return
        information about metrics if those metrics haven't reported data in the past two weeks. To retrieve those
        metrics, use GetMetricData or GetMetricStatistics.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListMetrics"),
            headers=[
                param[XAmzTargetAmazonCloudWatchMetricsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_metrics_error_mapper,
            request_options=request_options,
        )

    async def put_metric_data2(
        self, x_amz_target: XAmzTargetPutMetricDataOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricData2ErrorBody]:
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
            error_mapper=put_metric_data2_error_mapper,
            request_options=request_options,
        )

    async def update_rum_metric_definition(
        self,
        app_monitor_name: str,
        *,
        body: (
            RummetricsMetricsRequestUpdateRumMetricDefinition
            | RummetricsMetricsRequestUpdateRumMetricDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateRumMetricDefinitionErrorBody]:
        """Modifies one existing metric definition for CloudWatch RUM extended metrics. For more information about
        extended metrics, see BatchCreateRumMetricsDefinitions.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that sends these metrics.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/rummetrics/{AppMonitorName}/metrics"),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RummetricsMetricsRequestUpdateRumMetricDefinition
                    | RummetricsMetricsRequestUpdateRumMetricDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_rum_metric_definition_error_mapper,
            request_options=request_options,
        )
