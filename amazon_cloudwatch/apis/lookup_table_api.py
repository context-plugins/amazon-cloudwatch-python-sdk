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
from ..errors.create_lookup_table_error import CreateLookupTableErrorBody, create_lookup_table_error_mapper
from ..errors.delete_lookup_table_error import DeleteLookupTableErrorBody, delete_lookup_table_error_mapper
from ..errors.describe_lookup_tables_error import DescribeLookupTablesErrorBody, describe_lookup_tables_error_mapper
from ..errors.get_lookup_table_error import GetLookupTableErrorBody, get_lookup_table_error_mapper
from ..errors.update_lookup_table_error import UpdateLookupTableErrorBody, update_lookup_table_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_lookup_table_api import (
    XAmzTargetAmazonCloudWatchLookupTableApiOrStr,
)
from ..models.enums.x_amz_target_delete_lookup_table import XAmzTargetDeleteLookupTableOrStr
from ..models.enums.x_amz_target_describe_lookup_tables import XAmzTargetDescribeLookupTablesOrStr
from ..models.enums.x_amz_target_get_lookup_table import XAmzTargetGetLookupTableOrStr
from ..models.enums.x_amz_target_update_lookup_table import XAmzTargetUpdateLookupTableOrStr
from ..server.server import Server


class LookupTableApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LookupTableApiWithRawResponse(client, server, auth)

    def create_lookup_table(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLookupTableApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a lookup table by uploading CSV data or from CloudWatch Logs query results. You can use lookup tables
        to enrich log data in CloudWatch Logs queries with reference data such as user details, application names, or
        error descriptions. The table name must be unique within your account and Region. You must specify either
        tableBody or queryId, but not both. If you use tableBody, the CSV content must include a header row with column
        names, use UTF-8 encoding, and not exceed 10 MB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; LimitExceededException;
                ResourceAlreadyExistsException; ValidationException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_lookup_table(x_amz_target, request_options=request_options))

    def delete_lookup_table(
        self, x_amz_target: XAmzTargetDeleteLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a lookup table permanently. This operation cannot be undone. Queries that reference a deleted table
        will return an error. Before deleting a lookup table, review any saved queries or dashboards that may reference
        it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_lookup_table(x_amz_target, request_options=request_options))

    def describe_lookup_tables(
        self, x_amz_target: XAmzTargetDescribeLookupTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves metadata about lookup tables in your account. You can optionally filter the results by table name
        prefix. Results are sorted by table name in ascending order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_lookup_tables(x_amz_target, request_options=request_options))

    def get_lookup_table(
        self, x_amz_target: XAmzTargetGetLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the full content of a lookup table, including the CSV data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_lookup_table(x_amz_target, request_options=request_options))

    def update_lookup_table(
        self, x_amz_target: XAmzTargetUpdateLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing lookup table by replacing all of its content with new CSV data or CloudWatch Logs query
        results. After the update completes, queries that use this table use the new data. This is a full replacement
        operation. All existing content is replaced. You must specify either tableBody or queryId, but not both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; ResourceNotFoundException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_lookup_table(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LookupTableApiWithRawResponse:
        return self._with_raw_response


class AsyncLookupTableApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLookupTableApiWithRawResponse(client, server, auth)

    async def create_lookup_table(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLookupTableApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a lookup table by uploading CSV data or from CloudWatch Logs query results. You can use lookup tables
        to enrich log data in CloudWatch Logs queries with reference data such as user details, application names, or
        error descriptions. The table name must be unique within your account and Region. You must specify either
        tableBody or queryId, but not both. If you use tableBody, the CSV content must include a header row with column
        names, use UTF-8 encoding, and not exceed 10 MB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; LimitExceededException;
                ResourceAlreadyExistsException; ValidationException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_lookup_table(x_amz_target, request_options=request_options))

    async def delete_lookup_table(
        self,
        x_amz_target: XAmzTargetDeleteLookupTableOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a lookup table permanently. This operation cannot be undone. Queries that reference a deleted table
        will return an error. Before deleting a lookup table, review any saved queries or dashboards that may reference
        it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_lookup_table(x_amz_target, request_options=request_options))

    async def describe_lookup_tables(
        self,
        x_amz_target: XAmzTargetDescribeLookupTablesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves metadata about lookup tables in your account. You can optionally filter the results by table name
        prefix. Results are sorted by table name in ascending order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_lookup_tables(x_amz_target, request_options=request_options)
        )

    async def get_lookup_table(
        self, x_amz_target: XAmzTargetGetLookupTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the full content of a lookup table, including the CSV data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_lookup_table(x_amz_target, request_options=request_options))

    async def update_lookup_table(
        self,
        x_amz_target: XAmzTargetUpdateLookupTableOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing lookup table by replacing all of its content with new CSV data or CloudWatch Logs query
        results. After the update completes, queries that use this table use the new data. This is a full replacement
        operation. All existing content is replaced. You must specify either tableBody or queryId, but not both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; ResourceNotFoundException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_lookup_table(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLookupTableApiWithRawResponse:
        return self._with_raw_response


class LookupTableApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_lookup_table(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLookupTableApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLookupTableErrorBody]:
        """Creates a lookup table by uploading CSV data or from CloudWatch Logs query results. You can use lookup tables
        to enrich log data in CloudWatch Logs queries with reference data such as user details, application names, or
        error descriptions. The table name must be unique within your account and Region. You must specify either
        tableBody or queryId, but not both. If you use tableBody, the CSV content must include a header row with column
        names, use UTF-8 encoding, and not exceed 10 MB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLookupTable"),
            headers=[
                param[XAmzTargetAmazonCloudWatchLookupTableApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_lookup_table_error_mapper,
            request_options=request_options,
        )

    def delete_lookup_table(
        self, x_amz_target: XAmzTargetDeleteLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLookupTableErrorBody]:
        """Deletes a lookup table permanently. This operation cannot be undone. Queries that reference a deleted table
        will return an error. Before deleting a lookup table, review any saved queries or dashboards that may reference
        it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLookupTable"),
            headers=[
                param[XAmzTargetDeleteLookupTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_lookup_table_error_mapper,
            request_options=request_options,
        )

    def describe_lookup_tables(
        self, x_amz_target: XAmzTargetDescribeLookupTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLookupTablesErrorBody]:
        """Retrieves metadata about lookup tables in your account. You can optionally filter the results by table name
        prefix. Results are sorted by table name in ascending order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLookupTables"),
            headers=[
                param[XAmzTargetDescribeLookupTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_lookup_tables_error_mapper,
            request_options=request_options,
        )

    def get_lookup_table(
        self, x_amz_target: XAmzTargetGetLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLookupTableErrorBody]:
        """Retrieves the full content of a lookup table, including the CSV data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLookupTable"),
            headers=[
                param[XAmzTargetGetLookupTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_lookup_table_error_mapper,
            request_options=request_options,
        )

    def update_lookup_table(
        self, x_amz_target: XAmzTargetUpdateLookupTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateLookupTableErrorBody]:
        """Updates an existing lookup table by replacing all of its content with new CSV data or CloudWatch Logs query
        results. After the update completes, queries that use this table use the new data. This is a full replacement
        operation. All existing content is replaced. You must specify either tableBody or queryId, but not both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLookupTable"),
            headers=[
                param[XAmzTargetUpdateLookupTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_lookup_table_error_mapper,
            request_options=request_options,
        )


class AsyncLookupTableApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_lookup_table(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLookupTableApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLookupTableErrorBody]:
        """Creates a lookup table by uploading CSV data or from CloudWatch Logs query results. You can use lookup tables
        to enrich log data in CloudWatch Logs queries with reference data such as user details, application names, or
        error descriptions. The table name must be unique within your account and Region. You must specify either
        tableBody or queryId, but not both. If you use tableBody, the CSV content must include a header row with column
        names, use UTF-8 encoding, and not exceed 10 MB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLookupTable"),
            headers=[
                param[XAmzTargetAmazonCloudWatchLookupTableApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_lookup_table_error_mapper,
            request_options=request_options,
        )

    async def delete_lookup_table(
        self,
        x_amz_target: XAmzTargetDeleteLookupTableOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLookupTableErrorBody]:
        """Deletes a lookup table permanently. This operation cannot be undone. Queries that reference a deleted table
        will return an error. Before deleting a lookup table, review any saved queries or dashboards that may reference
        it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLookupTable"),
            headers=[
                param[XAmzTargetDeleteLookupTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_lookup_table_error_mapper,
            request_options=request_options,
        )

    async def describe_lookup_tables(
        self,
        x_amz_target: XAmzTargetDescribeLookupTablesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLookupTablesErrorBody]:
        """Retrieves metadata about lookup tables in your account. You can optionally filter the results by table name
        prefix. Results are sorted by table name in ascending order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLookupTables"),
            headers=[
                param[XAmzTargetDescribeLookupTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_lookup_tables_error_mapper,
            request_options=request_options,
        )

    async def get_lookup_table(
        self, x_amz_target: XAmzTargetGetLookupTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLookupTableErrorBody]:
        """Retrieves the full content of a lookup table, including the CSV data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLookupTable"),
            headers=[
                param[XAmzTargetGetLookupTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_lookup_table_error_mapper,
            request_options=request_options,
        )

    async def update_lookup_table(
        self,
        x_amz_target: XAmzTargetUpdateLookupTableOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLookupTableErrorBody]:
        """Updates an existing lookup table by replacing all of its content with new CSV data or CloudWatch Logs query
        results. After the update completes, queries that use this table use the new data. This is a full replacement
        operation. All existing content is replaced. You must specify either tableBody or queryId, but not both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLookupTable"),
            headers=[
                param[XAmzTargetUpdateLookupTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_lookup_table_error_mapper,
            request_options=request_options,
        )
