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
from ..errors.delete_query_definition_error import DeleteQueryDefinitionErrorBody, delete_query_definition_error_mapper
from ..errors.describe_query_definitions_error import (
    DescribeQueryDefinitionsErrorBody,
    describe_query_definitions_error_mapper,
)
from ..errors.put_query_definition_error import PutQueryDefinitionErrorBody, put_query_definition_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_query_definition_api import (
    XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr,
)
from ..models.enums.x_amz_target_describe_query_definitions import XAmzTargetDescribeQueryDefinitionsOrStr
from ..models.enums.x_amz_target_put_query_definition import XAmzTargetPutQueryDefinitionOrStr
from ..server.server import Server


class QueryDefinitionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QueryDefinitionApiWithRawResponse(client, server, auth)

    def delete_query_definition(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a saved CloudWatch Logs Insights query definition. A query definition contains details about a saved
        CloudWatch Logs Insights query. Each DeleteQueryDefinition operation can delete one query definition. You must
        have the logs:DeleteQueryDefinition permission to be able to perform this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_query_definition(x_amz_target, request_options=request_options))

    def describe_query_definitions(
        self,
        x_amz_target: XAmzTargetDescribeQueryDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This operation returns a paginated list of your saved CloudWatch Logs Insights query definitions. You can
        retrieve query definitions from the current account or from a source account that is linked to the current
        account. You can use the queryDefinitionNamePrefix parameter to limit the results to only the query definitions
        that have names that start with a certain string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_query_definitions(x_amz_target, request_options=request_options))

    def put_query_definition(
        self, x_amz_target: XAmzTargetPutQueryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a query definition for CloudWatch Logs Insights. For more information, see Analyzing Log
        Data with CloudWatch Logs Insights. To update a query definition, specify its queryDefinitionId in your request.
        The values of name, queryString, and logGroupNames are changed to the values that you specify in your update
        operation. No current values are retained from the current query definition. For example, imagine updating a
        current query definition that includes log groups. If you don't specify the logGroupNames parameter in your
        update operation, the query definition changes to contain no log groups. You must have the
        logs:PutQueryDefinition permission to be able to perform this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_query_definition(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> QueryDefinitionApiWithRawResponse:
        return self._with_raw_response


class AsyncQueryDefinitionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQueryDefinitionApiWithRawResponse(client, server, auth)

    async def delete_query_definition(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a saved CloudWatch Logs Insights query definition. A query definition contains details about a saved
        CloudWatch Logs Insights query. Each DeleteQueryDefinition operation can delete one query definition. You must
        have the logs:DeleteQueryDefinition permission to be able to perform this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_query_definition(x_amz_target, request_options=request_options)
        )

    async def describe_query_definitions(
        self,
        x_amz_target: XAmzTargetDescribeQueryDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This operation returns a paginated list of your saved CloudWatch Logs Insights query definitions. You can
        retrieve query definitions from the current account or from a source account that is linked to the current
        account. You can use the queryDefinitionNamePrefix parameter to limit the results to only the query definitions
        that have names that start with a certain string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_query_definitions(x_amz_target, request_options=request_options)
        )

    async def put_query_definition(
        self,
        x_amz_target: XAmzTargetPutQueryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a query definition for CloudWatch Logs Insights. For more information, see Analyzing Log
        Data with CloudWatch Logs Insights. To update a query definition, specify its queryDefinitionId in your request.
        The values of name, queryString, and logGroupNames are changed to the values that you specify in your update
        operation. No current values are retained from the current query definition. For example, imagine updating a
        current query definition that includes log groups. If you don't specify the logGroupNames parameter in your
        update operation, the query definition changes to contain no log groups. You must have the
        logs:PutQueryDefinition permission to be able to perform this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_query_definition(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncQueryDefinitionApiWithRawResponse:
        return self._with_raw_response


class QueryDefinitionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_query_definition(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteQueryDefinitionErrorBody]:
        """Deletes a saved CloudWatch Logs Insights query definition. A query definition contains details about a saved
        CloudWatch Logs Insights query. Each DeleteQueryDefinition operation can delete one query definition. You must
        have the logs:DeleteQueryDefinition permission to be able to perform this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteQueryDefinition"),
            headers=[
                param[XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_query_definition_error_mapper,
            request_options=request_options,
        )

    def describe_query_definitions(
        self,
        x_amz_target: XAmzTargetDescribeQueryDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeQueryDefinitionsErrorBody]:
        """This operation returns a paginated list of your saved CloudWatch Logs Insights query definitions. You can
        retrieve query definitions from the current account or from a source account that is linked to the current
        account. You can use the queryDefinitionNamePrefix parameter to limit the results to only the query definitions
        that have names that start with a certain string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeQueryDefinitions"),
            headers=[
                param[XAmzTargetDescribeQueryDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_query_definitions_error_mapper,
            request_options=request_options,
        )

    def put_query_definition(
        self, x_amz_target: XAmzTargetPutQueryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutQueryDefinitionErrorBody]:
        """Creates or updates a query definition for CloudWatch Logs Insights. For more information, see Analyzing Log
        Data with CloudWatch Logs Insights. To update a query definition, specify its queryDefinitionId in your request.
        The values of name, queryString, and logGroupNames are changed to the values that you specify in your update
        operation. No current values are retained from the current query definition. For example, imagine updating a
        current query definition that includes log groups. If you don't specify the logGroupNames parameter in your
        update operation, the query definition changes to contain no log groups. You must have the
        logs:PutQueryDefinition permission to be able to perform this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutQueryDefinition"),
            headers=[
                param[XAmzTargetPutQueryDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_query_definition_error_mapper,
            request_options=request_options,
        )


class AsyncQueryDefinitionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_query_definition(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteQueryDefinitionErrorBody]:
        """Deletes a saved CloudWatch Logs Insights query definition. A query definition contains details about a saved
        CloudWatch Logs Insights query. Each DeleteQueryDefinition operation can delete one query definition. You must
        have the logs:DeleteQueryDefinition permission to be able to perform this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteQueryDefinition"),
            headers=[
                param[XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_query_definition_error_mapper,
            request_options=request_options,
        )

    async def describe_query_definitions(
        self,
        x_amz_target: XAmzTargetDescribeQueryDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeQueryDefinitionsErrorBody]:
        """This operation returns a paginated list of your saved CloudWatch Logs Insights query definitions. You can
        retrieve query definitions from the current account or from a source account that is linked to the current
        account. You can use the queryDefinitionNamePrefix parameter to limit the results to only the query definitions
        that have names that start with a certain string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeQueryDefinitions"),
            headers=[
                param[XAmzTargetDescribeQueryDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_query_definitions_error_mapper,
            request_options=request_options,
        )

    async def put_query_definition(
        self,
        x_amz_target: XAmzTargetPutQueryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutQueryDefinitionErrorBody]:
        """Creates or updates a query definition for CloudWatch Logs Insights. For more information, see Analyzing Log
        Data with CloudWatch Logs Insights. To update a query definition, specify its queryDefinitionId in your request.
        The values of name, queryString, and logGroupNames are changed to the values that you specify in your update
        operation. No current values are retained from the current query definition. For example, imagine updating a
        current query definition that includes log groups. If you don't specify the logGroupNames parameter in your
        update operation, the query definition changes to contain no log groups. You must have the
        logs:PutQueryDefinition permission to be able to perform this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutQueryDefinition"),
            headers=[
                param[XAmzTargetPutQueryDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_query_definition_error_mapper,
            request_options=request_options,
        )
