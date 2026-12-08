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
from ..errors.create_log_pattern_error import CreateLogPatternErrorBody, create_log_pattern_error_mapper
from ..errors.delete_log_pattern_error import DeleteLogPatternErrorBody, delete_log_pattern_error_mapper
from ..errors.describe_log_pattern_error import DescribeLogPatternErrorBody, describe_log_pattern_error_mapper
from ..errors.list_log_patterns_error import ListLogPatternsErrorBody, list_log_patterns_error_mapper
from ..errors.update_log_pattern_error import UpdateLogPatternErrorBody, update_log_pattern_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_log_pattern_api import XAmzTargetAmazonCloudWatchLogPatternApiOrStr
from ..models.enums.x_amz_target_delete_log_pattern import XAmzTargetDeleteLogPatternOrStr
from ..models.enums.x_amz_target_describe_log_pattern import XAmzTargetDescribeLogPatternOrStr
from ..models.enums.x_amz_target_list_log_patterns import XAmzTargetListLogPatternsOrStr
from ..models.enums.x_amz_target_update_log_pattern import XAmzTargetUpdateLogPatternOrStr
from ..server.server import Server


class LogPatternApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LogPatternApiWithRawResponse(client, server, auth)

    def create_log_pattern(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogPatternApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an log pattern to a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_log_pattern(x_amz_target, request_options=request_options))

    def delete_log_pattern(
        self, x_amz_target: XAmzTargetDeleteLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified log pattern from a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ValidationException InternalServerException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_log_pattern(x_amz_target, request_options=request_options))

    def describe_log_pattern(
        self, x_amz_target: XAmzTargetDescribeLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describe a specific log pattern from a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_log_pattern(x_amz_target, request_options=request_options))

    def list_log_patterns(
        self, x_amz_target: XAmzTargetListLogPatternsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the log patterns in the specific log LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_log_patterns(x_amz_target, request_options=request_options))

    def update_log_pattern(
        self, x_amz_target: XAmzTargetUpdateLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds a log pattern to a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_log_pattern(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LogPatternApiWithRawResponse:
        return self._with_raw_response


class AsyncLogPatternApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLogPatternApiWithRawResponse(client, server, auth)

    async def create_log_pattern(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogPatternApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an log pattern to a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_log_pattern(x_amz_target, request_options=request_options))

    async def delete_log_pattern(
        self, x_amz_target: XAmzTargetDeleteLogPatternOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified log pattern from a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ValidationException InternalServerException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_log_pattern(x_amz_target, request_options=request_options))

    async def describe_log_pattern(
        self,
        x_amz_target: XAmzTargetDescribeLogPatternOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describe a specific log pattern from a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_log_pattern(x_amz_target, request_options=request_options))

    async def list_log_patterns(
        self, x_amz_target: XAmzTargetListLogPatternsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the log patterns in the specific log LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_log_patterns(x_amz_target, request_options=request_options))

    async def update_log_pattern(
        self, x_amz_target: XAmzTargetUpdateLogPatternOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds a log pattern to a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceInUseException; ValidationException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_log_pattern(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLogPatternApiWithRawResponse:
        return self._with_raw_response


class LogPatternApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_log_pattern(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogPatternApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLogPatternErrorBody]:
        """Adds an log pattern to a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#CreateLogPattern"),
            headers=[
                param[XAmzTargetAmazonCloudWatchLogPatternApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_log_pattern_error_mapper,
            request_options=request_options,
        )

    def delete_log_pattern(
        self, x_amz_target: XAmzTargetDeleteLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLogPatternErrorBody]:
        """Removes the specified log pattern from a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DeleteLogPattern"),
            headers=[
                param[XAmzTargetDeleteLogPatternOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_log_pattern_error_mapper,
            request_options=request_options,
        )

    def describe_log_pattern(
        self, x_amz_target: XAmzTargetDescribeLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLogPatternErrorBody]:
        """Describe a specific log pattern from a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeLogPattern"),
            headers=[
                param[XAmzTargetDescribeLogPatternOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_log_pattern_error_mapper,
            request_options=request_options,
        )

    def list_log_patterns(
        self, x_amz_target: XAmzTargetListLogPatternsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLogPatternsErrorBody]:
        """Lists the log patterns in the specific log LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListLogPatterns"),
            headers=[
                param[XAmzTargetListLogPatternsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_log_patterns_error_mapper,
            request_options=request_options,
        )

    def update_log_pattern(
        self, x_amz_target: XAmzTargetUpdateLogPatternOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateLogPatternErrorBody]:
        """Adds a log pattern to a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateLogPattern"),
            headers=[
                param[XAmzTargetUpdateLogPatternOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_log_pattern_error_mapper,
            request_options=request_options,
        )


class AsyncLogPatternApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_log_pattern(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogPatternApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLogPatternErrorBody]:
        """Adds an log pattern to a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#CreateLogPattern"),
            headers=[
                param[XAmzTargetAmazonCloudWatchLogPatternApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_log_pattern_error_mapper,
            request_options=request_options,
        )

    async def delete_log_pattern(
        self, x_amz_target: XAmzTargetDeleteLogPatternOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLogPatternErrorBody]:
        """Removes the specified log pattern from a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DeleteLogPattern"),
            headers=[
                param[XAmzTargetDeleteLogPatternOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_log_pattern_error_mapper,
            request_options=request_options,
        )

    async def describe_log_pattern(
        self,
        x_amz_target: XAmzTargetDescribeLogPatternOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLogPatternErrorBody]:
        """Describe a specific log pattern from a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeLogPattern"),
            headers=[
                param[XAmzTargetDescribeLogPatternOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_log_pattern_error_mapper,
            request_options=request_options,
        )

    async def list_log_patterns(
        self, x_amz_target: XAmzTargetListLogPatternsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLogPatternsErrorBody]:
        """Lists the log patterns in the specific log LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListLogPatterns"),
            headers=[
                param[XAmzTargetListLogPatternsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_log_patterns_error_mapper,
            request_options=request_options,
        )

    async def update_log_pattern(
        self, x_amz_target: XAmzTargetUpdateLogPatternOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateLogPatternErrorBody]:
        """Adds a log pattern to a LogPatternSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateLogPattern"),
            headers=[
                param[XAmzTargetUpdateLogPatternOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_log_pattern_error_mapper,
            request_options=request_options,
        )
