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
from ..errors.delete_delivery_destination_policy_error import (
    DeleteDeliveryDestinationPolicyErrorBody,
    delete_delivery_destination_policy_error_mapper,
)
from ..errors.get_delivery_destination_policy_error import (
    GetDeliveryDestinationPolicyErrorBody,
    get_delivery_destination_policy_error_mapper,
)
from ..errors.put_delivery_destination_policy_error import (
    PutDeliveryDestinationPolicyErrorBody,
    put_delivery_destination_policy_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cloud_watch_delivery_destination_policy_api import (
    XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr,
)
from ..models.enums.x_amz_target_get_delivery_destination_policy import XAmzTargetGetDeliveryDestinationPolicyOrStr
from ..models.enums.x_amz_target_put_delivery_destination_policy import XAmzTargetPutDeliveryDestinationPolicyOrStr
from ..server.server import Server


class DeliveryDestinationPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeliveryDestinationPolicyWithRawResponse(client, server, auth)

    def delete_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a delivery destination policy. For more information about these policies, see
        PutDeliveryDestinationPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ValidationException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_delivery_destination_policy(x_amz_target, request_options=request_options)
        )

    def get_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetGetDeliveryDestinationPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the delivery destination policy assigned to the delivery destination that you specify. For more
        information about delivery destinations and their policies, see PutDeliveryDestinationPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_delivery_destination_policy(x_amz_target, request_options=request_options)
        )

    def put_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetPutDeliveryDestinationPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates and assigns an IAM policy that grants permissions to CloudWatch Logs to deliver logs cross-account to
        a specified destination in this account. To configure the delivery of logs from an Amazon Web Services service
        in another account to a logs delivery destination in the current account, you must do the following: Create a
        delivery source, which is a logical object that represents the resource that is actually sending the logs. For
        more information, see PutDeliverySource. Create a delivery destination, which is a logical object that
        represents the actual delivery destination. For more information, see PutDeliveryDestination. Use this operation
        in the destination account to assign an IAM policy to the destination. This policy allows delivery to that
        destination. Create a delivery by pairing exactly one delivery source and one delivery destination. For more
        information, see CreateDelivery. Only some Amazon Web Services services support being configured as a delivery
        source. These services are listed as Supported [V2 Permissions] in the table at Enabling logging from Amazon Web
        Services services. The contents of the policy must include two statements. One statement enables gener

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ValidationException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_delivery_destination_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DeliveryDestinationPolicyWithRawResponse:
        return self._with_raw_response


class AsyncDeliveryDestinationPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeliveryDestinationPolicyWithRawResponse(client, server, auth)

    async def delete_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a delivery destination policy. For more information about these policies, see
        PutDeliveryDestinationPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ValidationException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_delivery_destination_policy(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetGetDeliveryDestinationPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the delivery destination policy assigned to the delivery destination that you specify. For more
        information about delivery destinations and their policies, see PutDeliveryDestinationPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_delivery_destination_policy(x_amz_target, request_options=request_options)
        )

    async def put_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetPutDeliveryDestinationPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates and assigns an IAM policy that grants permissions to CloudWatch Logs to deliver logs cross-account to
        a specified destination in this account. To configure the delivery of logs from an Amazon Web Services service
        in another account to a logs delivery destination in the current account, you must do the following: Create a
        delivery source, which is a logical object that represents the resource that is actually sending the logs. For
        more information, see PutDeliverySource. Create a delivery destination, which is a logical object that
        represents the actual delivery destination. For more information, see PutDeliveryDestination. Use this operation
        in the destination account to assign an IAM policy to the destination. This policy allows delivery to that
        destination. Create a delivery by pairing exactly one delivery source and one delivery destination. For more
        information, see CreateDelivery. Only some Amazon Web Services services support being configured as a delivery
        source. These services are listed as Supported [V2 Permissions] in the table at Enabling logging from Amazon Web
        Services services. The contents of the policy must include two statements. One statement enables gener

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ResourceNotFoundException; ValidationException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_delivery_destination_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeliveryDestinationPolicyWithRawResponse:
        return self._with_raw_response


class DeliveryDestinationPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeliveryDestinationPolicyErrorBody]:
        """Deletes a delivery destination policy. For more information about these policies, see
        PutDeliveryDestinationPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeliveryDestinationPolicy"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_delivery_destination_policy_error_mapper,
            request_options=request_options,
        )

    def get_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetGetDeliveryDestinationPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeliveryDestinationPolicyErrorBody]:
        """Retrieves the delivery destination policy assigned to the delivery destination that you specify. For more
        information about delivery destinations and their policies, see PutDeliveryDestinationPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeliveryDestinationPolicy"),
            headers=[
                param[XAmzTargetGetDeliveryDestinationPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_delivery_destination_policy_error_mapper,
            request_options=request_options,
        )

    def put_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetPutDeliveryDestinationPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutDeliveryDestinationPolicyErrorBody]:
        """Creates and assigns an IAM policy that grants permissions to CloudWatch Logs to deliver logs cross-account to
        a specified destination in this account. To configure the delivery of logs from an Amazon Web Services service
        in another account to a logs delivery destination in the current account, you must do the following: Create a
        delivery source, which is a logical object that represents the resource that is actually sending the logs. For
        more information, see PutDeliverySource. Create a delivery destination, which is a logical object that
        represents the actual delivery destination. For more information, see PutDeliveryDestination. Use this operation
        in the destination account to assign an IAM policy to the destination. This policy allows delivery to that
        destination. Create a delivery by pairing exactly one delivery source and one delivery destination. For more
        information, see CreateDelivery. Only some Amazon Web Services services support being configured as a delivery
        source. These services are listed as Supported [V2 Permissions] in the table at Enabling logging from Amazon Web
        Services services. The contents of the policy must include two statements. One statement enables gener

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDeliveryDestinationPolicy"),
            headers=[
                param[XAmzTargetPutDeliveryDestinationPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_delivery_destination_policy_error_mapper,
            request_options=request_options,
        )


class AsyncDeliveryDestinationPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeliveryDestinationPolicyErrorBody]:
        """Deletes a delivery destination policy. For more information about these policies, see
        PutDeliveryDestinationPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeliveryDestinationPolicy"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_delivery_destination_policy_error_mapper,
            request_options=request_options,
        )

    async def get_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetGetDeliveryDestinationPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeliveryDestinationPolicyErrorBody]:
        """Retrieves the delivery destination policy assigned to the delivery destination that you specify. For more
        information about delivery destinations and their policies, see PutDeliveryDestinationPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeliveryDestinationPolicy"),
            headers=[
                param[XAmzTargetGetDeliveryDestinationPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_delivery_destination_policy_error_mapper,
            request_options=request_options,
        )

    async def put_delivery_destination_policy(
        self,
        x_amz_target: XAmzTargetPutDeliveryDestinationPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutDeliveryDestinationPolicyErrorBody]:
        """Creates and assigns an IAM policy that grants permissions to CloudWatch Logs to deliver logs cross-account to
        a specified destination in this account. To configure the delivery of logs from an Amazon Web Services service
        in another account to a logs delivery destination in the current account, you must do the following: Create a
        delivery source, which is a logical object that represents the resource that is actually sending the logs. For
        more information, see PutDeliverySource. Create a delivery destination, which is a logical object that
        represents the actual delivery destination. For more information, see PutDeliveryDestination. Use this operation
        in the destination account to assign an IAM policy to the destination. This policy allows delivery to that
        destination. Create a delivery by pairing exactly one delivery source and one delivery destination. For more
        information, see CreateDelivery. Only some Amazon Web Services services support being configured as a delivery
        source. These services are listed as Supported [V2 Permissions] in the table at Enabling logging from Amazon Web
        Services services. The contents of the policy must include two statements. One statement enables gener

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDeliveryDestinationPolicy"),
            headers=[
                param[XAmzTargetPutDeliveryDestinationPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_delivery_destination_policy_error_mapper,
            request_options=request_options,
        )
