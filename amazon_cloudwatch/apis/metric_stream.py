from __future__ import annotations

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
    empty_response,
    param,
    unwrap,
)
from ..errors.delete_metric_stream_error import DeleteMetricStreamErrorBody, delete_metric_stream_error_mapper
from ..errors.get_metric_stream_error import GetMetricStreamErrorBody, get_metric_stream_error_mapper
from ..errors.list_metric_streams_error import ListMetricStreamsErrorBody, list_metric_streams_error_mapper
from ..errors.put_metric_stream_error import PutMetricStreamErrorBody, put_metric_stream_error_mapper
from ..errors.start_metric_streams_error import StartMetricStreamsErrorBody, start_metric_streams_error_mapper
from ..errors.stop_metric_streams_error import StopMetricStreamsErrorBody, stop_metric_streams_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_metric_stream_api import (
    XAmzTargetAmazonCloudWatchMetricStreamApiOrStr,
)
from ..models.enums.x_amz_target_get_metric_stream import XAmzTargetGetMetricStreamOrStr
from ..models.enums.x_amz_target_list_metric_streams import XAmzTargetListMetricStreamsOrStr
from ..models.enums.x_amz_target_put_metric_stream import XAmzTargetPutMetricStreamOrStr
from ..models.enums.x_amz_target_start_metric_streams import XAmzTargetStartMetricStreamsOrStr
from ..models.enums.x_amz_target_stop_metric_streams import XAmzTargetStopMetricStreamsOrStr
from ..server.server import Server


class MetricStream:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetricStreamWithRawResponse(client, server, auth)

    def delete_metric_stream(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricStreamApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes the metric stream that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException; MissingRequiredParameterException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.delete_metric_stream(x_amz_target, request_options=request_options))

    def get_metric_stream(
        self, x_amz_target: XAmzTargetGetMetricStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the metric stream that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterCombinationException; InvalidParameterValueException;
                MissingRequiredParameterException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_metric_stream(x_amz_target, request_options=request_options))

    def list_metric_streams(
        self, x_amz_target: XAmzTargetListMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of metric streams in this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidNextToken; InvalidParameterValueException;
                MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_metric_streams(x_amz_target, request_options=request_options))

    def put_metric_stream(
        self, x_amz_target: XAmzTargetPutMetricStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a metric stream. Metric streams can automatically stream CloudWatch metrics to Amazon Web
        Services destinations, including Amazon S3, and to many third-party solutions. For more information, see Using
        Metric Streams. To create a metric stream, you must be signed in to an account that has the iam:PassRole
        permission and either the CloudWatchFullAccess policy or the cloudwatch:PutMetricStream permission. When you
        create or update a metric stream, you choose one of the following: Stream metrics from all metric namespaces in
        the account. Stream metrics from all metric namespaces in the account, except for the namespaces that you list
        in ExcludeFilters. Stream metrics from only the metric namespaces that you list in IncludeFilters. By default, a
        metric stream always sends the MAX, MIN, SUM, and SAMPLECOUNT statistics for each metric that is streamed. You
        can use the StatisticsConfigurations parameter to have the metric stream send additional statistics in the
        stream. Streaming additional statistics incurs additional costs. For more information, see Amazon CloudWatch
        Pricing. When you use PutMetricStream to create a new metric stream, the stream is created in the runni

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InternalServiceFault InvalidParameterCombinationException;
                InvalidParameterValueException; MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_metric_stream(x_amz_target, request_options=request_options))

    def start_metric_streams(
        self, x_amz_target: XAmzTargetStartMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts the streaming of metrics for one or more of your metric streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException; MissingRequiredParameterException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.start_metric_streams(x_amz_target, request_options=request_options))

    def stop_metric_streams(
        self, x_amz_target: XAmzTargetStopMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops the streaming of metrics for one or more of your metric streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException; MissingRequiredParameterException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.stop_metric_streams(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> MetricStreamWithRawResponse:
        return self._with_raw_response


class AsyncMetricStream:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetricStreamWithRawResponse(client, server, auth)

    async def delete_metric_stream(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricStreamApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes the metric stream that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException; MissingRequiredParameterException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_metric_stream(x_amz_target, request_options=request_options))

    async def get_metric_stream(
        self, x_amz_target: XAmzTargetGetMetricStreamOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the metric stream that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterCombinationException; InvalidParameterValueException;
                MissingRequiredParameterException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_metric_stream(x_amz_target, request_options=request_options))

    async def list_metric_streams(
        self,
        x_amz_target: XAmzTargetListMetricStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of metric streams in this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidNextToken; InvalidParameterValueException;
                MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_metric_streams(x_amz_target, request_options=request_options))

    async def put_metric_stream(
        self, x_amz_target: XAmzTargetPutMetricStreamOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a metric stream. Metric streams can automatically stream CloudWatch metrics to Amazon Web
        Services destinations, including Amazon S3, and to many third-party solutions. For more information, see Using
        Metric Streams. To create a metric stream, you must be signed in to an account that has the iam:PassRole
        permission and either the CloudWatchFullAccess policy or the cloudwatch:PutMetricStream permission. When you
        create or update a metric stream, you choose one of the following: Stream metrics from all metric namespaces in
        the account. Stream metrics from all metric namespaces in the account, except for the namespaces that you list
        in ExcludeFilters. Stream metrics from only the metric namespaces that you list in IncludeFilters. By default, a
        metric stream always sends the MAX, MIN, SUM, and SAMPLECOUNT statistics for each metric that is streamed. You
        can use the StatisticsConfigurations parameter to have the metric stream send additional statistics in the
        stream. Streaming additional statistics incurs additional costs. For more information, see Amazon CloudWatch
        Pricing. When you use PutMetricStream to create a new metric stream, the stream is created in the runni

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InternalServiceFault InvalidParameterCombinationException;
                InvalidParameterValueException; MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_metric_stream(x_amz_target, request_options=request_options))

    async def start_metric_streams(
        self,
        x_amz_target: XAmzTargetStartMetricStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the streaming of metrics for one or more of your metric streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException; MissingRequiredParameterException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.start_metric_streams(x_amz_target, request_options=request_options))

    async def stop_metric_streams(
        self,
        x_amz_target: XAmzTargetStopMetricStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops the streaming of metrics for one or more of your metric streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException; MissingRequiredParameterException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_metric_streams(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMetricStreamWithRawResponse:
        return self._with_raw_response


class MetricStreamWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_metric_stream(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricStreamApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteMetricStreamErrorBody]:
        """Permanently deletes the metric stream that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteMetricStream"),
            headers=[
                param[XAmzTargetAmazonCloudWatchMetricStreamApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_metric_stream_error_mapper,
            request_options=request_options,
        )

    def get_metric_stream(
        self, x_amz_target: XAmzTargetGetMetricStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMetricStreamErrorBody]:
        """Returns information about the metric stream that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetMetricStream"),
            headers=[
                param[XAmzTargetGetMetricStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_metric_stream_error_mapper,
            request_options=request_options,
        )

    def list_metric_streams(
        self, x_amz_target: XAmzTargetListMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListMetricStreamsErrorBody]:
        """Returns a list of metric streams in this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListMetricStreams"),
            headers=[
                param[XAmzTargetListMetricStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_metric_streams_error_mapper,
            request_options=request_options,
        )

    def put_metric_stream(
        self, x_amz_target: XAmzTargetPutMetricStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricStreamErrorBody]:
        """Creates or updates a metric stream. Metric streams can automatically stream CloudWatch metrics to Amazon Web
        Services destinations, including Amazon S3, and to many third-party solutions. For more information, see Using
        Metric Streams. To create a metric stream, you must be signed in to an account that has the iam:PassRole
        permission and either the CloudWatchFullAccess policy or the cloudwatch:PutMetricStream permission. When you
        create or update a metric stream, you choose one of the following: Stream metrics from all metric namespaces in
        the account. Stream metrics from all metric namespaces in the account, except for the namespaces that you list
        in ExcludeFilters. Stream metrics from only the metric namespaces that you list in IncludeFilters. By default, a
        metric stream always sends the MAX, MIN, SUM, and SAMPLECOUNT statistics for each metric that is streamed. You
        can use the StatisticsConfigurations parameter to have the metric stream send additional statistics in the
        stream. Streaming additional statistics incurs additional costs. For more information, see Amazon CloudWatch
        Pricing. When you use PutMetricStream to create a new metric stream, the stream is created in the runni

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutMetricStream"),
            headers=[
                param[XAmzTargetPutMetricStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_metric_stream_error_mapper,
            request_options=request_options,
        )

    def start_metric_streams(
        self, x_amz_target: XAmzTargetStartMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartMetricStreamsErrorBody]:
        """Starts the streaming of metrics for one or more of your metric streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#StartMetricStreams"),
            headers=[
                param[XAmzTargetStartMetricStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_metric_streams_error_mapper,
            request_options=request_options,
        )

    def stop_metric_streams(
        self, x_amz_target: XAmzTargetStopMetricStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopMetricStreamsErrorBody]:
        """Stops the streaming of metrics for one or more of your metric streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#StopMetricStreams"),
            headers=[
                param[XAmzTargetStopMetricStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_metric_streams_error_mapper,
            request_options=request_options,
        )


class AsyncMetricStreamWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_metric_stream(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricStreamApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteMetricStreamErrorBody]:
        """Permanently deletes the metric stream that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteMetricStream"),
            headers=[
                param[XAmzTargetAmazonCloudWatchMetricStreamApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_metric_stream_error_mapper,
            request_options=request_options,
        )

    async def get_metric_stream(
        self, x_amz_target: XAmzTargetGetMetricStreamOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMetricStreamErrorBody]:
        """Returns information about the metric stream that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetMetricStream"),
            headers=[
                param[XAmzTargetGetMetricStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_metric_stream_error_mapper,
            request_options=request_options,
        )

    async def list_metric_streams(
        self,
        x_amz_target: XAmzTargetListMetricStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListMetricStreamsErrorBody]:
        """Returns a list of metric streams in this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListMetricStreams"),
            headers=[
                param[XAmzTargetListMetricStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_metric_streams_error_mapper,
            request_options=request_options,
        )

    async def put_metric_stream(
        self, x_amz_target: XAmzTargetPutMetricStreamOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricStreamErrorBody]:
        """Creates or updates a metric stream. Metric streams can automatically stream CloudWatch metrics to Amazon Web
        Services destinations, including Amazon S3, and to many third-party solutions. For more information, see Using
        Metric Streams. To create a metric stream, you must be signed in to an account that has the iam:PassRole
        permission and either the CloudWatchFullAccess policy or the cloudwatch:PutMetricStream permission. When you
        create or update a metric stream, you choose one of the following: Stream metrics from all metric namespaces in
        the account. Stream metrics from all metric namespaces in the account, except for the namespaces that you list
        in ExcludeFilters. Stream metrics from only the metric namespaces that you list in IncludeFilters. By default, a
        metric stream always sends the MAX, MIN, SUM, and SAMPLECOUNT statistics for each metric that is streamed. You
        can use the StatisticsConfigurations parameter to have the metric stream send additional statistics in the
        stream. Streaming additional statistics incurs additional costs. For more information, see Amazon CloudWatch
        Pricing. When you use PutMetricStream to create a new metric stream, the stream is created in the runni

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutMetricStream"),
            headers=[
                param[XAmzTargetPutMetricStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_metric_stream_error_mapper,
            request_options=request_options,
        )

    async def start_metric_streams(
        self,
        x_amz_target: XAmzTargetStartMetricStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartMetricStreamsErrorBody]:
        """Starts the streaming of metrics for one or more of your metric streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#StartMetricStreams"),
            headers=[
                param[XAmzTargetStartMetricStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_metric_streams_error_mapper,
            request_options=request_options,
        )

    async def stop_metric_streams(
        self,
        x_amz_target: XAmzTargetStopMetricStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopMetricStreamsErrorBody]:
        """Stops the streaming of metrics for one or more of your metric streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#StopMetricStreams"),
            headers=[
                param[XAmzTargetStopMetricStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_metric_streams_error_mapper,
            request_options=request_options,
        )
