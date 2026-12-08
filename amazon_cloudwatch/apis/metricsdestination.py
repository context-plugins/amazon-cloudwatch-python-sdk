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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_rum_metrics_destination_error import (
    DeleteRumMetricsDestinationErrorBody,
    delete_rum_metrics_destination_error_mapper,
)
from ..errors.list_rum_metrics_destinations_error import (
    ListRumMetricsDestinationsErrorBody,
    list_rum_metrics_destinations_error_mapper,
)
from ..errors.put_rum_metrics_destination_error import (
    PutRumMetricsDestinationErrorBody,
    put_rum_metrics_destination_error_mapper,
)
from ..models.list_rum_metrics_destinations_response import ListRumMetricsDestinationsResponse
from ..models.rummetrics_metricsdestination_request import (
    RummetricsMetricsdestinationRequest,
    RummetricsMetricsdestinationRequestDict,
)
from ..server.server import Server


class Metricsdestination:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetricsdestinationWithRawResponse(client, server, auth)

    def delete_rum_metrics_destination(
        self,
        app_monitor_name: str,
        destination: str,
        *,
        destination_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a destination for CloudWatch RUM extended metrics, so that the specified app monitor stops sending
        extended metrics to that destination.

        Args:
            app_monitor_name: The name of the app monitor that is sending metrics to the destination that you want to
                delete.
            destination: The type of destination to delete. Valid values are CloudWatch and Evidently.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to
                the destination to delete.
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
            self._with_raw_response.delete_rum_metrics_destination(
                app_monitor_name, destination, destination_arn=destination_arn, request_options=request_options
            ),
        )

    def list_rum_metrics_destinations(
        self,
        app_monitor_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRumMetricsDestinationsResponse:
        """Returns a list of destinations that you have created to receive RUM extended metrics, for the specified app
        monitor. For more information about extended metrics, see AddRumMetrics.

        Args:
            app_monitor_name: The name of the app monitor associated with the destinations that you want to retrieve.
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
            self._with_raw_response.list_rum_metrics_destinations(
                app_monitor_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def put_rum_metrics_destination(
        self,
        app_monitor_name: str,
        *,
        body: RummetricsMetricsdestinationRequest | RummetricsMetricsdestinationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates or updates a destination to receive extended metrics from CloudWatch RUM. You can send extended
        metrics to CloudWatch or to a CloudWatch Evidently experiment. For more information about extended metrics, see
        BatchCreateRumMetricDefinitions.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that will send the metrics.
            body: The request body.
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
            self._with_raw_response.put_rum_metrics_destination(
                app_monitor_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MetricsdestinationWithRawResponse:
        return self._with_raw_response


class AsyncMetricsdestination:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetricsdestinationWithRawResponse(client, server, auth)

    async def delete_rum_metrics_destination(
        self,
        app_monitor_name: str,
        destination: str,
        *,
        destination_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a destination for CloudWatch RUM extended metrics, so that the specified app monitor stops sending
        extended metrics to that destination.

        Args:
            app_monitor_name: The name of the app monitor that is sending metrics to the destination that you want to
                delete.
            destination: The type of destination to delete. Valid values are CloudWatch and Evidently.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to
                the destination to delete.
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
            await self._with_raw_response.delete_rum_metrics_destination(
                app_monitor_name, destination, destination_arn=destination_arn, request_options=request_options
            ),
        )

    async def list_rum_metrics_destinations(
        self,
        app_monitor_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRumMetricsDestinationsResponse:
        """Returns a list of destinations that you have created to receive RUM extended metrics, for the specified app
        monitor. For more information about extended metrics, see AddRumMetrics.

        Args:
            app_monitor_name: The name of the app monitor associated with the destinations that you want to retrieve.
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
            await self._with_raw_response.list_rum_metrics_destinations(
                app_monitor_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def put_rum_metrics_destination(
        self,
        app_monitor_name: str,
        *,
        body: RummetricsMetricsdestinationRequest | RummetricsMetricsdestinationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates or updates a destination to receive extended metrics from CloudWatch RUM. You can send extended
        metrics to CloudWatch or to a CloudWatch Evidently experiment. For more information about extended metrics, see
        BatchCreateRumMetricDefinitions.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that will send the metrics.
            body: The request body.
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
            await self._with_raw_response.put_rum_metrics_destination(
                app_monitor_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMetricsdestinationWithRawResponse:
        return self._with_raw_response


class MetricsdestinationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_rum_metrics_destination(
        self,
        app_monitor_name: str,
        destination: str,
        *,
        destination_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteRumMetricsDestinationErrorBody]:
        """Deletes a destination for CloudWatch RUM extended metrics, so that the specified app monitor stops sending
        extended metrics to that destination.

        Args:
            app_monitor_name: The name of the app monitor that is sending metrics to the destination that you want to
                delete.
            destination: The type of destination to delete. Valid values are CloudWatch and Evidently.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to
                the destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api(
                "/rummetrics/{AppMonitorName}/metricsdestination"
            ),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            query_params=[param[str]("destination", destination), param[str | None]("destinationArn", destination_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_rum_metrics_destination_error_mapper,
            request_options=request_options,
        )

    def list_rum_metrics_destinations(
        self,
        app_monitor_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRumMetricsDestinationsResponse, ListRumMetricsDestinationsErrorBody]:
        """Returns a list of destinations that you have created to receive RUM extended metrics, for the specified app
        monitor. For more information about extended metrics, see AddRumMetrics.

        Args:
            app_monitor_name: The name of the app monitor associated with the destinations that you want to retrieve.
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
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api(
                "/rummetrics/{AppMonitorName}/metricsdestination"
            ),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRumMetricsDestinationsResponse],
            error_mapper=list_rum_metrics_destinations_error_mapper,
            request_options=request_options,
        )

    def put_rum_metrics_destination(
        self,
        app_monitor_name: str,
        *,
        body: RummetricsMetricsdestinationRequest | RummetricsMetricsdestinationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutRumMetricsDestinationErrorBody]:
        """Creates or updates a destination to receive extended metrics from CloudWatch RUM. You can send extended
        metrics to CloudWatch or to a CloudWatch Evidently experiment. For more information about extended metrics, see
        BatchCreateRumMetricDefinitions.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that will send the metrics.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api(
                "/rummetrics/{AppMonitorName}/metricsdestination"
            ),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RummetricsMetricsdestinationRequest | RummetricsMetricsdestinationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_rum_metrics_destination_error_mapper,
            request_options=request_options,
        )


class AsyncMetricsdestinationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_rum_metrics_destination(
        self,
        app_monitor_name: str,
        destination: str,
        *,
        destination_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteRumMetricsDestinationErrorBody]:
        """Deletes a destination for CloudWatch RUM extended metrics, so that the specified app monitor stops sending
        extended metrics to that destination.

        Args:
            app_monitor_name: The name of the app monitor that is sending metrics to the destination that you want to
                delete.
            destination: The type of destination to delete. Valid values are CloudWatch and Evidently.
            destination_arn: This parameter is required if Destination is Evidently. If Destination is CloudWatch, do
                not use this parameter. This parameter specifies the ARN of the Evidently experiment that corresponds to
                the destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api(
                "/rummetrics/{AppMonitorName}/metricsdestination"
            ),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            query_params=[param[str]("destination", destination), param[str | None]("destinationArn", destination_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_rum_metrics_destination_error_mapper,
            request_options=request_options,
        )

    async def list_rum_metrics_destinations(
        self,
        app_monitor_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRumMetricsDestinationsResponse, ListRumMetricsDestinationsErrorBody]:
        """Returns a list of destinations that you have created to receive RUM extended metrics, for the specified app
        monitor. For more information about extended metrics, see AddRumMetrics.

        Args:
            app_monitor_name: The name of the app monitor associated with the destinations that you want to retrieve.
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
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api(
                "/rummetrics/{AppMonitorName}/metricsdestination"
            ),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRumMetricsDestinationsResponse],
            error_mapper=list_rum_metrics_destinations_error_mapper,
            request_options=request_options,
        )

    async def put_rum_metrics_destination(
        self,
        app_monitor_name: str,
        *,
        body: RummetricsMetricsdestinationRequest | RummetricsMetricsdestinationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutRumMetricsDestinationErrorBody]:
        """Creates or updates a destination to receive extended metrics from CloudWatch RUM. You can send extended
        metrics to CloudWatch or to a CloudWatch Evidently experiment. For more information about extended metrics, see
        BatchCreateRumMetricDefinitions.

        Args:
            app_monitor_name: The name of the CloudWatch RUM app monitor that will send the metrics.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api(
                "/rummetrics/{AppMonitorName}/metricsdestination"
            ),
            path_params=[param[str]("AppMonitorName", app_monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RummetricsMetricsdestinationRequest | RummetricsMetricsdestinationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_rum_metrics_destination_error_mapper,
            request_options=request_options,
        )
