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
from ..errors.create_delivery_error import CreateDeliveryErrorBody, create_delivery_error_mapper
from ..errors.delete_delivery_error import DeleteDeliveryErrorBody, delete_delivery_error_mapper
from ..errors.describe_deliveries_error import DescribeDeliveriesErrorBody, describe_deliveries_error_mapper
from ..errors.get_delivery_error import GetDeliveryErrorBody, get_delivery_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_delivery_api import XAmzTargetAmazonCloudWatchDeliveryApiOrStr
from ..models.enums.x_amz_target_delete_delivery import XAmzTargetDeleteDeliveryOrStr
from ..models.enums.x_amz_target_describe_deliveries import XAmzTargetDescribeDeliveriesOrStr
from ..models.enums.x_amz_target_get_delivery import XAmzTargetGetDeliveryOrStr
from ..server.server import Server


class DeliveryApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeliveryApiWithRawResponse(client, server, auth)

    def create_delivery(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a delivery. A delivery is a connection between a logical delivery source and a logical delivery
        destination that you have already created. Only some Amazon Web Services services support being configured as a
        delivery source using this operation. These services are listed as Supported [V2 Permissions] in the table at
        Enabling logging from Amazon Web Services services. A delivery destination can represent a log group in
        CloudWatch Logs, an Amazon S3 bucket, a delivery stream in Firehose, or X-Ray. To configure logs delivery
        between a supported Amazon Web Services service and a destination, you must do the following: Create a delivery
        source, which is a logical object that represents the resource that is actually sending the logs. For more
        information, see PutDeliverySource. Create a delivery destination, which is a logical object that represents the
        actual delivery destination. For more information, see PutDeliveryDestination. If you are delivering logs
        cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to
        the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by
        pairin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConflictException; ResourceNotFoundException;
                ServiceQuotaExceededException; ThrottlingException; ValidationException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_delivery(x_amz_target, request_options=request_options))

    def delete_delivery(
        self, x_amz_target: XAmzTargetDeleteDeliveryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a delivery. A delivery is a connection between a logical delivery source and a logical delivery
        destination. Deleting a delivery only deletes the connection between the delivery source and delivery
        destination. It does not delete the delivery destination or the delivery source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_delivery(x_amz_target, request_options=request_options))

    def describe_deliveries(
        self, x_amz_target: XAmzTargetDescribeDeliveriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of the deliveries that have been created in the account. A delivery is a connection between
        a delivery source and a delivery destination . A delivery source represents an Amazon Web Services resource that
        sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or
        X-Ray. Only some Amazon Web Services services support being configured as a delivery source. These services are
        listed in Enable logging from Amazon Web Services services.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceQuotaExceededException; ThrottlingException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_deliveries(x_amz_target, request_options=request_options))

    def get_delivery(
        self, x_amz_target: XAmzTargetGetDeliveryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns complete information about one logical delivery. A delivery is a connection between a delivery source
        and a delivery destination . A delivery source represents an Amazon Web Services resource that sends logs to an
        logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, or Firehose. Only some Amazon Web
        Services services support being configured as a delivery source. These services are listed in Enable logging
        from Amazon Web Services services. You need to specify the delivery id in this operation. You can find the IDs
        of the deliveries in your account with the DescribeDeliveries operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_delivery(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DeliveryApiWithRawResponse:
        return self._with_raw_response


class AsyncDeliveryApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeliveryApiWithRawResponse(client, server, auth)

    async def create_delivery(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a delivery. A delivery is a connection between a logical delivery source and a logical delivery
        destination that you have already created. Only some Amazon Web Services services support being configured as a
        delivery source using this operation. These services are listed as Supported [V2 Permissions] in the table at
        Enabling logging from Amazon Web Services services. A delivery destination can represent a log group in
        CloudWatch Logs, an Amazon S3 bucket, a delivery stream in Firehose, or X-Ray. To configure logs delivery
        between a supported Amazon Web Services service and a destination, you must do the following: Create a delivery
        source, which is a logical object that represents the resource that is actually sending the logs. For more
        information, see PutDeliverySource. Create a delivery destination, which is a logical object that represents the
        actual delivery destination. For more information, see PutDeliveryDestination. If you are delivering logs
        cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to
        the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by
        pairin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConflictException; ResourceNotFoundException;
                ServiceQuotaExceededException; ThrottlingException; ValidationException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_delivery(x_amz_target, request_options=request_options))

    async def delete_delivery(
        self, x_amz_target: XAmzTargetDeleteDeliveryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a delivery. A delivery is a connection between a logical delivery source and a logical delivery
        destination. Deleting a delivery only deletes the connection between the delivery source and delivery
        destination. It does not delete the delivery destination or the delivery source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_delivery(x_amz_target, request_options=request_options))

    async def describe_deliveries(
        self,
        x_amz_target: XAmzTargetDescribeDeliveriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of the deliveries that have been created in the account. A delivery is a connection between
        a delivery source and a delivery destination . A delivery source represents an Amazon Web Services resource that
        sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or
        X-Ray. Only some Amazon Web Services services support being configured as a delivery source. These services are
        listed in Enable logging from Amazon Web Services services.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceQuotaExceededException; ThrottlingException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_deliveries(x_amz_target, request_options=request_options))

    async def get_delivery(
        self, x_amz_target: XAmzTargetGetDeliveryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns complete information about one logical delivery. A delivery is a connection between a delivery source
        and a delivery destination . A delivery source represents an Amazon Web Services resource that sends logs to an
        logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, or Firehose. Only some Amazon Web
        Services services support being configured as a delivery source. These services are listed in Enable logging
        from Amazon Web Services services. You need to specify the delivery id in this operation. You can find the IDs
        of the deliveries in your account with the DescribeDeliveries operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ServiceQuotaExceededException; ThrottlingException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_delivery(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeliveryApiWithRawResponse:
        return self._with_raw_response


class DeliveryApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_delivery(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDeliveryErrorBody]:
        """Creates a delivery. A delivery is a connection between a logical delivery source and a logical delivery
        destination that you have already created. Only some Amazon Web Services services support being configured as a
        delivery source using this operation. These services are listed as Supported [V2 Permissions] in the table at
        Enabling logging from Amazon Web Services services. A delivery destination can represent a log group in
        CloudWatch Logs, an Amazon S3 bucket, a delivery stream in Firehose, or X-Ray. To configure logs delivery
        between a supported Amazon Web Services service and a destination, you must do the following: Create a delivery
        source, which is a logical object that represents the resource that is actually sending the logs. For more
        information, see PutDeliverySource. Create a delivery destination, which is a logical object that represents the
        actual delivery destination. For more information, see PutDeliveryDestination. If you are delivering logs
        cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to
        the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by
        pairin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDelivery"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDeliveryApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_delivery_error_mapper,
            request_options=request_options,
        )

    def delete_delivery(
        self, x_amz_target: XAmzTargetDeleteDeliveryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDeliveryErrorBody]:
        """Deletes a delivery. A delivery is a connection between a logical delivery source and a logical delivery
        destination. Deleting a delivery only deletes the connection between the delivery source and delivery
        destination. It does not delete the delivery destination or the delivery source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDelivery"),
            headers=[
                param[XAmzTargetDeleteDeliveryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_delivery_error_mapper,
            request_options=request_options,
        )

    def describe_deliveries(
        self, x_amz_target: XAmzTargetDescribeDeliveriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDeliveriesErrorBody]:
        """Retrieves a list of the deliveries that have been created in the account. A delivery is a connection between
        a delivery source and a delivery destination . A delivery source represents an Amazon Web Services resource that
        sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or
        X-Ray. Only some Amazon Web Services services support being configured as a delivery source. These services are
        listed in Enable logging from Amazon Web Services services.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliveries"),
            headers=[
                param[XAmzTargetDescribeDeliveriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_deliveries_error_mapper,
            request_options=request_options,
        )

    def get_delivery(
        self, x_amz_target: XAmzTargetGetDeliveryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeliveryErrorBody]:
        """Returns complete information about one logical delivery. A delivery is a connection between a delivery source
        and a delivery destination . A delivery source represents an Amazon Web Services resource that sends logs to an
        logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, or Firehose. Only some Amazon Web
        Services services support being configured as a delivery source. These services are listed in Enable logging
        from Amazon Web Services services. You need to specify the delivery id in this operation. You can find the IDs
        of the deliveries in your account with the DescribeDeliveries operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDelivery"),
            headers=[
                param[XAmzTargetGetDeliveryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_delivery_error_mapper,
            request_options=request_options,
        )


class AsyncDeliveryApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_delivery(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDeliveryErrorBody]:
        """Creates a delivery. A delivery is a connection between a logical delivery source and a logical delivery
        destination that you have already created. Only some Amazon Web Services services support being configured as a
        delivery source using this operation. These services are listed as Supported [V2 Permissions] in the table at
        Enabling logging from Amazon Web Services services. A delivery destination can represent a log group in
        CloudWatch Logs, an Amazon S3 bucket, a delivery stream in Firehose, or X-Ray. To configure logs delivery
        between a supported Amazon Web Services service and a destination, you must do the following: Create a delivery
        source, which is a logical object that represents the resource that is actually sending the logs. For more
        information, see PutDeliverySource. Create a delivery destination, which is a logical object that represents the
        actual delivery destination. For more information, see PutDeliveryDestination. If you are delivering logs
        cross-account, you must use PutDeliveryDestinationPolicy in the destination account to assign an IAM policy to
        the destination. This policy allows delivery to that destination. Use CreateDelivery to create a delivery by
        pairin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDelivery"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDeliveryApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_delivery_error_mapper,
            request_options=request_options,
        )

    async def delete_delivery(
        self, x_amz_target: XAmzTargetDeleteDeliveryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDeliveryErrorBody]:
        """Deletes a delivery. A delivery is a connection between a logical delivery source and a logical delivery
        destination. Deleting a delivery only deletes the connection between the delivery source and delivery
        destination. It does not delete the delivery destination or the delivery source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDelivery"),
            headers=[
                param[XAmzTargetDeleteDeliveryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_delivery_error_mapper,
            request_options=request_options,
        )

    async def describe_deliveries(
        self,
        x_amz_target: XAmzTargetDescribeDeliveriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliveriesErrorBody]:
        """Retrieves a list of the deliveries that have been created in the account. A delivery is a connection between
        a delivery source and a delivery destination . A delivery source represents an Amazon Web Services resource that
        sends logs to an logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, Firehose or
        X-Ray. Only some Amazon Web Services services support being configured as a delivery source. These services are
        listed in Enable logging from Amazon Web Services services.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliveries"),
            headers=[
                param[XAmzTargetDescribeDeliveriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_deliveries_error_mapper,
            request_options=request_options,
        )

    async def get_delivery(
        self, x_amz_target: XAmzTargetGetDeliveryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeliveryErrorBody]:
        """Returns complete information about one logical delivery. A delivery is a connection between a delivery source
        and a delivery destination . A delivery source represents an Amazon Web Services resource that sends logs to an
        logs delivery destination. The destination can be CloudWatch Logs, Amazon S3, or Firehose. Only some Amazon Web
        Services services support being configured as a delivery source. These services are listed in Enable logging
        from Amazon Web Services services. You need to specify the delivery id in this operation. You can find the IDs
        of the deliveries in your account with the DescribeDeliveries operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDelivery"),
            headers=[
                param[XAmzTargetGetDeliveryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_delivery_error_mapper,
            request_options=request_options,
        )
