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
from ..errors.delete_destination_error import DeleteDestinationErrorBody, delete_destination_error_mapper
from ..errors.describe_destinations_error import DescribeDestinationsErrorBody, describe_destinations_error_mapper
from ..errors.put_destination_error import PutDestinationErrorBody, put_destination_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_destination_api import XAmzTargetAmazonCloudWatchDestinationApiOrStr
from ..models.enums.x_amz_target_describe_destinations import XAmzTargetDescribeDestinationsOrStr
from ..models.enums.x_amz_target_put_destination import XAmzTargetPutDestinationOrStr
from ..server.server import Server


class DestinationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DestinationApiWithRawResponse(client, server, auth)

    def delete_destination(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDestinationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified destination, and eventually disables all the subscription filters that publish to it.
        This operation does not delete the physical resource encapsulated by the destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_destination(x_amz_target, request_options=request_options))

    def describe_destinations(
        self, x_amz_target: XAmzTargetDescribeDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all your destinations. The results are ASCII-sorted by destination name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_destinations(x_amz_target, request_options=request_options))

    def put_destination(
        self, x_amz_target: XAmzTargetPutDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a destination. This operation is used only to create destinations for cross-account
        subscriptions. A destination encapsulates a physical resource (such as an Amazon Kinesis stream). With a
        destination, you can subscribe to a real-time stream of log events for a different account, ingested using
        PutLogEvents. Through an access policy, a destination controls what is written to it. By default, PutDestination
        does not set any access policy with the destination, which means a cross-account user cannot call
        PutSubscriptionFilter against this destination. To enable this, the destination owner must call
        PutDestinationPolicy after PutDestination. To perform a PutDestination operation, you must also have the
        iam:PassRole permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_destination(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DestinationApiWithRawResponse:
        return self._with_raw_response


class AsyncDestinationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDestinationApiWithRawResponse(client, server, auth)

    async def delete_destination(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDestinationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified destination, and eventually disables all the subscription filters that publish to it.
        This operation does not delete the physical resource encapsulated by the destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_destination(x_amz_target, request_options=request_options))

    async def describe_destinations(
        self,
        x_amz_target: XAmzTargetDescribeDestinationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all your destinations. The results are ASCII-sorted by destination name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_destinations(x_amz_target, request_options=request_options)
        )

    async def put_destination(
        self, x_amz_target: XAmzTargetPutDestinationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a destination. This operation is used only to create destinations for cross-account
        subscriptions. A destination encapsulates a physical resource (such as an Amazon Kinesis stream). With a
        destination, you can subscribe to a real-time stream of log events for a different account, ingested using
        PutLogEvents. Through an access policy, a destination controls what is written to it. By default, PutDestination
        does not set any access policy with the destination, which means a cross-account user cannot call
        PutSubscriptionFilter against this destination. To enable this, the destination owner must call
        PutDestinationPolicy after PutDestination. To perform a PutDestination operation, you must also have the
        iam:PassRole permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.put_destination(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDestinationApiWithRawResponse:
        return self._with_raw_response


class DestinationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_destination(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDestinationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDestinationErrorBody]:
        """Deletes the specified destination, and eventually disables all the subscription filters that publish to it.
        This operation does not delete the physical resource encapsulated by the destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDestination"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDestinationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_destination_error_mapper,
            request_options=request_options,
        )

    def describe_destinations(
        self, x_amz_target: XAmzTargetDescribeDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDestinationsErrorBody]:
        """Lists all your destinations. The results are ASCII-sorted by destination name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDestinations"),
            headers=[
                param[XAmzTargetDescribeDestinationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_destinations_error_mapper,
            request_options=request_options,
        )

    def put_destination(
        self, x_amz_target: XAmzTargetPutDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutDestinationErrorBody]:
        """Creates or updates a destination. This operation is used only to create destinations for cross-account
        subscriptions. A destination encapsulates a physical resource (such as an Amazon Kinesis stream). With a
        destination, you can subscribe to a real-time stream of log events for a different account, ingested using
        PutLogEvents. Through an access policy, a destination controls what is written to it. By default, PutDestination
        does not set any access policy with the destination, which means a cross-account user cannot call
        PutSubscriptionFilter against this destination. To enable this, the destination owner must call
        PutDestinationPolicy after PutDestination. To perform a PutDestination operation, you must also have the
        iam:PassRole permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDestination"),
            headers=[
                param[XAmzTargetPutDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_destination_error_mapper,
            request_options=request_options,
        )


class AsyncDestinationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_destination(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDestinationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDestinationErrorBody]:
        """Deletes the specified destination, and eventually disables all the subscription filters that publish to it.
        This operation does not delete the physical resource encapsulated by the destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDestination"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDestinationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_destination_error_mapper,
            request_options=request_options,
        )

    async def describe_destinations(
        self,
        x_amz_target: XAmzTargetDescribeDestinationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDestinationsErrorBody]:
        """Lists all your destinations. The results are ASCII-sorted by destination name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDestinations"),
            headers=[
                param[XAmzTargetDescribeDestinationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_destinations_error_mapper,
            request_options=request_options,
        )

    async def put_destination(
        self, x_amz_target: XAmzTargetPutDestinationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutDestinationErrorBody]:
        """Creates or updates a destination. This operation is used only to create destinations for cross-account
        subscriptions. A destination encapsulates a physical resource (such as an Amazon Kinesis stream). With a
        destination, you can subscribe to a real-time stream of log events for a different account, ingested using
        PutLogEvents. Through an access policy, a destination controls what is written to it. By default, PutDestination
        does not set any access policy with the destination, which means a cross-account user cannot call
        PutSubscriptionFilter against this destination. To enable this, the destination owner must call
        PutDestinationPolicy after PutDestination. To perform a PutDestination operation, you must also have the
        iam:PassRole permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDestination"),
            headers=[
                param[XAmzTargetPutDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_destination_error_mapper,
            request_options=request_options,
        )
