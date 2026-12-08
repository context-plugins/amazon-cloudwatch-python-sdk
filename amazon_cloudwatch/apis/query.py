from __future__ import annotations

from typing import Any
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
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.describe_queries_error import DescribeQueriesErrorBody, describe_queries_error_mapper
from ..errors.start_query2_error import StartQuery2ErrorBody, start_query2_error_mapper
from ..errors.start_query_amazon_cloud_watch_query_api_error import (
    StartQueryAmazonCloudWatchQueryApiErrorBody,
    start_query_amazon_cloud_watch_query_api_error_mapper,
)
from ..errors.stop_query2_error import StopQuery2ErrorBody, stop_query2_error_mapper
from ..errors.stop_query_amazon_cloud_watch_query_api_error import (
    StopQueryAmazonCloudWatchQueryApiErrorBody,
    stop_query_amazon_cloud_watch_query_api_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cloud_watch_query_api import XAmzTargetAmazonCloudWatchQueryApiOrStr
from ..models.enums.x_amz_target_start_query import XAmzTargetStartQueryOrStr
from ..models.enums.x_amz_target_stop_query import XAmzTargetStopQueryOrStr
from ..models.start_query_output import StartQueryOutput
from ..models.v20210603_monitors_queries_request import (
    V20210603MonitorsQueriesRequest,
    V20210603MonitorsQueriesRequestDict,
)
from ..server.server import Server


class Query:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QueryWithRawResponse(client, server, auth)

    def describe_queries(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchQueryApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of CloudWatch Logs Insights queries that are scheduled, running, or have been run recently in
        this account. You can request all queries or limit it to queries of a specific log group or queries with a
        certain status. This operation includes both interactive queries started directly by users and automated queries
        executed by scheduled query configurations. Scheduled query executions appear in the results alongside manually
        initiated queries, providing visibility into all query activity in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_queries(x_amz_target, request_options=request_options))

    def start_query2(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log
        groups or data sources and time range to query and the query string to use. You can query up to 10 data sources
        in a single query. For more information, see CloudWatch Logs Insights Query Syntax. After you run a query using
        StartQuery, the query results are stored by CloudWatch Logs. You can use GetQueryResults to retrieve the results
        of a query, using the queryId that StartQuery returns. Interactive queries started with StartQuery share
        concurrency limits with automated scheduled query executions. Both types of queries count toward the same
        regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent
        slots for interactive queries. To specify the log groups to query, a StartQuery operation must include one of
        the following: Either exactly one of the following parameters: logGroupName, logGroupNames, or
        logGroupIdentifiers Or the queryString must include a SOURCE command to select log groups for the query. The
        SOURCE command can select log groups based on log group name prefix, account ID, and log class, or select data
        sources us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; MalformedQueryException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_query2(x_amz_target, request_options=request_options))

    def start_query_amazon_cloud_watch_query_api(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartQueryOutput:
        """Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query
        interface. Specify a time period for the data that you want returned by using StartTime and EndTime. You filter
        the query results to return by providing parameters that you specify with FilterParameters. For more information
        about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query
        interface in the Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_query_amazon_cloud_watch_query_api(
                monitor_name, body=body, request_options=request_options
            ),
        )

    def stop_query2(
        self, x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation
        returns an error indicating that the specified query is not running. This operation can be used to cancel both
        interactive queries and individual scheduled query executions. When used with scheduled queries, StopQuery
        cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.stop_query2(x_amz_target, request_options=request_options))

    def stop_query_amazon_cloud_watch_query_api(
        self, monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stop a query that is progress for a specific monitor.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to stop. A QueryId is an internally-generated identifier for a
                specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_query_amazon_cloud_watch_query_api(
                monitor_name, query_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> QueryWithRawResponse:
        return self._with_raw_response


class AsyncQuery:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQueryWithRawResponse(client, server, auth)

    async def describe_queries(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchQueryApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of CloudWatch Logs Insights queries that are scheduled, running, or have been run recently in
        this account. You can request all queries or limit it to queries of a specific log group or queries with a
        certain status. This operation includes both interactive queries started directly by users and automated queries
        executed by scheduled query configurations. Scheduled query executions appear in the results alongside manually
        initiated queries, providing visibility into all query activity in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_queries(x_amz_target, request_options=request_options))

    async def start_query2(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log
        groups or data sources and time range to query and the query string to use. You can query up to 10 data sources
        in a single query. For more information, see CloudWatch Logs Insights Query Syntax. After you run a query using
        StartQuery, the query results are stored by CloudWatch Logs. You can use GetQueryResults to retrieve the results
        of a query, using the queryId that StartQuery returns. Interactive queries started with StartQuery share
        concurrency limits with automated scheduled query executions. Both types of queries count toward the same
        regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent
        slots for interactive queries. To specify the log groups to query, a StartQuery operation must include one of
        the following: Either exactly one of the following parameters: logGroupName, logGroupNames, or
        logGroupIdentifiers Or the queryString must include a SOURCE command to select log groups for the query. The
        SOURCE command can select log groups based on log group name prefix, account ID, and log class, or select data
        sources us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; MalformedQueryException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_query2(x_amz_target, request_options=request_options))

    async def start_query_amazon_cloud_watch_query_api(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartQueryOutput:
        """Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query
        interface. Specify a time period for the data that you want returned by using StartTime and EndTime. You filter
        the query results to return by providing parameters that you specify with FilterParameters. For more information
        about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query
        interface in the Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_query_amazon_cloud_watch_query_api(
                monitor_name, body=body, request_options=request_options
            ),
        )

    async def stop_query2(
        self, x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation
        returns an error indicating that the specified query is not running. This operation can be used to cancel both
        interactive queries and individual scheduled query executions. When used with scheduled queries, StopQuery
        cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.stop_query2(x_amz_target, request_options=request_options))

    async def stop_query_amazon_cloud_watch_query_api(
        self, monitor_name: str, query_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stop a query that is progress for a specific monitor.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to stop. A QueryId is an internally-generated identifier for a
                specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_query_amazon_cloud_watch_query_api(
                monitor_name, query_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncQueryWithRawResponse:
        return self._with_raw_response


class QueryWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_queries(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchQueryApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeQueriesErrorBody]:
        """Returns a list of CloudWatch Logs Insights queries that are scheduled, running, or have been run recently in
        this account. You can request all queries or limit it to queries of a specific log group or queries with a
        certain status. This operation includes both interactive queries started directly by users and automated queries
        executed by scheduled query configurations. Scheduled query executions appear in the results alongside manually
        initiated queries, providing visibility into all query activity in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeQueries"),
            headers=[
                param[XAmzTargetAmazonCloudWatchQueryApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_queries_error_mapper,
            request_options=request_options,
        )

    def start_query2(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartQuery2ErrorBody]:
        """Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log
        groups or data sources and time range to query and the query string to use. You can query up to 10 data sources
        in a single query. For more information, see CloudWatch Logs Insights Query Syntax. After you run a query using
        StartQuery, the query results are stored by CloudWatch Logs. You can use GetQueryResults to retrieve the results
        of a query, using the queryId that StartQuery returns. Interactive queries started with StartQuery share
        concurrency limits with automated scheduled query executions. Both types of queries count toward the same
        regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent
        slots for interactive queries. To specify the log groups to query, a StartQuery operation must include one of
        the following: Either exactly one of the following parameters: logGroupName, logGroupNames, or
        logGroupIdentifiers Or the queryString must include a SOURCE command to select log groups for the query. The
        SOURCE command can select log groups based on log group name prefix, account ID, and log class, or select data
        sources us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartQuery"),
            headers=[
                param[XAmzTargetStartQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_query2_error_mapper,
            request_options=request_options,
        )

    def start_query_amazon_cloud_watch_query_api(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartQueryOutput, StartQueryAmazonCloudWatchQueryApiErrorBody]:
        """Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query
        interface. Specify a time period for the data that you want returned by using StartTime and EndTime. You filter
        the query results to return by providing parameters that you specify with FilterParameters. For more information
        about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query
        interface in the Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries"
            ),
            path_params=[param[str]("MonitorName", monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartQueryOutput],
            error_mapper=start_query_amazon_cloud_watch_query_api_error_mapper,
            request_options=request_options,
        )

    def stop_query2(
        self, x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopQuery2ErrorBody]:
        """Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation
        returns an error indicating that the specified query is not running. This operation can be used to cancel both
        interactive queries and individual scheduled query executions. When used with scheduled queries, StopQuery
        cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopQuery"),
            headers=[
                param[XAmzTargetStopQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_query2_error_mapper,
            request_options=request_options,
        )

    def stop_query_amazon_cloud_watch_query_api(
        self, monitor_name: str, query_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopQueryAmazonCloudWatchQueryApiErrorBody]:
        """Stop a query that is progress for a specific monitor.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to stop. A QueryId is an internally-generated identifier for a
                specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries/{QueryId}"
            ),
            path_params=[param[str]("MonitorName", monitor_name), param[str]("QueryId", query_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_query_amazon_cloud_watch_query_api_error_mapper,
            request_options=request_options,
        )


class AsyncQueryWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_queries(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchQueryApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeQueriesErrorBody]:
        """Returns a list of CloudWatch Logs Insights queries that are scheduled, running, or have been run recently in
        this account. You can request all queries or limit it to queries of a specific log group or queries with a
        certain status. This operation includes both interactive queries started directly by users and automated queries
        executed by scheduled query configurations. Scheduled query executions appear in the results alongside manually
        initiated queries, providing visibility into all query activity in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeQueries"),
            headers=[
                param[XAmzTargetAmazonCloudWatchQueryApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_queries_error_mapper,
            request_options=request_options,
        )

    async def start_query2(
        self, x_amz_target: XAmzTargetStartQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartQuery2ErrorBody]:
        """Starts a query of one or more log groups or data sources using CloudWatch Logs Insights. You specify the log
        groups or data sources and time range to query and the query string to use. You can query up to 10 data sources
        in a single query. For more information, see CloudWatch Logs Insights Query Syntax. After you run a query using
        StartQuery, the query results are stored by CloudWatch Logs. You can use GetQueryResults to retrieve the results
        of a query, using the queryId that StartQuery returns. Interactive queries started with StartQuery share
        concurrency limits with automated scheduled query executions. Both types of queries count toward the same
        regional concurrent query quota, so high scheduled query activity may affect the availability of concurrent
        slots for interactive queries. To specify the log groups to query, a StartQuery operation must include one of
        the following: Either exactly one of the following parameters: logGroupName, logGroupNames, or
        logGroupIdentifiers Or the queryString must include a SOURCE command to select log groups for the query. The
        SOURCE command can select log groups based on log group name prefix, account ID, and log class, or select data
        sources us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartQuery"),
            headers=[
                param[XAmzTargetStartQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_query2_error_mapper,
            request_options=request_options,
        )

    async def start_query_amazon_cloud_watch_query_api(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartQueryOutput, StartQueryAmazonCloudWatchQueryApiErrorBody]:
        """Start a query to return data for a specific query type for the Amazon CloudWatch Internet Monitor query
        interface. Specify a time period for the data that you want returned by using StartTime and EndTime. You filter
        the query results to return by providing parameters that you specify with FilterParameters. For more information
        about using the query interface, including examples, see Using the Amazon CloudWatch Internet Monitor query
        interface in the Amazon CloudWatch Internet Monitor User Guide.

        Args:
            monitor_name: The name of the monitor to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries"
            ),
            path_params=[param[str]("MonitorName", monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V20210603MonitorsQueriesRequest | V20210603MonitorsQueriesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartQueryOutput],
            error_mapper=start_query_amazon_cloud_watch_query_api_error_mapper,
            request_options=request_options,
        )

    async def stop_query2(
        self, x_amz_target: XAmzTargetStopQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopQuery2ErrorBody]:
        """Stops a CloudWatch Logs Insights query that is in progress. If the query has already ended, the operation
        returns an error indicating that the specified query is not running. This operation can be used to cancel both
        interactive queries and individual scheduled query executions. When used with scheduled queries, StopQuery
        cancels only the specific execution identified by the query ID, not the scheduled query configuration itself.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopQuery"),
            headers=[
                param[XAmzTargetStopQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_query2_error_mapper,
            request_options=request_options,
        )

    async def stop_query_amazon_cloud_watch_query_api(
        self, monitor_name: str, query_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopQueryAmazonCloudWatchQueryApiErrorBody]:
        """Stop a query that is progress for a specific monitor.

        Args:
            monitor_name: The name of the monitor.
            query_id: The ID of the query that you want to stop. A QueryId is an internally-generated identifier for a
                specific query.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_monitors_api(
                "/v20210603/Monitors/{MonitorName}/Queries/{QueryId}"
            ),
            path_params=[param[str]("MonitorName", monitor_name), param[str]("QueryId", query_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_query_amazon_cloud_watch_query_api_error_mapper,
            request_options=request_options,
        )
