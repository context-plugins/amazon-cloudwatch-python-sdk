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
from ..errors.create_component_error import CreateComponentErrorBody, create_component_error_mapper
from ..errors.delete_component_error import DeleteComponentErrorBody, delete_component_error_mapper
from ..errors.describe_component_error import DescribeComponentErrorBody, describe_component_error_mapper
from ..errors.list_components_error import ListComponentsErrorBody, list_components_error_mapper
from ..errors.update_component_error import UpdateComponentErrorBody, update_component_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_component_api import XAmzTargetAmazonCloudWatchComponentApiOrStr
from ..models.enums.x_amz_target_delete_component import XAmzTargetDeleteComponentOrStr
from ..models.enums.x_amz_target_describe_component import XAmzTargetDescribeComponentOrStr
from ..models.enums.x_amz_target_list_components import XAmzTargetListComponentsOrStr
from ..models.enums.x_amz_target_update_component import XAmzTargetUpdateComponentOrStr
from ..server.server import Server


class Component:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ComponentWithRawResponse(client, server, auth)

    def create_component(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchComponentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a custom component by grouping similar standalone instances to monitor.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_component(x_amz_target, request_options=request_options))

    def delete_component(
        self, x_amz_target: XAmzTargetDeleteComponentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Ungroups a custom component. When you ungroup custom components, all applicable monitors that are set up for
        the component are removed and the instances revert to their standalone status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_component(x_amz_target, request_options=request_options))

    def describe_component(
        self, x_amz_target: XAmzTargetDescribeComponentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes a component and lists the resources that are grouped together in a component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_component(x_amz_target, request_options=request_options))

    def list_components(
        self, x_amz_target: XAmzTargetListComponentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the auto-grouped, standalone, and custom components of the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_components(x_amz_target, request_options=request_options))

    def update_component(
        self, x_amz_target: XAmzTargetUpdateComponentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the custom component name and/or the list of resources that make up the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_component(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ComponentWithRawResponse:
        return self._with_raw_response


class AsyncComponent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncComponentWithRawResponse(client, server, auth)

    async def create_component(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchComponentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a custom component by grouping similar standalone instances to monitor.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_component(x_amz_target, request_options=request_options))

    async def delete_component(
        self, x_amz_target: XAmzTargetDeleteComponentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Ungroups a custom component. When you ungroup custom components, all applicable monitors that are set up for
        the component are removed and the instances revert to their standalone status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_component(x_amz_target, request_options=request_options))

    async def describe_component(
        self,
        x_amz_target: XAmzTargetDescribeComponentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a component and lists the resources that are grouped together in a component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_component(x_amz_target, request_options=request_options))

    async def list_components(
        self, x_amz_target: XAmzTargetListComponentsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the auto-grouped, standalone, and custom components of the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_components(x_amz_target, request_options=request_options))

    async def update_component(
        self, x_amz_target: XAmzTargetUpdateComponentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the custom component name and/or the list of resources that make up the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_component(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncComponentWithRawResponse:
        return self._with_raw_response


class ComponentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_component(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchComponentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateComponentErrorBody]:
        """Creates a custom component by grouping similar standalone instances to monitor.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#CreateComponent"),
            headers=[
                param[XAmzTargetAmazonCloudWatchComponentApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_component_error_mapper,
            request_options=request_options,
        )

    def delete_component(
        self, x_amz_target: XAmzTargetDeleteComponentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteComponentErrorBody]:
        """Ungroups a custom component. When you ungroup custom components, all applicable monitors that are set up for
        the component are removed and the instances revert to their standalone status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DeleteComponent"),
            headers=[
                param[XAmzTargetDeleteComponentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_component_error_mapper,
            request_options=request_options,
        )

    def describe_component(
        self, x_amz_target: XAmzTargetDescribeComponentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeComponentErrorBody]:
        """Describes a component and lists the resources that are grouped together in a component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeComponent"),
            headers=[
                param[XAmzTargetDescribeComponentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_component_error_mapper,
            request_options=request_options,
        )

    def list_components(
        self, x_amz_target: XAmzTargetListComponentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListComponentsErrorBody]:
        """Lists the auto-grouped, standalone, and custom components of the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListComponents"),
            headers=[
                param[XAmzTargetListComponentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_components_error_mapper,
            request_options=request_options,
        )

    def update_component(
        self, x_amz_target: XAmzTargetUpdateComponentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateComponentErrorBody]:
        """Updates the custom component name and/or the list of resources that make up the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateComponent"),
            headers=[
                param[XAmzTargetUpdateComponentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_component_error_mapper,
            request_options=request_options,
        )


class AsyncComponentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_component(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchComponentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateComponentErrorBody]:
        """Creates a custom component by grouping similar standalone instances to monitor.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#CreateComponent"),
            headers=[
                param[XAmzTargetAmazonCloudWatchComponentApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_component_error_mapper,
            request_options=request_options,
        )

    async def delete_component(
        self, x_amz_target: XAmzTargetDeleteComponentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteComponentErrorBody]:
        """Ungroups a custom component. When you ungroup custom components, all applicable monitors that are set up for
        the component are removed and the instances revert to their standalone status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DeleteComponent"),
            headers=[
                param[XAmzTargetDeleteComponentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_component_error_mapper,
            request_options=request_options,
        )

    async def describe_component(
        self,
        x_amz_target: XAmzTargetDescribeComponentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeComponentErrorBody]:
        """Describes a component and lists the resources that are grouped together in a component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeComponent"),
            headers=[
                param[XAmzTargetDescribeComponentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_component_error_mapper,
            request_options=request_options,
        )

    async def list_components(
        self, x_amz_target: XAmzTargetListComponentsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListComponentsErrorBody]:
        """Lists the auto-grouped, standalone, and custom components of the application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListComponents"),
            headers=[
                param[XAmzTargetListComponentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_components_error_mapper,
            request_options=request_options,
        )

    async def update_component(
        self, x_amz_target: XAmzTargetUpdateComponentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateComponentErrorBody]:
        """Updates the custom component name and/or the list of resources that make up the component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateComponent"),
            headers=[
                param[XAmzTargetUpdateComponentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_component_error_mapper,
            request_options=request_options,
        )
