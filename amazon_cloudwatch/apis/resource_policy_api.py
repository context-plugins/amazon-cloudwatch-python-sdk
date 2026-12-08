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
from ..errors.delete_resource_policy2_error import DeleteResourcePolicy2ErrorBody, delete_resource_policy2_error_mapper
from ..errors.describe_resource_policies_error import (
    DescribeResourcePoliciesErrorBody,
    describe_resource_policies_error_mapper,
)
from ..errors.put_resource_policy2_error import PutResourcePolicy2ErrorBody, put_resource_policy2_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_resource_policy_api import (
    XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr,
)
from ..models.enums.x_amz_target_describe_resource_policies import XAmzTargetDescribeResourcePoliciesOrStr
from ..models.enums.x_amz_target_put_resource_policy import XAmzTargetPutResourcePolicyOrStr
from ..server.server import Server


class ResourcePolicyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourcePolicyApiWithRawResponse(client, server, auth)

    def delete_resource_policy2(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a resource policy from this account. This revokes the access of the identities in that policy to put
        log events to this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_resource_policy2(x_amz_target, request_options=request_options))

    def describe_resource_policies(
        self,
        x_amz_target: XAmzTargetDescribeResourcePoliciesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the resource policies in this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_resource_policies(x_amz_target, request_options=request_options))

    def put_resource_policy2(
        self, x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a resource policy allowing other Amazon Web Services services to put log events to this
        account, such as Amazon Route 53. This API has the following restrictions: Supported actions - Policy only
        supports logs:PutLogEvents and logs:CreateLogStream actions Supported principals - Policy only applies when
        operations are invoked by Amazon Web Services service principals (not IAM users, roles, or cross-account
        principals) Policy limits - An account can have a maximum of 10 policies without resourceARN and one per
        LogGroup resourceARN Resource policies with actions invoked by non-Amazon Web Services service principals (such
        as IAM users, roles, or other Amazon Web Services accounts) will not be enforced. For access control involving
        these principals, use the IAM policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_resource_policy2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ResourcePolicyApiWithRawResponse:
        return self._with_raw_response


class AsyncResourcePolicyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourcePolicyApiWithRawResponse(client, server, auth)

    async def delete_resource_policy2(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a resource policy from this account. This revokes the access of the identities in that policy to put
        log events to this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_policy2(x_amz_target, request_options=request_options)
        )

    async def describe_resource_policies(
        self,
        x_amz_target: XAmzTargetDescribeResourcePoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the resource policies in this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_resource_policies(x_amz_target, request_options=request_options)
        )

    async def put_resource_policy2(
        self,
        x_amz_target: XAmzTargetPutResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a resource policy allowing other Amazon Web Services services to put log events to this
        account, such as Amazon Route 53. This API has the following restrictions: Supported actions - Policy only
        supports logs:PutLogEvents and logs:CreateLogStream actions Supported principals - Policy only applies when
        operations are invoked by Amazon Web Services service principals (not IAM users, roles, or cross-account
        principals) Policy limits - An account can have a maximum of 10 policies without resourceARN and one per
        LogGroup resourceARN Resource policies with actions invoked by non-Amazon Web Services service principals (such
        as IAM users, roles, or other Amazon Web Services accounts) will not be enforced. For access control involving
        these principals, use the IAM policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_resource_policy2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncResourcePolicyApiWithRawResponse:
        return self._with_raw_response


class ResourcePolicyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_resource_policy2(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourcePolicy2ErrorBody]:
        """Deletes a resource policy from this account. This revokes the access of the identities in that policy to put
        log events to this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcePolicy"),
            headers=[
                param[XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_resource_policy2_error_mapper,
            request_options=request_options,
        )

    def describe_resource_policies(
        self,
        x_amz_target: XAmzTargetDescribeResourcePoliciesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeResourcePoliciesErrorBody]:
        """Lists the resource policies in this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeResourcePolicies"),
            headers=[
                param[XAmzTargetDescribeResourcePoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_resource_policies_error_mapper,
            request_options=request_options,
        )

    def put_resource_policy2(
        self, x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutResourcePolicy2ErrorBody]:
        """Creates or updates a resource policy allowing other Amazon Web Services services to put log events to this
        account, such as Amazon Route 53. This API has the following restrictions: Supported actions - Policy only
        supports logs:PutLogEvents and logs:CreateLogStream actions Supported principals - Policy only applies when
        operations are invoked by Amazon Web Services service principals (not IAM users, roles, or cross-account
        principals) Policy limits - An account can have a maximum of 10 policies without resourceARN and one per
        LogGroup resourceARN Resource policies with actions invoked by non-Amazon Web Services service principals (such
        as IAM users, roles, or other Amazon Web Services accounts) will not be enforced. For access control involving
        these principals, use the IAM policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourcePolicy"),
            headers=[
                param[XAmzTargetPutResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_resource_policy2_error_mapper,
            request_options=request_options,
        )


class AsyncResourcePolicyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_resource_policy2(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourcePolicy2ErrorBody]:
        """Deletes a resource policy from this account. This revokes the access of the identities in that policy to put
        log events to this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcePolicy"),
            headers=[
                param[XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_resource_policy2_error_mapper,
            request_options=request_options,
        )

    async def describe_resource_policies(
        self,
        x_amz_target: XAmzTargetDescribeResourcePoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeResourcePoliciesErrorBody]:
        """Lists the resource policies in this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeResourcePolicies"),
            headers=[
                param[XAmzTargetDescribeResourcePoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_resource_policies_error_mapper,
            request_options=request_options,
        )

    async def put_resource_policy2(
        self,
        x_amz_target: XAmzTargetPutResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutResourcePolicy2ErrorBody]:
        """Creates or updates a resource policy allowing other Amazon Web Services services to put log events to this
        account, such as Amazon Route 53. This API has the following restrictions: Supported actions - Policy only
        supports logs:PutLogEvents and logs:CreateLogStream actions Supported principals - Policy only applies when
        operations are invoked by Amazon Web Services service principals (not IAM users, roles, or cross-account
        principals) Policy limits - An account can have a maximum of 10 policies without resourceARN and one per
        LogGroup resourceARN Resource policies with actions invoked by non-Amazon Web Services service principals (such
        as IAM users, roles, or other Amazon Web Services accounts) will not be enforced. For access control involving
        these principals, use the IAM policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourcePolicy"),
            headers=[
                param[XAmzTargetPutResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_resource_policy2_error_mapper,
            request_options=request_options,
        )
