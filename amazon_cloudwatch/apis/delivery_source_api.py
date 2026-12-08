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
from ..errors.delete_delivery_source_error import DeleteDeliverySourceErrorBody, delete_delivery_source_error_mapper
from ..errors.describe_delivery_sources_error import (
    DescribeDeliverySourcesErrorBody,
    describe_delivery_sources_error_mapper,
)
from ..errors.get_delivery_source_error import GetDeliverySourceErrorBody, get_delivery_source_error_mapper
from ..errors.put_delivery_source_error import PutDeliverySourceErrorBody, put_delivery_source_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_delivery_source_api import (
    XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr,
)
from ..models.enums.x_amz_target_describe_delivery_sources import XAmzTargetDescribeDeliverySourcesOrStr
from ..models.enums.x_amz_target_get_delivery_source import XAmzTargetGetDeliverySourceOrStr
from ..models.enums.x_amz_target_put_delivery_source import XAmzTargetPutDeliverySourceOrStr
from ..server.server import Server


class DeliverySourceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeliverySourceApiWithRawResponse(client, server, auth)

    def delete_delivery_source(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a delivery source. A delivery is a connection between a logical delivery source and a logical
        delivery destination. You can't delete a delivery source if any current deliveries are associated with it. To
        find whether any deliveries are associated with this delivery source, use the DescribeDeliveries operation and
        check the deliverySourceName field in the results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_delivery_source(x_amz_target, request_options=request_options))

    def describe_delivery_sources(
        self,
        x_amz_target: XAmzTargetDescribeDeliverySourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of the delivery sources that have been created in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceQuotaExceededException; ThrottlingException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_delivery_sources(x_amz_target, request_options=request_options))

    def get_delivery_source(
        self, x_amz_target: XAmzTargetGetDeliverySourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves complete information about one delivery source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_delivery_source(x_amz_target, request_options=request_options))

    def put_delivery_source(
        self, x_amz_target: XAmzTargetPutDeliverySourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a logical delivery source. A delivery source represents an Amazon Web Services resource
        that sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or
        X-Ray for sending traces. To configure logs delivery between a delivery destination and an Amazon Web Services
        service that is supported as a delivery source, you must do the following: Use PutDeliverySource to create a
        delivery source, which is a logical object that represents the resource that is actually sending the logs. Use
        PutDeliveryDestination to create a delivery destination, which is a logical object that represents the actual
        delivery destination. For more information, see PutDeliveryDestination. If you are delivering logs
        cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to
        the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by
        pairing exactly one delivery source and one delivery destination. For more information, see CreateDelivery. You
        can configure a single delivery source to send logs to multiple destinations by creating multiple deliveries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_delivery_source(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DeliverySourceApiWithRawResponse:
        return self._with_raw_response


class AsyncDeliverySourceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeliverySourceApiWithRawResponse(client, server, auth)

    async def delete_delivery_source(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a delivery source. A delivery is a connection between a logical delivery source and a logical
        delivery destination. You can't delete a delivery source if any current deliveries are associated with it. To
        find whether any deliveries are associated with this delivery source, use the DescribeDeliveries operation and
        check the deliverySourceName field in the results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_delivery_source(x_amz_target, request_options=request_options)
        )

    async def describe_delivery_sources(
        self,
        x_amz_target: XAmzTargetDescribeDeliverySourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of the delivery sources that have been created in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceQuotaExceededException; ThrottlingException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_delivery_sources(x_amz_target, request_options=request_options)
        )

    async def get_delivery_source(
        self,
        x_amz_target: XAmzTargetGetDeliverySourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves complete information about one delivery source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_delivery_source(x_amz_target, request_options=request_options))

    async def put_delivery_source(
        self,
        x_amz_target: XAmzTargetPutDeliverySourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a logical delivery source. A delivery source represents an Amazon Web Services resource
        that sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or
        X-Ray for sending traces. To configure logs delivery between a delivery destination and an Amazon Web Services
        service that is supported as a delivery source, you must do the following: Use PutDeliverySource to create a
        delivery source, which is a logical object that represents the resource that is actually sending the logs. Use
        PutDeliveryDestination to create a delivery destination, which is a logical object that represents the actual
        delivery destination. For more information, see PutDeliveryDestination. If you are delivering logs
        cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to
        the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by
        pairing exactly one delivery source and one delivery destination. For more information, see CreateDelivery. You
        can configure a single delivery source to send logs to multiple destinations by creating multiple deliveries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_delivery_source(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeliverySourceApiWithRawResponse:
        return self._with_raw_response


class DeliverySourceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_delivery_source(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeliverySourceErrorBody]:
        """Deletes a delivery source. A delivery is a connection between a logical delivery source and a logical
        delivery destination. You can't delete a delivery source if any current deliveries are associated with it. To
        find whether any deliveries are associated with this delivery source, use the DescribeDeliveries operation and
        check the deliverySourceName field in the results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeliverySource"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_delivery_source_error_mapper,
            request_options=request_options,
        )

    def describe_delivery_sources(
        self,
        x_amz_target: XAmzTargetDescribeDeliverySourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliverySourcesErrorBody]:
        """Retrieves a list of the delivery sources that have been created in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliverySources"),
            headers=[
                param[XAmzTargetDescribeDeliverySourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_delivery_sources_error_mapper,
            request_options=request_options,
        )

    def get_delivery_source(
        self, x_amz_target: XAmzTargetGetDeliverySourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeliverySourceErrorBody]:
        """Retrieves complete information about one delivery source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeliverySource"),
            headers=[
                param[XAmzTargetGetDeliverySourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_delivery_source_error_mapper,
            request_options=request_options,
        )

    def put_delivery_source(
        self, x_amz_target: XAmzTargetPutDeliverySourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutDeliverySourceErrorBody]:
        """Creates or updates a logical delivery source. A delivery source represents an Amazon Web Services resource
        that sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or
        X-Ray for sending traces. To configure logs delivery between a delivery destination and an Amazon Web Services
        service that is supported as a delivery source, you must do the following: Use PutDeliverySource to create a
        delivery source, which is a logical object that represents the resource that is actually sending the logs. Use
        PutDeliveryDestination to create a delivery destination, which is a logical object that represents the actual
        delivery destination. For more information, see PutDeliveryDestination. If you are delivering logs
        cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to
        the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by
        pairing exactly one delivery source and one delivery destination. For more information, see CreateDelivery. You
        can configure a single delivery source to send logs to multiple destinations by creating multiple deliveries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDeliverySource"),
            headers=[
                param[XAmzTargetPutDeliverySourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_delivery_source_error_mapper,
            request_options=request_options,
        )


class AsyncDeliverySourceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_delivery_source(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeliverySourceErrorBody]:
        """Deletes a delivery source. A delivery is a connection between a logical delivery source and a logical
        delivery destination. You can't delete a delivery source if any current deliveries are associated with it. To
        find whether any deliveries are associated with this delivery source, use the DescribeDeliveries operation and
        check the deliverySourceName field in the results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeliverySource"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_delivery_source_error_mapper,
            request_options=request_options,
        )

    async def describe_delivery_sources(
        self,
        x_amz_target: XAmzTargetDescribeDeliverySourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliverySourcesErrorBody]:
        """Retrieves a list of the delivery sources that have been created in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliverySources"),
            headers=[
                param[XAmzTargetDescribeDeliverySourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_delivery_sources_error_mapper,
            request_options=request_options,
        )

    async def get_delivery_source(
        self,
        x_amz_target: XAmzTargetGetDeliverySourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeliverySourceErrorBody]:
        """Retrieves complete information about one delivery source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeliverySource"),
            headers=[
                param[XAmzTargetGetDeliverySourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_delivery_source_error_mapper,
            request_options=request_options,
        )

    async def put_delivery_source(
        self,
        x_amz_target: XAmzTargetPutDeliverySourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutDeliverySourceErrorBody]:
        """Creates or updates a logical delivery source. A delivery source represents an Amazon Web Services resource
        that sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or
        X-Ray for sending traces. To configure logs delivery between a delivery destination and an Amazon Web Services
        service that is supported as a delivery source, you must do the following: Use PutDeliverySource to create a
        delivery source, which is a logical object that represents the resource that is actually sending the logs. Use
        PutDeliveryDestination to create a delivery destination, which is a logical object that represents the actual
        delivery destination. For more information, see PutDeliveryDestination. If you are delivering logs
        cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to
        the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by
        pairing exactly one delivery source and one delivery destination. For more information, see CreateDelivery. You
        can configure a single delivery source to send logs to multiple destinations by creating multiple deliveries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDeliverySource"),
            headers=[
                param[XAmzTargetPutDeliverySourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_delivery_source_error_mapper,
            request_options=request_options,
        )
