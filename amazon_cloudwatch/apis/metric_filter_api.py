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
from ..errors.delete_metric_filter_error import DeleteMetricFilterErrorBody, delete_metric_filter_error_mapper
from ..errors.describe_metric_filters_error import DescribeMetricFiltersErrorBody, describe_metric_filters_error_mapper
from ..errors.put_metric_filter_error import PutMetricFilterErrorBody, put_metric_filter_error_mapper
from ..errors.test_metric_filter_error import TestMetricFilterErrorBody, test_metric_filter_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_metric_filter_api import (
    XAmzTargetAmazonCloudWatchMetricFilterApiOrStr,
)
from ..models.enums.x_amz_target_describe_metric_filters import XAmzTargetDescribeMetricFiltersOrStr
from ..models.enums.x_amz_target_put_metric_filter import XAmzTargetPutMetricFilterOrStr
from ..models.enums.x_amz_target_test_metric_filter import XAmzTargetTestMetricFilterOrStr
from ..server.server import Server


class MetricFilterApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetricFilterApiWithRawResponse(client, server, auth)

    def delete_metric_filter(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricFilterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified metric filter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_metric_filter(x_amz_target, request_options=request_options))

    def describe_metric_filters(
        self, x_amz_target: XAmzTargetDescribeMetricFiltersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the specified metric filters. You can list all of the metric filters or filter the results by log name,
        prefix, metric name, or metric namespace. The results are ASCII-sorted by filter name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_metric_filters(x_amz_target, request_options=request_options))

    def put_metric_filter(
        self, x_amz_target: XAmzTargetPutMetricFilterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a metric filter and associates it with the specified log group. With metric filters, you
        can configure rules to extract metric data from log events ingested through PutLogEvents. The maximum number of
        metric filters that can be associated with a log group is 100. Using regular expressions in filter patterns is
        supported. For these filters, there is a quota of two regular expression patterns within a single filter
        pattern. There is also a quota of five regular expression patterns per log group. For more information about
        using regular expressions in filter patterns, see Filter pattern syntax for metric filters, subscription
        filters, filter log events, and Live Tail. When you create a metric filter, you can also optionally assign a
        unit and dimensions to the metric that is created. Metrics extracted from log events are charged as custom
        metrics. To prevent unexpected high charges, do not specify high-cardinality fields such as IPAddress or
        requestID as dimensions. Each different value found for a dimension is treated as a separate metric and accrues
        charges as a separate custom metric. CloudWatch Logs might disable a metric filter if it generates 1,000
        different na

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException; LimitExceededException;
                OperationAbortedException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_metric_filter(x_amz_target, request_options=request_options))

    def test_metric_filter(
        self, x_amz_target: XAmzTargetTestMetricFilterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Tests the filter pattern of a metric filter against a sample of log event messages. You can use this
        operation to validate the correctness of a metric filter pattern.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.test_metric_filter(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> MetricFilterApiWithRawResponse:
        return self._with_raw_response


class AsyncMetricFilterApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetricFilterApiWithRawResponse(client, server, auth)

    async def delete_metric_filter(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricFilterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified metric filter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_metric_filter(x_amz_target, request_options=request_options))

    async def describe_metric_filters(
        self,
        x_amz_target: XAmzTargetDescribeMetricFiltersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the specified metric filters. You can list all of the metric filters or filter the results by log name,
        prefix, metric name, or metric namespace. The results are ASCII-sorted by filter name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_metric_filters(x_amz_target, request_options=request_options)
        )

    async def put_metric_filter(
        self, x_amz_target: XAmzTargetPutMetricFilterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a metric filter and associates it with the specified log group. With metric filters, you
        can configure rules to extract metric data from log events ingested through PutLogEvents. The maximum number of
        metric filters that can be associated with a log group is 100. Using regular expressions in filter patterns is
        supported. For these filters, there is a quota of two regular expression patterns within a single filter
        pattern. There is also a quota of five regular expression patterns per log group. For more information about
        using regular expressions in filter patterns, see Filter pattern syntax for metric filters, subscription
        filters, filter log events, and Live Tail. When you create a metric filter, you can also optionally assign a
        unit and dimensions to the metric that is created. Metrics extracted from log events are charged as custom
        metrics. To prevent unexpected high charges, do not specify high-cardinality fields such as IPAddress or
        requestID as dimensions. Each different value found for a dimension is treated as a separate metric and accrues
        charges as a separate custom metric. CloudWatch Logs might disable a metric filter if it generates 1,000
        different na

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException; LimitExceededException;
                OperationAbortedException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.put_metric_filter(x_amz_target, request_options=request_options))

    async def test_metric_filter(
        self, x_amz_target: XAmzTargetTestMetricFilterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Tests the filter pattern of a metric filter against a sample of log event messages. You can use this
        operation to validate the correctness of a metric filter pattern.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.test_metric_filter(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMetricFilterApiWithRawResponse:
        return self._with_raw_response


class MetricFilterApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_metric_filter(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricFilterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteMetricFilterErrorBody]:
        """Deletes the specified metric filter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteMetricFilter"),
            headers=[
                param[XAmzTargetAmazonCloudWatchMetricFilterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_metric_filter_error_mapper,
            request_options=request_options,
        )

    def describe_metric_filters(
        self, x_amz_target: XAmzTargetDescribeMetricFiltersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeMetricFiltersErrorBody]:
        """Lists the specified metric filters. You can list all of the metric filters or filter the results by log name,
        prefix, metric name, or metric namespace. The results are ASCII-sorted by filter name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetricFilters"),
            headers=[
                param[XAmzTargetDescribeMetricFiltersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_metric_filters_error_mapper,
            request_options=request_options,
        )

    def put_metric_filter(
        self, x_amz_target: XAmzTargetPutMetricFilterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricFilterErrorBody]:
        """Creates or updates a metric filter and associates it with the specified log group. With metric filters, you
        can configure rules to extract metric data from log events ingested through PutLogEvents. The maximum number of
        metric filters that can be associated with a log group is 100. Using regular expressions in filter patterns is
        supported. For these filters, there is a quota of two regular expression patterns within a single filter
        pattern. There is also a quota of five regular expression patterns per log group. For more information about
        using regular expressions in filter patterns, see Filter pattern syntax for metric filters, subscription
        filters, filter log events, and Live Tail. When you create a metric filter, you can also optionally assign a
        unit and dimensions to the metric that is created. Metrics extracted from log events are charged as custom
        metrics. To prevent unexpected high charges, do not specify high-cardinality fields such as IPAddress or
        requestID as dimensions. Each different value found for a dimension is treated as a separate metric and accrues
        charges as a separate custom metric. CloudWatch Logs might disable a metric filter if it generates 1,000
        different na

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutMetricFilter"),
            headers=[
                param[XAmzTargetPutMetricFilterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_metric_filter_error_mapper,
            request_options=request_options,
        )

    def test_metric_filter(
        self, x_amz_target: XAmzTargetTestMetricFilterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestMetricFilterErrorBody]:
        """Tests the filter pattern of a metric filter against a sample of log event messages. You can use this
        operation to validate the correctness of a metric filter pattern.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestMetricFilter"),
            headers=[
                param[XAmzTargetTestMetricFilterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_metric_filter_error_mapper,
            request_options=request_options,
        )


class AsyncMetricFilterApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_metric_filter(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchMetricFilterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteMetricFilterErrorBody]:
        """Deletes the specified metric filter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteMetricFilter"),
            headers=[
                param[XAmzTargetAmazonCloudWatchMetricFilterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_metric_filter_error_mapper,
            request_options=request_options,
        )

    async def describe_metric_filters(
        self,
        x_amz_target: XAmzTargetDescribeMetricFiltersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetricFiltersErrorBody]:
        """Lists the specified metric filters. You can list all of the metric filters or filter the results by log name,
        prefix, metric name, or metric namespace. The results are ASCII-sorted by filter name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMetricFilters"),
            headers=[
                param[XAmzTargetDescribeMetricFiltersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_metric_filters_error_mapper,
            request_options=request_options,
        )

    async def put_metric_filter(
        self, x_amz_target: XAmzTargetPutMetricFilterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricFilterErrorBody]:
        """Creates or updates a metric filter and associates it with the specified log group. With metric filters, you
        can configure rules to extract metric data from log events ingested through PutLogEvents. The maximum number of
        metric filters that can be associated with a log group is 100. Using regular expressions in filter patterns is
        supported. For these filters, there is a quota of two regular expression patterns within a single filter
        pattern. There is also a quota of five regular expression patterns per log group. For more information about
        using regular expressions in filter patterns, see Filter pattern syntax for metric filters, subscription
        filters, filter log events, and Live Tail. When you create a metric filter, you can also optionally assign a
        unit and dimensions to the metric that is created. Metrics extracted from log events are charged as custom
        metrics. To prevent unexpected high charges, do not specify high-cardinality fields such as IPAddress or
        requestID as dimensions. Each different value found for a dimension is treated as a separate metric and accrues
        charges as a separate custom metric. CloudWatch Logs might disable a metric filter if it generates 1,000
        different na

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutMetricFilter"),
            headers=[
                param[XAmzTargetPutMetricFilterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_metric_filter_error_mapper,
            request_options=request_options,
        )

    async def test_metric_filter(
        self, x_amz_target: XAmzTargetTestMetricFilterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestMetricFilterErrorBody]:
        """Tests the filter pattern of a metric filter against a sample of log event messages. You can use this
        operation to validate the correctness of a metric filter pattern.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestMetricFilter"),
            headers=[
                param[XAmzTargetTestMetricFilterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_metric_filter_error_mapper,
            request_options=request_options,
        )
