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
from ..errors.delete_subscription_filter_error import (
    DeleteSubscriptionFilterErrorBody,
    delete_subscription_filter_error_mapper,
)
from ..errors.describe_subscription_filters_error import (
    DescribeSubscriptionFiltersErrorBody,
    describe_subscription_filters_error_mapper,
)
from ..errors.put_subscription_filter_error import PutSubscriptionFilterErrorBody, put_subscription_filter_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_subscription_filter_api import (
    XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr,
)
from ..models.enums.x_amz_target_describe_subscription_filters import XAmzTargetDescribeSubscriptionFiltersOrStr
from ..models.enums.x_amz_target_put_subscription_filter import XAmzTargetPutSubscriptionFilterOrStr
from ..server.server import Server


class SubscriptionFilterApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubscriptionFilterApiWithRawResponse(client, server, auth)

    def delete_subscription_filter(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified subscription filter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_subscription_filter(x_amz_target, request_options=request_options))

    def describe_subscription_filters(
        self,
        x_amz_target: XAmzTargetDescribeSubscriptionFiltersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the subscription filters for the specified log group. You can list all the subscription filters or
        filter the results by prefix. The results are ASCII-sorted by filter name.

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
            self._with_raw_response.describe_subscription_filters(x_amz_target, request_options=request_options)
        )

    def put_subscription_filter(
        self, x_amz_target: XAmzTargetPutSubscriptionFilterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a subscription filter and associates it with the specified log group. With subscription
        filters, you can subscribe to a real-time stream of log events ingested through PutLogEvents and have them
        delivered to a specific destination. When log events are sent to the receiving service, they are Base64 encoded
        and compressed with the GZIP format. The following destinations are supported for subscription filters: An
        Amazon Kinesis data stream belonging to the same account as the subscription filter, for same-account delivery.
        A logical destination created with PutDestination that belongs to a different account, for cross-account
        delivery. We currently support Kinesis Data Streams and Firehose as logical destinations. An Amazon Kinesis Data
        Firehose delivery stream that belongs to the same account as the subscription filter, for same-account delivery.
        An Lambda function that belongs to the same account as the subscription filter, for same-account delivery. Each
        log group can have up to two subscription filters associated with it. If you are updating an existing filter,
        you must specify the correct name in filterName. Using regular expressions in filter patterns is suppo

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
        return unwrap(self._with_raw_response.put_subscription_filter(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SubscriptionFilterApiWithRawResponse:
        return self._with_raw_response


class AsyncSubscriptionFilterApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubscriptionFilterApiWithRawResponse(client, server, auth)

    async def delete_subscription_filter(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified subscription filter.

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
            await self._with_raw_response.delete_subscription_filter(x_amz_target, request_options=request_options)
        )

    async def describe_subscription_filters(
        self,
        x_amz_target: XAmzTargetDescribeSubscriptionFiltersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the subscription filters for the specified log group. You can list all the subscription filters or
        filter the results by prefix. The results are ASCII-sorted by filter name.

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
            await self._with_raw_response.describe_subscription_filters(x_amz_target, request_options=request_options)
        )

    async def put_subscription_filter(
        self,
        x_amz_target: XAmzTargetPutSubscriptionFilterOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a subscription filter and associates it with the specified log group. With subscription
        filters, you can subscribe to a real-time stream of log events ingested through PutLogEvents and have them
        delivered to a specific destination. When log events are sent to the receiving service, they are Base64 encoded
        and compressed with the GZIP format. The following destinations are supported for subscription filters: An
        Amazon Kinesis data stream belonging to the same account as the subscription filter, for same-account delivery.
        A logical destination created with PutDestination that belongs to a different account, for cross-account
        delivery. We currently support Kinesis Data Streams and Firehose as logical destinations. An Amazon Kinesis Data
        Firehose delivery stream that belongs to the same account as the subscription filter, for same-account delivery.
        An Lambda function that belongs to the same account as the subscription filter, for same-account delivery. Each
        log group can have up to two subscription filters associated with it. If you are updating an existing filter,
        you must specify the correct name in filterName. Using regular expressions in filter patterns is suppo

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
        return unwrap(
            await self._with_raw_response.put_subscription_filter(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSubscriptionFilterApiWithRawResponse:
        return self._with_raw_response


class SubscriptionFilterApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_subscription_filter(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSubscriptionFilterErrorBody]:
        """Deletes the specified subscription filter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSubscriptionFilter"),
            headers=[
                param[XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_subscription_filter_error_mapper,
            request_options=request_options,
        )

    def describe_subscription_filters(
        self,
        x_amz_target: XAmzTargetDescribeSubscriptionFiltersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSubscriptionFiltersErrorBody]:
        """Lists the subscription filters for the specified log group. You can list all the subscription filters or
        filter the results by prefix. The results are ASCII-sorted by filter name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeSubscriptionFilters"),
            headers=[
                param[XAmzTargetDescribeSubscriptionFiltersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_subscription_filters_error_mapper,
            request_options=request_options,
        )

    def put_subscription_filter(
        self, x_amz_target: XAmzTargetPutSubscriptionFilterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutSubscriptionFilterErrorBody]:
        """Creates or updates a subscription filter and associates it with the specified log group. With subscription
        filters, you can subscribe to a real-time stream of log events ingested through PutLogEvents and have them
        delivered to a specific destination. When log events are sent to the receiving service, they are Base64 encoded
        and compressed with the GZIP format. The following destinations are supported for subscription filters: An
        Amazon Kinesis data stream belonging to the same account as the subscription filter, for same-account delivery.
        A logical destination created with PutDestination that belongs to a different account, for cross-account
        delivery. We currently support Kinesis Data Streams and Firehose as logical destinations. An Amazon Kinesis Data
        Firehose delivery stream that belongs to the same account as the subscription filter, for same-account delivery.
        An Lambda function that belongs to the same account as the subscription filter, for same-account delivery. Each
        log group can have up to two subscription filters associated with it. If you are updating an existing filter,
        you must specify the correct name in filterName. Using regular expressions in filter patterns is suppo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutSubscriptionFilter"),
            headers=[
                param[XAmzTargetPutSubscriptionFilterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_subscription_filter_error_mapper,
            request_options=request_options,
        )


class AsyncSubscriptionFilterApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_subscription_filter(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSubscriptionFilterErrorBody]:
        """Deletes the specified subscription filter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSubscriptionFilter"),
            headers=[
                param[XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_subscription_filter_error_mapper,
            request_options=request_options,
        )

    async def describe_subscription_filters(
        self,
        x_amz_target: XAmzTargetDescribeSubscriptionFiltersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSubscriptionFiltersErrorBody]:
        """Lists the subscription filters for the specified log group. You can list all the subscription filters or
        filter the results by prefix. The results are ASCII-sorted by filter name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeSubscriptionFilters"),
            headers=[
                param[XAmzTargetDescribeSubscriptionFiltersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_subscription_filters_error_mapper,
            request_options=request_options,
        )

    async def put_subscription_filter(
        self,
        x_amz_target: XAmzTargetPutSubscriptionFilterOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutSubscriptionFilterErrorBody]:
        """Creates or updates a subscription filter and associates it with the specified log group. With subscription
        filters, you can subscribe to a real-time stream of log events ingested through PutLogEvents and have them
        delivered to a specific destination. When log events are sent to the receiving service, they are Base64 encoded
        and compressed with the GZIP format. The following destinations are supported for subscription filters: An
        Amazon Kinesis data stream belonging to the same account as the subscription filter, for same-account delivery.
        A logical destination created with PutDestination that belongs to a different account, for cross-account
        delivery. We currently support Kinesis Data Streams and Firehose as logical destinations. An Amazon Kinesis Data
        Firehose delivery stream that belongs to the same account as the subscription filter, for same-account delivery.
        An Lambda function that belongs to the same account as the subscription filter, for same-account delivery. Each
        log group can have up to two subscription filters associated with it. If you are updating an existing filter,
        you must specify the correct name in filterName. Using regular expressions in filter patterns is suppo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutSubscriptionFilter"),
            headers=[
                param[XAmzTargetPutSubscriptionFilterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_subscription_filter_error_mapper,
            request_options=request_options,
        )
