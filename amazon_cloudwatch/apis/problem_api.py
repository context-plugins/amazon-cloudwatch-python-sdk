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
from ..errors.describe_problem_error import DescribeProblemErrorBody, describe_problem_error_mapper
from ..errors.list_problems_error import ListProblemsErrorBody, list_problems_error_mapper
from ..errors.update_problem_error import UpdateProblemErrorBody, update_problem_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_problem_api import XAmzTargetAmazonCloudWatchProblemApiOrStr
from ..models.enums.x_amz_target_list_problems import XAmzTargetListProblemsOrStr
from ..models.enums.x_amz_target_update_problem import XAmzTargetUpdateProblemOrStr
from ..server.server import Server


class ProblemApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProblemApiWithRawResponse(client, server, auth)

    def describe_problem(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchProblemApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes an application problem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_problem(x_amz_target, request_options=request_options))

    def list_problems(
        self, x_amz_target: XAmzTargetListProblemsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the problems with your application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_problems(x_amz_target, request_options=request_options))

    def update_problem(
        self, x_amz_target: XAmzTargetUpdateProblemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the visibility of the problem or specifies the problem as RESOLVED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_problem(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ProblemApiWithRawResponse:
        return self._with_raw_response


class AsyncProblemApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProblemApiWithRawResponse(client, server, auth)

    async def describe_problem(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchProblemApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes an application problem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_problem(x_amz_target, request_options=request_options))

    async def list_problems(
        self, x_amz_target: XAmzTargetListProblemsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the problems with your application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_problems(x_amz_target, request_options=request_options))

    async def update_problem(
        self, x_amz_target: XAmzTargetUpdateProblemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the visibility of the problem or specifies the problem as RESOLVED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_problem(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncProblemApiWithRawResponse:
        return self._with_raw_response


class ProblemApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_problem(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchProblemApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeProblemErrorBody]:
        """Describes an application problem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeProblem"),
            headers=[
                param[XAmzTargetAmazonCloudWatchProblemApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_problem_error_mapper,
            request_options=request_options,
        )

    def list_problems(
        self, x_amz_target: XAmzTargetListProblemsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListProblemsErrorBody]:
        """Lists the problems with your application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListProblems"),
            headers=[
                param[XAmzTargetListProblemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_problems_error_mapper,
            request_options=request_options,
        )

    def update_problem(
        self, x_amz_target: XAmzTargetUpdateProblemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateProblemErrorBody]:
        """Updates the visibility of the problem or specifies the problem as RESOLVED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateProblem"),
            headers=[
                param[XAmzTargetUpdateProblemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_problem_error_mapper,
            request_options=request_options,
        )


class AsyncProblemApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_problem(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchProblemApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeProblemErrorBody]:
        """Describes an application problem.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#DescribeProblem"),
            headers=[
                param[XAmzTargetAmazonCloudWatchProblemApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_problem_error_mapper,
            request_options=request_options,
        )

    async def list_problems(
        self, x_amz_target: XAmzTargetListProblemsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListProblemsErrorBody]:
        """Lists the problems with your application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#ListProblems"),
            headers=[
                param[XAmzTargetListProblemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_problems_error_mapper,
            request_options=request_options,
        )

    async def update_problem(
        self, x_amz_target: XAmzTargetUpdateProblemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateProblemErrorBody]:
        """Updates the visibility of the problem or specifies the problem as RESOLVED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_application_api("/#UpdateProblem"),
            headers=[
                param[XAmzTargetUpdateProblemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_problem_error_mapper,
            request_options=request_options,
        )
