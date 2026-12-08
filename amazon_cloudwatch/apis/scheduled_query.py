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
from ..errors.create_scheduled_query_error import CreateScheduledQueryErrorBody, create_scheduled_query_error_mapper
from ..errors.delete_scheduled_query_error import DeleteScheduledQueryErrorBody, delete_scheduled_query_error_mapper
from ..errors.get_scheduled_query_error import GetScheduledQueryErrorBody, get_scheduled_query_error_mapper
from ..errors.list_scheduled_queries_error import ListScheduledQueriesErrorBody, list_scheduled_queries_error_mapper
from ..errors.update_scheduled_query_error import UpdateScheduledQueryErrorBody, update_scheduled_query_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_scheduled_query_api import (
    XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr,
)
from ..models.enums.x_amz_target_delete_scheduled_query import XAmzTargetDeleteScheduledQueryOrStr
from ..models.enums.x_amz_target_get_scheduled_query import XAmzTargetGetScheduledQueryOrStr
from ..models.enums.x_amz_target_list_scheduled_queries import XAmzTargetListScheduledQueriesOrStr
from ..models.enums.x_amz_target_update_scheduled_query import XAmzTargetUpdateScheduledQueryOrStr
from ..server.server import Server


class ScheduledQuery:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ScheduledQueryWithRawResponse(client, server, auth)

    def create_scheduled_query(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a scheduled query that runs CloudWatch Logs Insights queries at regular intervals. Scheduled queries
        enable proactive monitoring by automatically executing queries to detect patterns and anomalies in your log
        data. Query results can be delivered to Amazon S3 for analysis or further processing.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConflictException; ResourceNotFoundException;
                ServiceQuotaExceededException; ThrottlingException; ValidationException InternalServerException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_scheduled_query(x_amz_target, request_options=request_options))

    def delete_scheduled_query(
        self, x_amz_target: XAmzTargetDeleteScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a scheduled query and stops all future executions. This operation also removes any configured actions
        and associated resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_scheduled_query(x_amz_target, request_options=request_options))

    def get_scheduled_query(
        self, x_amz_target: XAmzTargetGetScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details about a specific scheduled query, including its configuration, execution status, and
        metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_scheduled_query(x_amz_target, request_options=request_options))

    def list_scheduled_queries(
        self, x_amz_target: XAmzTargetListScheduledQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all scheduled queries in your account and region. You can filter results by state to show only enabled
        or disabled queries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ThrottlingException; ValidationException InternalServerException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.list_scheduled_queries(x_amz_target, request_options=request_options))

    def update_scheduled_query(
        self, x_amz_target: XAmzTargetUpdateScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing scheduled query with new configuration. This operation uses PUT semantics, allowing
        modification of query parameters, schedule, and destinations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConflictException; ResourceNotFoundException; ThrottlingException;
                ValidationException InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_scheduled_query(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ScheduledQueryWithRawResponse:
        return self._with_raw_response


class AsyncScheduledQuery:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncScheduledQueryWithRawResponse(client, server, auth)

    async def create_scheduled_query(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a scheduled query that runs CloudWatch Logs Insights queries at regular intervals. Scheduled queries
        enable proactive monitoring by automatically executing queries to detect patterns and anomalies in your log
        data. Query results can be delivered to Amazon S3 for analysis or further processing.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConflictException; ResourceNotFoundException;
                ServiceQuotaExceededException; ThrottlingException; ValidationException InternalServerException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_scheduled_query(x_amz_target, request_options=request_options)
        )

    async def delete_scheduled_query(
        self,
        x_amz_target: XAmzTargetDeleteScheduledQueryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a scheduled query and stops all future executions. This operation also removes any configured actions
        and associated resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_scheduled_query(x_amz_target, request_options=request_options)
        )

    async def get_scheduled_query(
        self,
        x_amz_target: XAmzTargetGetScheduledQueryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about a specific scheduled query, including its configuration, execution status, and
        metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_scheduled_query(x_amz_target, request_options=request_options))

    async def list_scheduled_queries(
        self,
        x_amz_target: XAmzTargetListScheduledQueriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all scheduled queries in your account and region. You can filter results by state to show only enabled
        or disabled queries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ThrottlingException; ValidationException InternalServerException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_scheduled_queries(x_amz_target, request_options=request_options)
        )

    async def update_scheduled_query(
        self,
        x_amz_target: XAmzTargetUpdateScheduledQueryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing scheduled query with new configuration. This operation uses PUT semantics, allowing
        modification of query parameters, schedule, and destinations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConflictException; ResourceNotFoundException; ThrottlingException;
                ValidationException InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_scheduled_query(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncScheduledQueryWithRawResponse:
        return self._with_raw_response


class ScheduledQueryWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_scheduled_query(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateScheduledQueryErrorBody]:
        """Creates a scheduled query that runs CloudWatch Logs Insights queries at regular intervals. Scheduled queries
        enable proactive monitoring by automatically executing queries to detect patterns and anomalies in your log
        data. Query results can be delivered to Amazon S3 for analysis or further processing.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateScheduledQuery"),
            headers=[
                param[XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_scheduled_query_error_mapper,
            request_options=request_options,
        )

    def delete_scheduled_query(
        self, x_amz_target: XAmzTargetDeleteScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteScheduledQueryErrorBody]:
        """Deletes a scheduled query and stops all future executions. This operation also removes any configured actions
        and associated resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteScheduledQuery"),
            headers=[
                param[XAmzTargetDeleteScheduledQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_scheduled_query_error_mapper,
            request_options=request_options,
        )

    def get_scheduled_query(
        self, x_amz_target: XAmzTargetGetScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetScheduledQueryErrorBody]:
        """Retrieves details about a specific scheduled query, including its configuration, execution status, and
        metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetScheduledQuery"),
            headers=[
                param[XAmzTargetGetScheduledQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_scheduled_query_error_mapper,
            request_options=request_options,
        )

    def list_scheduled_queries(
        self, x_amz_target: XAmzTargetListScheduledQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListScheduledQueriesErrorBody]:
        """Lists all scheduled queries in your account and region. You can filter results by state to show only enabled
        or disabled queries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListScheduledQueries"),
            headers=[
                param[XAmzTargetListScheduledQueriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_scheduled_queries_error_mapper,
            request_options=request_options,
        )

    def update_scheduled_query(
        self, x_amz_target: XAmzTargetUpdateScheduledQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateScheduledQueryErrorBody]:
        """Updates an existing scheduled query with new configuration. This operation uses PUT semantics, allowing
        modification of query parameters, schedule, and destinations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateScheduledQuery"),
            headers=[
                param[XAmzTargetUpdateScheduledQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_scheduled_query_error_mapper,
            request_options=request_options,
        )


class AsyncScheduledQueryWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_scheduled_query(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateScheduledQueryErrorBody]:
        """Creates a scheduled query that runs CloudWatch Logs Insights queries at regular intervals. Scheduled queries
        enable proactive monitoring by automatically executing queries to detect patterns and anomalies in your log
        data. Query results can be delivered to Amazon S3 for analysis or further processing.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateScheduledQuery"),
            headers=[
                param[XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_scheduled_query_error_mapper,
            request_options=request_options,
        )

    async def delete_scheduled_query(
        self,
        x_amz_target: XAmzTargetDeleteScheduledQueryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteScheduledQueryErrorBody]:
        """Deletes a scheduled query and stops all future executions. This operation also removes any configured actions
        and associated resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteScheduledQuery"),
            headers=[
                param[XAmzTargetDeleteScheduledQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_scheduled_query_error_mapper,
            request_options=request_options,
        )

    async def get_scheduled_query(
        self,
        x_amz_target: XAmzTargetGetScheduledQueryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetScheduledQueryErrorBody]:
        """Retrieves details about a specific scheduled query, including its configuration, execution status, and
        metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetScheduledQuery"),
            headers=[
                param[XAmzTargetGetScheduledQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_scheduled_query_error_mapper,
            request_options=request_options,
        )

    async def list_scheduled_queries(
        self,
        x_amz_target: XAmzTargetListScheduledQueriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListScheduledQueriesErrorBody]:
        """Lists all scheduled queries in your account and region. You can filter results by state to show only enabled
        or disabled queries.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListScheduledQueries"),
            headers=[
                param[XAmzTargetListScheduledQueriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_scheduled_queries_error_mapper,
            request_options=request_options,
        )

    async def update_scheduled_query(
        self,
        x_amz_target: XAmzTargetUpdateScheduledQueryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateScheduledQueryErrorBody]:
        """Updates an existing scheduled query with new configuration. This operation uses PUT semantics, allowing
        modification of query parameters, schedule, and destinations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateScheduledQuery"),
            headers=[
                param[XAmzTargetUpdateScheduledQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_scheduled_query_error_mapper,
            request_options=request_options,
        )
