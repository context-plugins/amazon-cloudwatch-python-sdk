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
from ..errors.delete_account_policy_error import DeleteAccountPolicyErrorBody, delete_account_policy_error_mapper
from ..errors.describe_account_policies_error import (
    DescribeAccountPoliciesErrorBody,
    describe_account_policies_error_mapper,
)
from ..errors.put_account_policy_error import PutAccountPolicyErrorBody, put_account_policy_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_describe_account_policies import XAmzTargetDescribeAccountPoliciesOrStr
from ..models.enums.x_amz_target_put_account_policy import XAmzTargetPutAccountPolicyOrStr
from ..server.server import Server


class AccountPolicyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountPolicyApiWithRawResponse(client, server, auth)

    def delete_account_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a CloudWatch Logs account policy. This stops the account-wide policy from applying to log groups or
        data sources in the account. If you delete a data protection policy or subscription filter policy, any log-group
        level policies of those types remain in effect. If you delete a retention policy, the log groups that it applied
        to use their own retention setting, unless another retention policy applies to them. Deleting a retention policy
        does not restore log events that CloudWatch Logs has already deleted. This operation supports deletion of data
        source-based field index policies, including facet configurations, in addition to log group-based policies. To
        use this operation, you must be signed on with the correct permissions depending on the type of policy that you
        are deleting. To delete a data protection policy, you must have the logs:DeleteDataProtectionPolicy and
        logs:DeleteAccountPolicy permissions. To delete a subscription filter policy, you must have the
        logs:DeleteSubscriptionFilter and logs:DeleteAccountPolicy permissions. To delete a transformer policy, you must
        have the logs:DeleteTransformer and logs:DeleteAccountPolicy permissions. To delete a field index policy,

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_account_policy(x_amz_target, request_options=request_options))

    def describe_account_policies(
        self,
        x_amz_target: XAmzTargetDescribeAccountPoliciesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all CloudWatch Logs account policies in the account. To use this operation, you must be
        signed on with the correct permissions depending on the type of policy that you are retrieving information for.
        To see data protection policies, you must have the logs:GetDataProtectionPolicy and logs:DescribeAccountPolicies
        permissions. To see subscription filter policies, you must have the logs:DescribeSubscriptionFilters and
        logs:DescribeAccountPolicies permissions. To see transformer policies, you must have the logs:GetTransformer and
        logs:DescribeAccountPolicies permissions. To see field index policies, you must have the
        logs:DescribeIndexPolicies and logs:DescribeAccountPolicies permissions. To see retention policies, you must
        have the logs:DescribeAccountPolicies permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_account_policies(x_amz_target, request_options=request_options))

    def put_account_policy(
        self, x_amz_target: XAmzTargetPutAccountPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an account-level data protection policy, subscription filter policy, field index policy, transformer
        policy, metric extraction policy, or retention policy that applies to all log groups, a subset of log groups, or
        a data source name and type combination in the account. Account-level policies are Region-specific: a policy
        applies only to log groups in the Region where you create it. To apply a policy across multiple Regions, create
        the policy separately in each Region. PutAccountPolicy is an account-wide administrative operation intended for
        CloudWatch Logs administrators. Because it affects all log groups (or a broad subset) in the account, you should
        grant logs:PutAccountPolicy permissions only to administrators who manage logging configuration across the
        account, not to application teams or individual log group owners. Conflict resolution between account-level and
        log-group-level policies When both an account-level policy and a log-group-level policy of the same type apply
        to a log group, the resolution depends on the policy type: Data protection — The two policies are cumulative.
        Any sensitive term specified in either the account-level or the log-group-level policy is ma

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_account_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AccountPolicyApiWithRawResponse:
        return self._with_raw_response


class AsyncAccountPolicyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountPolicyApiWithRawResponse(client, server, auth)

    async def delete_account_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a CloudWatch Logs account policy. This stops the account-wide policy from applying to log groups or
        data sources in the account. If you delete a data protection policy or subscription filter policy, any log-group
        level policies of those types remain in effect. If you delete a retention policy, the log groups that it applied
        to use their own retention setting, unless another retention policy applies to them. Deleting a retention policy
        does not restore log events that CloudWatch Logs has already deleted. This operation supports deletion of data
        source-based field index policies, including facet configurations, in addition to log group-based policies. To
        use this operation, you must be signed on with the correct permissions depending on the type of policy that you
        are deleting. To delete a data protection policy, you must have the logs:DeleteDataProtectionPolicy and
        logs:DeleteAccountPolicy permissions. To delete a subscription filter policy, you must have the
        logs:DeleteSubscriptionFilter and logs:DeleteAccountPolicy permissions. To delete a transformer policy, you must
        have the logs:DeleteTransformer and logs:DeleteAccountPolicy permissions. To delete a field index policy,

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
            await self._with_raw_response.delete_account_policy(x_amz_target, request_options=request_options)
        )

    async def describe_account_policies(
        self,
        x_amz_target: XAmzTargetDescribeAccountPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all CloudWatch Logs account policies in the account. To use this operation, you must be
        signed on with the correct permissions depending on the type of policy that you are retrieving information for.
        To see data protection policies, you must have the logs:GetDataProtectionPolicy and logs:DescribeAccountPolicies
        permissions. To see subscription filter policies, you must have the logs:DescribeSubscriptionFilters and
        logs:DescribeAccountPolicies permissions. To see transformer policies, you must have the logs:GetTransformer and
        logs:DescribeAccountPolicies permissions. To see field index policies, you must have the
        logs:DescribeIndexPolicies and logs:DescribeAccountPolicies permissions. To see retention policies, you must
        have the logs:DescribeAccountPolicies permission.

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
            await self._with_raw_response.describe_account_policies(x_amz_target, request_options=request_options)
        )

    async def put_account_policy(
        self, x_amz_target: XAmzTargetPutAccountPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an account-level data protection policy, subscription filter policy, field index policy, transformer
        policy, metric extraction policy, or retention policy that applies to all log groups, a subset of log groups, or
        a data source name and type combination in the account. Account-level policies are Region-specific: a policy
        applies only to log groups in the Region where you create it. To apply a policy across multiple Regions, create
        the policy separately in each Region. PutAccountPolicy is an account-wide administrative operation intended for
        CloudWatch Logs administrators. Because it affects all log groups (or a broad subset) in the account, you should
        grant logs:PutAccountPolicy permissions only to administrators who manage logging configuration across the
        account, not to application teams or individual log group owners. Conflict resolution between account-level and
        log-group-level policies When both an account-level policy and a log-group-level policy of the same type apply
        to a log group, the resolution depends on the policy type: Data protection — The two policies are cumulative.
        Any sensitive term specified in either the account-level or the log-group-level policy is ma

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_account_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAccountPolicyApiWithRawResponse:
        return self._with_raw_response


class AccountPolicyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_account_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAccountPolicyErrorBody]:
        """Deletes a CloudWatch Logs account policy. This stops the account-wide policy from applying to log groups or
        data sources in the account. If you delete a data protection policy or subscription filter policy, any log-group
        level policies of those types remain in effect. If you delete a retention policy, the log groups that it applied
        to use their own retention setting, unless another retention policy applies to them. Deleting a retention policy
        does not restore log events that CloudWatch Logs has already deleted. This operation supports deletion of data
        source-based field index policies, including facet configurations, in addition to log group-based policies. To
        use this operation, you must be signed on with the correct permissions depending on the type of policy that you
        are deleting. To delete a data protection policy, you must have the logs:DeleteDataProtectionPolicy and
        logs:DeleteAccountPolicy permissions. To delete a subscription filter policy, you must have the
        logs:DeleteSubscriptionFilter and logs:DeleteAccountPolicy permissions. To delete a transformer policy, you must
        have the logs:DeleteTransformer and logs:DeleteAccountPolicy permissions. To delete a field index policy,

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAccountPolicy"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_account_policy_error_mapper,
            request_options=request_options,
        )

    def describe_account_policies(
        self,
        x_amz_target: XAmzTargetDescribeAccountPoliciesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccountPoliciesErrorBody]:
        """Returns a list of all CloudWatch Logs account policies in the account. To use this operation, you must be
        signed on with the correct permissions depending on the type of policy that you are retrieving information for.
        To see data protection policies, you must have the logs:GetDataProtectionPolicy and logs:DescribeAccountPolicies
        permissions. To see subscription filter policies, you must have the logs:DescribeSubscriptionFilters and
        logs:DescribeAccountPolicies permissions. To see transformer policies, you must have the logs:GetTransformer and
        logs:DescribeAccountPolicies permissions. To see field index policies, you must have the
        logs:DescribeIndexPolicies and logs:DescribeAccountPolicies permissions. To see retention policies, you must
        have the logs:DescribeAccountPolicies permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAccountPolicies"),
            headers=[
                param[XAmzTargetDescribeAccountPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_account_policies_error_mapper,
            request_options=request_options,
        )

    def put_account_policy(
        self, x_amz_target: XAmzTargetPutAccountPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAccountPolicyErrorBody]:
        """Creates an account-level data protection policy, subscription filter policy, field index policy, transformer
        policy, metric extraction policy, or retention policy that applies to all log groups, a subset of log groups, or
        a data source name and type combination in the account. Account-level policies are Region-specific: a policy
        applies only to log groups in the Region where you create it. To apply a policy across multiple Regions, create
        the policy separately in each Region. PutAccountPolicy is an account-wide administrative operation intended for
        CloudWatch Logs administrators. Because it affects all log groups (or a broad subset) in the account, you should
        grant logs:PutAccountPolicy permissions only to administrators who manage logging configuration across the
        account, not to application teams or individual log group owners. Conflict resolution between account-level and
        log-group-level policies When both an account-level policy and a log-group-level policy of the same type apply
        to a log group, the resolution depends on the policy type: Data protection — The two policies are cumulative.
        Any sensitive term specified in either the account-level or the log-group-level policy is ma

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAccountPolicy"),
            headers=[
                param[XAmzTargetPutAccountPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_account_policy_error_mapper,
            request_options=request_options,
        )


class AsyncAccountPolicyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_account_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAccountPolicyErrorBody]:
        """Deletes a CloudWatch Logs account policy. This stops the account-wide policy from applying to log groups or
        data sources in the account. If you delete a data protection policy or subscription filter policy, any log-group
        level policies of those types remain in effect. If you delete a retention policy, the log groups that it applied
        to use their own retention setting, unless another retention policy applies to them. Deleting a retention policy
        does not restore log events that CloudWatch Logs has already deleted. This operation supports deletion of data
        source-based field index policies, including facet configurations, in addition to log group-based policies. To
        use this operation, you must be signed on with the correct permissions depending on the type of policy that you
        are deleting. To delete a data protection policy, you must have the logs:DeleteDataProtectionPolicy and
        logs:DeleteAccountPolicy permissions. To delete a subscription filter policy, you must have the
        logs:DeleteSubscriptionFilter and logs:DeleteAccountPolicy permissions. To delete a transformer policy, you must
        have the logs:DeleteTransformer and logs:DeleteAccountPolicy permissions. To delete a field index policy,

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAccountPolicy"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_account_policy_error_mapper,
            request_options=request_options,
        )

    async def describe_account_policies(
        self,
        x_amz_target: XAmzTargetDescribeAccountPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccountPoliciesErrorBody]:
        """Returns a list of all CloudWatch Logs account policies in the account. To use this operation, you must be
        signed on with the correct permissions depending on the type of policy that you are retrieving information for.
        To see data protection policies, you must have the logs:GetDataProtectionPolicy and logs:DescribeAccountPolicies
        permissions. To see subscription filter policies, you must have the logs:DescribeSubscriptionFilters and
        logs:DescribeAccountPolicies permissions. To see transformer policies, you must have the logs:GetTransformer and
        logs:DescribeAccountPolicies permissions. To see field index policies, you must have the
        logs:DescribeIndexPolicies and logs:DescribeAccountPolicies permissions. To see retention policies, you must
        have the logs:DescribeAccountPolicies permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAccountPolicies"),
            headers=[
                param[XAmzTargetDescribeAccountPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_account_policies_error_mapper,
            request_options=request_options,
        )

    async def put_account_policy(
        self, x_amz_target: XAmzTargetPutAccountPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAccountPolicyErrorBody]:
        """Creates an account-level data protection policy, subscription filter policy, field index policy, transformer
        policy, metric extraction policy, or retention policy that applies to all log groups, a subset of log groups, or
        a data source name and type combination in the account. Account-level policies are Region-specific: a policy
        applies only to log groups in the Region where you create it. To apply a policy across multiple Regions, create
        the policy separately in each Region. PutAccountPolicy is an account-wide administrative operation intended for
        CloudWatch Logs administrators. Because it affects all log groups (or a broad subset) in the account, you should
        grant logs:PutAccountPolicy permissions only to administrators who manage logging configuration across the
        account, not to application teams or individual log group owners. Conflict resolution between account-level and
        log-group-level policies When both an account-level policy and a log-group-level policy of the same type apply
        to a log group, the resolution depends on the policy type: Data protection — The two policies are cumulative.
        Any sensitive term specified in either the account-level or the log-group-level policy is ma

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAccountPolicy"),
            headers=[
                param[XAmzTargetPutAccountPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_account_policy_error_mapper,
            request_options=request_options,
        )
