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
from ..errors.delete_delivery_destination_error import (
    DeleteDeliveryDestinationErrorBody,
    delete_delivery_destination_error_mapper,
)
from ..errors.describe_delivery_destinations_error import (
    DescribeDeliveryDestinationsErrorBody,
    describe_delivery_destinations_error_mapper,
)
from ..errors.get_delivery_destination_error import (
    GetDeliveryDestinationErrorBody,
    get_delivery_destination_error_mapper,
)
from ..errors.put_delivery_destination_error import (
    PutDeliveryDestinationErrorBody,
    put_delivery_destination_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cloud_watch_delivery_destination_api import (
    XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr,
)
from ..models.enums.x_amz_target_describe_delivery_destinations import XAmzTargetDescribeDeliveryDestinationsOrStr
from ..models.enums.x_amz_target_get_delivery_destination import XAmzTargetGetDeliveryDestinationOrStr
from ..models.enums.x_amz_target_put_delivery_destination import XAmzTargetPutDeliveryDestinationOrStr
from ..server.server import Server


class DeliveryDestinationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeliveryDestinationApiWithRawResponse(client, server, auth)

    def delete_delivery_destination(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a delivery destination. A delivery is a connection between a logical delivery source and a logical
        delivery destination. You can't delete a delivery destination if any current deliveries are associated with it.
        To find whether any deliveries are associated with this delivery destination, use the DescribeDeliveries
        operation and check the deliveryDestinationArn field in the results.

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
            self._with_raw_response.delete_delivery_destination(x_amz_target, request_options=request_options)
        )

    def describe_delivery_destinations(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryDestinationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of the delivery destinations that have been created in the account.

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
            self._with_raw_response.describe_delivery_destinations(x_amz_target, request_options=request_options)
        )

    def get_delivery_destination(
        self,
        x_amz_target: XAmzTargetGetDeliveryDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves complete information about one delivery destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_delivery_destination(x_amz_target, request_options=request_options))

    def put_delivery_destination(
        self,
        x_amz_target: XAmzTargetPutDeliveryDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a logical delivery destination. A delivery destination is an Amazon Web Services resource
        that represents an Amazon Web Services service that logs can be sent to. CloudWatch Logs, Amazon S3, and
        Firehose are supported as logs delivery destinations and X-Ray as the trace delivery destination. To configure
        logs delivery between a supported Amazon Web Services service and a destination, you must do the following:
        Create a delivery source, which is a logical object that represents the resource that is actually sending the
        logs. For more information, see PutDeliverySource. Use PutDeliveryDestination to create a delivery destination
        in the same account of the actual delivery destination. The delivery destination that you create is a logical
        object that represents the actual delivery destination. If you are delivering logs cross-account, you must use
        PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to the destination. This policy
        allows delivery to that destination. Use CreateDelivery to create a delivery by pairing exactly one delivery
        source and one delivery destination. For more information, see CreateDelivery. You can configure a singl

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_delivery_destination(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DeliveryDestinationApiWithRawResponse:
        return self._with_raw_response


class AsyncDeliveryDestinationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeliveryDestinationApiWithRawResponse(client, server, auth)

    async def delete_delivery_destination(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a delivery destination. A delivery is a connection between a logical delivery source and a logical
        delivery destination. You can't delete a delivery destination if any current deliveries are associated with it.
        To find whether any deliveries are associated with this delivery destination, use the DescribeDeliveries
        operation and check the deliveryDestinationArn field in the results.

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
            await self._with_raw_response.delete_delivery_destination(x_amz_target, request_options=request_options)
        )

    async def describe_delivery_destinations(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryDestinationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of the delivery destinations that have been created in the account.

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
            await self._with_raw_response.describe_delivery_destinations(x_amz_target, request_options=request_options)
        )

    async def get_delivery_destination(
        self,
        x_amz_target: XAmzTargetGetDeliveryDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves complete information about one delivery destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_delivery_destination(x_amz_target, request_options=request_options)
        )

    async def put_delivery_destination(
        self,
        x_amz_target: XAmzTargetPutDeliveryDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a logical delivery destination. A delivery destination is an Amazon Web Services resource
        that represents an Amazon Web Services service that logs can be sent to. CloudWatch Logs, Amazon S3, and
        Firehose are supported as logs delivery destinations and X-Ray as the trace delivery destination. To configure
        logs delivery between a supported Amazon Web Services service and a destination, you must do the following:
        Create a delivery source, which is a logical object that represents the resource that is actually sending the
        logs. For more information, see PutDeliverySource. Use PutDeliveryDestination to create a delivery destination
        in the same account of the actual delivery destination. The delivery destination that you create is a logical
        object that represents the actual delivery destination. If you are delivering logs cross-account, you must use
        PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to the destination. This policy
        allows delivery to that destination. Use CreateDelivery to create a delivery by pairing exactly one delivery
        source and one delivery destination. For more information, see CreateDelivery. You can configure a singl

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
            await self._with_raw_response.put_delivery_destination(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeliveryDestinationApiWithRawResponse:
        return self._with_raw_response


class DeliveryDestinationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_delivery_destination(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeliveryDestinationErrorBody]:
        """Deletes a delivery destination. A delivery is a connection between a logical delivery source and a logical
        delivery destination. You can't delete a delivery destination if any current deliveries are associated with it.
        To find whether any deliveries are associated with this delivery destination, use the DescribeDeliveries
        operation and check the deliveryDestinationArn field in the results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeliveryDestination"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_delivery_destination_error_mapper,
            request_options=request_options,
        )

    def describe_delivery_destinations(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryDestinationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliveryDestinationsErrorBody]:
        """Retrieves a list of the delivery destinations that have been created in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliveryDestinations"),
            headers=[
                param[XAmzTargetDescribeDeliveryDestinationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_delivery_destinations_error_mapper,
            request_options=request_options,
        )

    def get_delivery_destination(
        self,
        x_amz_target: XAmzTargetGetDeliveryDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeliveryDestinationErrorBody]:
        """Retrieves complete information about one delivery destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeliveryDestination"),
            headers=[
                param[XAmzTargetGetDeliveryDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_delivery_destination_error_mapper,
            request_options=request_options,
        )

    def put_delivery_destination(
        self,
        x_amz_target: XAmzTargetPutDeliveryDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutDeliveryDestinationErrorBody]:
        """Creates or updates a logical delivery destination. A delivery destination is an Amazon Web Services resource
        that represents an Amazon Web Services service that logs can be sent to. CloudWatch Logs, Amazon S3, and
        Firehose are supported as logs delivery destinations and X-Ray as the trace delivery destination. To configure
        logs delivery between a supported Amazon Web Services service and a destination, you must do the following:
        Create a delivery source, which is a logical object that represents the resource that is actually sending the
        logs. For more information, see PutDeliverySource. Use PutDeliveryDestination to create a delivery destination
        in the same account of the actual delivery destination. The delivery destination that you create is a logical
        object that represents the actual delivery destination. If you are delivering logs cross-account, you must use
        PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to the destination. This policy
        allows delivery to that destination. Use CreateDelivery to create a delivery by pairing exactly one delivery
        source and one delivery destination. For more information, see CreateDelivery. You can configure a singl

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDeliveryDestination"),
            headers=[
                param[XAmzTargetPutDeliveryDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_delivery_destination_error_mapper,
            request_options=request_options,
        )


class AsyncDeliveryDestinationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_delivery_destination(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeliveryDestinationErrorBody]:
        """Deletes a delivery destination. A delivery is a connection between a logical delivery source and a logical
        delivery destination. You can't delete a delivery destination if any current deliveries are associated with it.
        To find whether any deliveries are associated with this delivery destination, use the DescribeDeliveries
        operation and check the deliveryDestinationArn field in the results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeliveryDestination"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_delivery_destination_error_mapper,
            request_options=request_options,
        )

    async def describe_delivery_destinations(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryDestinationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliveryDestinationsErrorBody]:
        """Retrieves a list of the delivery destinations that have been created in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliveryDestinations"),
            headers=[
                param[XAmzTargetDescribeDeliveryDestinationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_delivery_destinations_error_mapper,
            request_options=request_options,
        )

    async def get_delivery_destination(
        self,
        x_amz_target: XAmzTargetGetDeliveryDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeliveryDestinationErrorBody]:
        """Retrieves complete information about one delivery destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeliveryDestination"),
            headers=[
                param[XAmzTargetGetDeliveryDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_delivery_destination_error_mapper,
            request_options=request_options,
        )

    async def put_delivery_destination(
        self,
        x_amz_target: XAmzTargetPutDeliveryDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutDeliveryDestinationErrorBody]:
        """Creates or updates a logical delivery destination. A delivery destination is an Amazon Web Services resource
        that represents an Amazon Web Services service that logs can be sent to. CloudWatch Logs, Amazon S3, and
        Firehose are supported as logs delivery destinations and X-Ray as the trace delivery destination. To configure
        logs delivery between a supported Amazon Web Services service and a destination, you must do the following:
        Create a delivery source, which is a logical object that represents the resource that is actually sending the
        logs. For more information, see PutDeliverySource. Use PutDeliveryDestination to create a delivery destination
        in the same account of the actual delivery destination. The delivery destination that you create is a logical
        object that represents the actual delivery destination. If you are delivering logs cross-account, you must use
        PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to the destination. This policy
        allows delivery to that destination. Use CreateDelivery to create a delivery by pairing exactly one delivery
        source and one delivery destination. For more information, see CreateDelivery. You can configure a singl

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDeliveryDestination"),
            headers=[
                param[XAmzTargetPutDeliveryDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_delivery_destination_error_mapper,
            request_options=request_options,
        )
