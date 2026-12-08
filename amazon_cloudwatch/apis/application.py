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
from ..errors.create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from ..errors.delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from ..errors.describe_application_error import DescribeApplicationErrorBody, describe_application_error_mapper
from ..errors.list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from ..errors.update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_application_api import XAmzTargetAmazonCloudWatchApplicationApiOrStr
from ..models.enums.x_amz_target_delete_application import XAmzTargetDeleteApplicationOrStr
from ..models.enums.x_amz_target_describe_application import XAmzTargetDescribeApplicationOrStr
from ..models.enums.x_amz_target_list_applications import XAmzTargetListApplicationsOrStr
from ..models.enums.x_amz_target_update_application import XAmzTargetUpdateApplicationOrStr
from ..server.server import Server


class Application:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationWithRawResponse(client, server, auth)

    def create_application(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchApplicationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an application that is created from a resource group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceInUseException; TagsAlreadyExistException;
                ValidationException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_application(x_amz_target, request_options=request_options))

    def delete_application(
        self, x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified application from monitoring. Does not delete the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ValidationException InternalServerException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_application(x_amz_target, request_options=request_options))

    def describe_application(
        self, x_amz_target: XAmzTargetDescribeApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_application(x_amz_target, request_options=request_options))

    def list_applications(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the IDs of the applications that you are monitoring.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_applications(x_amz_target, request_options=request_options))

    def update_application(
        self, x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_application(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ApplicationWithRawResponse:
        return self._with_raw_response


class AsyncApplication:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationWithRawResponse(client, server, auth)

    async def create_application(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchApplicationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an application that is created from a resource group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceInUseException; TagsAlreadyExistException;
                ValidationException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_application(x_amz_target, request_options=request_options))

    async def delete_application(
        self,
        x_amz_target: XAmzTargetDeleteApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified application from monitoring. Does not delete the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ValidationException InternalServerException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_application(x_amz_target, request_options=request_options))

    async def describe_application(
        self,
        x_amz_target: XAmzTargetDescribeApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_application(x_amz_target, request_options=request_options))

    async def list_applications(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the IDs of the applications that you are monitoring.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_applications(x_amz_target, request_options=request_options))

    async def update_application(
        self,
        x_amz_target: XAmzTargetUpdateApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_application(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncApplicationWithRawResponse:
        return self._with_raw_response


class ApplicationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_application(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchApplicationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateApplicationErrorBody]:
        """Adds an application that is created from a resource group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#CreateApplication"),
            headers=[
                param[XAmzTargetAmazonCloudWatchApplicationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    def delete_application(
        self, x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApplicationErrorBody]:
        """Removes the specified application from monitoring. Does not delete the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DeleteApplication"),
            headers=[
                param[XAmzTargetDeleteApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    def describe_application(
        self, x_amz_target: XAmzTargetDescribeApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeApplicationErrorBody]:
        """Describes the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeApplication"),
            headers=[
                param[XAmzTargetDescribeApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_application_error_mapper,
            request_options=request_options,
        )

    def list_applications(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListApplicationsErrorBody]:
        """Lists the IDs of the applications that you are monitoring.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListApplications"),
            headers=[
                param[XAmzTargetListApplicationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    def update_application(
        self, x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateApplicationErrorBody]:
        """Updates the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateApplication"),
            headers=[
                param[XAmzTargetUpdateApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_application(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchApplicationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateApplicationErrorBody]:
        """Adds an application that is created from a resource group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#CreateApplication"),
            headers=[
                param[XAmzTargetAmazonCloudWatchApplicationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    async def delete_application(
        self,
        x_amz_target: XAmzTargetDeleteApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationErrorBody]:
        """Removes the specified application from monitoring. Does not delete the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DeleteApplication"),
            headers=[
                param[XAmzTargetDeleteApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    async def describe_application(
        self,
        x_amz_target: XAmzTargetDescribeApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeApplicationErrorBody]:
        """Describes the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeApplication"),
            headers=[
                param[XAmzTargetDescribeApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_application_error_mapper,
            request_options=request_options,
        )

    async def list_applications(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListApplicationsErrorBody]:
        """Lists the IDs of the applications that you are monitoring.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListApplications"),
            headers=[
                param[XAmzTargetListApplicationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    async def update_application(
        self,
        x_amz_target: XAmzTargetUpdateApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApplicationErrorBody]:
        """Updates the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateApplication"),
            headers=[
                param[XAmzTargetUpdateApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )
