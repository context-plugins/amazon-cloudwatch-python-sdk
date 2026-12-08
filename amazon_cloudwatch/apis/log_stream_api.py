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
from ..errors.create_log_stream_error import CreateLogStreamErrorBody, create_log_stream_error_mapper
from ..errors.delete_log_stream_error import DeleteLogStreamErrorBody, delete_log_stream_error_mapper
from ..errors.describe_log_streams_error import DescribeLogStreamsErrorBody, describe_log_streams_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_log_stream_api import XAmzTargetAmazonCloudWatchLogStreamApiOrStr
from ..models.enums.x_amz_target_delete_log_stream import XAmzTargetDeleteLogStreamOrStr
from ..models.enums.x_amz_target_describe_log_streams import XAmzTargetDescribeLogStreamsOrStr
from ..server.server import Server


class LogStreamApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LogStreamApiWithRawResponse(client, server, auth)

    def create_log_stream(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogStreamApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a log stream for the specified log group. A log stream is a sequence of log events that originate
        from a single source, such as an application instance or a resource that is being monitored. There is no limit
        on the number of log streams that you can create for a log group. There is a limit of 50 TPS on CreateLogStream
        operations, after which transactions are throttled. You must use the following guidelines when naming a log
        stream: Log stream names must be unique within the log group. Log stream names can be between 1 and 512
        characters long. Don't use ':' (colon) or '*' (asterisk) characters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceAlreadyExistsException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_log_stream(x_amz_target, request_options=request_options))

    def delete_log_stream(
        self, x_amz_target: XAmzTargetDeleteLogStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified log stream and permanently deletes all the archived log events associated with the log
        stream.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_log_stream(x_amz_target, request_options=request_options))

    def describe_log_streams(
        self, x_amz_target: XAmzTargetDescribeLogStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the log streams for the specified log group. You can list all the log streams or filter the results by
        prefix. You can also control how the results are ordered. You can specify the log group to search by using
        either logGroupIdentifier or logGroupName. You must include one of these two parameters, but you can't include
        both. This operation has a limit of 25 transactions per second, after which transactions are throttled. If you
        are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view
        data from the linked source accounts. For more information, see CloudWatch cross-account observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_log_streams(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LogStreamApiWithRawResponse:
        return self._with_raw_response


class AsyncLogStreamApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLogStreamApiWithRawResponse(client, server, auth)

    async def create_log_stream(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogStreamApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a log stream for the specified log group. A log stream is a sequence of log events that originate
        from a single source, such as an application instance or a resource that is being monitored. There is no limit
        on the number of log streams that you can create for a log group. There is a limit of 50 TPS on CreateLogStream
        operations, after which transactions are throttled. You must use the following guidelines when naming a log
        stream: Log stream names must be unique within the log group. Log stream names can be between 1 and 512
        characters long. Don't use ':' (colon) or '*' (asterisk) characters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceAlreadyExistsException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_log_stream(x_amz_target, request_options=request_options))

    async def delete_log_stream(
        self, x_amz_target: XAmzTargetDeleteLogStreamOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified log stream and permanently deletes all the archived log events associated with the log
        stream.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_log_stream(x_amz_target, request_options=request_options))

    async def describe_log_streams(
        self,
        x_amz_target: XAmzTargetDescribeLogStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the log streams for the specified log group. You can list all the log streams or filter the results by
        prefix. You can also control how the results are ordered. You can specify the log group to search by using
        either logGroupIdentifier or logGroupName. You must include one of these two parameters, but you can't include
        both. This operation has a limit of 25 transactions per second, after which transactions are throttled. If you
        are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view
        data from the linked source accounts. For more information, see CloudWatch cross-account observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_log_streams(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLogStreamApiWithRawResponse:
        return self._with_raw_response


class LogStreamApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_log_stream(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogStreamApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLogStreamErrorBody]:
        """Creates a log stream for the specified log group. A log stream is a sequence of log events that originate
        from a single source, such as an application instance or a resource that is being monitored. There is no limit
        on the number of log streams that you can create for a log group. There is a limit of 50 TPS on CreateLogStream
        operations, after which transactions are throttled. You must use the following guidelines when naming a log
        stream: Log stream names must be unique within the log group. Log stream names can be between 1 and 512
        characters long. Don't use ':' (colon) or '*' (asterisk) characters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLogStream"),
            headers=[
                param[XAmzTargetAmazonCloudWatchLogStreamApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_log_stream_error_mapper,
            request_options=request_options,
        )

    def delete_log_stream(
        self, x_amz_target: XAmzTargetDeleteLogStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLogStreamErrorBody]:
        """Deletes the specified log stream and permanently deletes all the archived log events associated with the log
        stream.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLogStream"),
            headers=[
                param[XAmzTargetDeleteLogStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_log_stream_error_mapper,
            request_options=request_options,
        )

    def describe_log_streams(
        self, x_amz_target: XAmzTargetDescribeLogStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLogStreamsErrorBody]:
        """Lists the log streams for the specified log group. You can list all the log streams or filter the results by
        prefix. You can also control how the results are ordered. You can specify the log group to search by using
        either logGroupIdentifier or logGroupName. You must include one of these two parameters, but you can't include
        both. This operation has a limit of 25 transactions per second, after which transactions are throttled. If you
        are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view
        data from the linked source accounts. For more information, see CloudWatch cross-account observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLogStreams"),
            headers=[
                param[XAmzTargetDescribeLogStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_log_streams_error_mapper,
            request_options=request_options,
        )


class AsyncLogStreamApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_log_stream(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogStreamApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLogStreamErrorBody]:
        """Creates a log stream for the specified log group. A log stream is a sequence of log events that originate
        from a single source, such as an application instance or a resource that is being monitored. There is no limit
        on the number of log streams that you can create for a log group. There is a limit of 50 TPS on CreateLogStream
        operations, after which transactions are throttled. You must use the following guidelines when naming a log
        stream: Log stream names must be unique within the log group. Log stream names can be between 1 and 512
        characters long. Don't use ':' (colon) or '*' (asterisk) characters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLogStream"),
            headers=[
                param[XAmzTargetAmazonCloudWatchLogStreamApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_log_stream_error_mapper,
            request_options=request_options,
        )

    async def delete_log_stream(
        self, x_amz_target: XAmzTargetDeleteLogStreamOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLogStreamErrorBody]:
        """Deletes the specified log stream and permanently deletes all the archived log events associated with the log
        stream.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLogStream"),
            headers=[
                param[XAmzTargetDeleteLogStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_log_stream_error_mapper,
            request_options=request_options,
        )

    async def describe_log_streams(
        self,
        x_amz_target: XAmzTargetDescribeLogStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLogStreamsErrorBody]:
        """Lists the log streams for the specified log group. You can list all the log streams or filter the results by
        prefix. You can also control how the results are ordered. You can specify the log group to search by using
        either logGroupIdentifier or logGroupName. You must include one of these two parameters, but you can't include
        both. This operation has a limit of 25 transactions per second, after which transactions are throttled. If you
        are using CloudWatch cross-account observability, you can use this operation in a monitoring account and view
        data from the linked source accounts. For more information, see CloudWatch cross-account observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLogStreams"),
            headers=[
                param[XAmzTargetDescribeLogStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_log_streams_error_mapper,
            request_options=request_options,
        )
