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
from ..errors.add_workload_error import AddWorkloadErrorBody, add_workload_error_mapper
from ..errors.describe_workload_error import DescribeWorkloadErrorBody, describe_workload_error_mapper
from ..errors.list_workloads_error import ListWorkloadsErrorBody, list_workloads_error_mapper
from ..errors.remove_workload_error import RemoveWorkloadErrorBody, remove_workload_error_mapper
from ..errors.update_workload_error import UpdateWorkloadErrorBody, update_workload_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_workload_api import XAmzTargetAmazonCloudWatchWorkloadApiOrStr
from ..models.enums.x_amz_target_describe_workload import XAmzTargetDescribeWorkloadOrStr
from ..models.enums.x_amz_target_list_workloads import XAmzTargetListWorkloadsOrStr
from ..models.enums.x_amz_target_remove_workload import XAmzTargetRemoveWorkloadOrStr
from ..models.enums.x_amz_target_update_workload import XAmzTargetUpdateWorkloadOrStr
from ..server.server import Server


class WorkloadApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkloadApiWithRawResponse(client, server, auth)

    def add_workload(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchWorkloadApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a workload to a component. Each component can have at most five workloads.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_workload(x_amz_target, request_options=request_options))

    def describe_workload(
        self, x_amz_target: XAmzTargetDescribeWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes a workload and its configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_workload(x_amz_target, request_options=request_options))

    def list_workloads(
        self, x_amz_target: XAmzTargetListWorkloadsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the workloads that are configured on a given component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_workloads(x_amz_target, request_options=request_options))

    def remove_workload(
        self, x_amz_target: XAmzTargetRemoveWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Remove workload from a component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.remove_workload(x_amz_target, request_options=request_options))

    def update_workload(
        self, x_amz_target: XAmzTargetUpdateWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds a workload to a component. Each component can have at most five workloads.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_workload(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> WorkloadApiWithRawResponse:
        return self._with_raw_response


class AsyncWorkloadApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkloadApiWithRawResponse(client, server, auth)

    async def add_workload(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchWorkloadApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a workload to a component. Each component can have at most five workloads.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_workload(x_amz_target, request_options=request_options))

    async def describe_workload(
        self, x_amz_target: XAmzTargetDescribeWorkloadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes a workload and its configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_workload(x_amz_target, request_options=request_options))

    async def list_workloads(
        self, x_amz_target: XAmzTargetListWorkloadsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the workloads that are configured on a given component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_workloads(x_amz_target, request_options=request_options))

    async def remove_workload(
        self, x_amz_target: XAmzTargetRemoveWorkloadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Remove workload from a component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.remove_workload(x_amz_target, request_options=request_options))

    async def update_workload(
        self, x_amz_target: XAmzTargetUpdateWorkloadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds a workload to a component. Each component can have at most five workloads.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_workload(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWorkloadApiWithRawResponse:
        return self._with_raw_response


class WorkloadApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_workload(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchWorkloadApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddWorkloadErrorBody]:
        """Adds a workload to a component. Each component can have at most five workloads.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#AddWorkload"),
            headers=[
                param[XAmzTargetAmazonCloudWatchWorkloadApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_workload_error_mapper,
            request_options=request_options,
        )

    def describe_workload(
        self, x_amz_target: XAmzTargetDescribeWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeWorkloadErrorBody]:
        """Describes a workload and its configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeWorkload"),
            headers=[
                param[XAmzTargetDescribeWorkloadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_workload_error_mapper,
            request_options=request_options,
        )

    def list_workloads(
        self, x_amz_target: XAmzTargetListWorkloadsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListWorkloadsErrorBody]:
        """Lists the workloads that are configured on a given component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListWorkloads"),
            headers=[
                param[XAmzTargetListWorkloadsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_workloads_error_mapper,
            request_options=request_options,
        )

    def remove_workload(
        self, x_amz_target: XAmzTargetRemoveWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveWorkloadErrorBody]:
        """Remove workload from a component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#RemoveWorkload"),
            headers=[
                param[XAmzTargetRemoveWorkloadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_workload_error_mapper,
            request_options=request_options,
        )

    def update_workload(
        self, x_amz_target: XAmzTargetUpdateWorkloadOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateWorkloadErrorBody]:
        """Adds a workload to a component. Each component can have at most five workloads.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateWorkload"),
            headers=[
                param[XAmzTargetUpdateWorkloadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_workload_error_mapper,
            request_options=request_options,
        )


class AsyncWorkloadApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_workload(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchWorkloadApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddWorkloadErrorBody]:
        """Adds a workload to a component. Each component can have at most five workloads.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#AddWorkload"),
            headers=[
                param[XAmzTargetAmazonCloudWatchWorkloadApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_workload_error_mapper,
            request_options=request_options,
        )

    async def describe_workload(
        self, x_amz_target: XAmzTargetDescribeWorkloadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeWorkloadErrorBody]:
        """Describes a workload and its configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeWorkload"),
            headers=[
                param[XAmzTargetDescribeWorkloadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_workload_error_mapper,
            request_options=request_options,
        )

    async def list_workloads(
        self, x_amz_target: XAmzTargetListWorkloadsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListWorkloadsErrorBody]:
        """Lists the workloads that are configured on a given component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListWorkloads"),
            headers=[
                param[XAmzTargetListWorkloadsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_workloads_error_mapper,
            request_options=request_options,
        )

    async def remove_workload(
        self, x_amz_target: XAmzTargetRemoveWorkloadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveWorkloadErrorBody]:
        """Remove workload from a component.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#RemoveWorkload"),
            headers=[
                param[XAmzTargetRemoveWorkloadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_workload_error_mapper,
            request_options=request_options,
        )

    async def update_workload(
        self, x_amz_target: XAmzTargetUpdateWorkloadOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateWorkloadErrorBody]:
        """Adds a workload to a component. Each component can have at most five workloads.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateWorkload"),
            headers=[
                param[XAmzTargetUpdateWorkloadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_workload_error_mapper,
            request_options=request_options,
        )
