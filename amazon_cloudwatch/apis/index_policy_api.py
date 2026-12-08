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
from ..errors.delete_index_policy_error import DeleteIndexPolicyErrorBody, delete_index_policy_error_mapper
from ..errors.describe_index_policies_error import DescribeIndexPoliciesErrorBody, describe_index_policies_error_mapper
from ..errors.put_index_policy_error import PutIndexPolicyErrorBody, put_index_policy_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_index_policy_api import (
    XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr,
)
from ..models.enums.x_amz_target_describe_index_policies import XAmzTargetDescribeIndexPoliciesOrStr
from ..models.enums.x_amz_target_put_index_policy import XAmzTargetPutIndexPolicyOrStr
from ..server.server import Server


class IndexPolicyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IndexPolicyApiWithRawResponse(client, server, auth)

    def delete_index_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a log-group level field index policy that was applied to a single log group. The indexing of the log
        events that happened before you delete the policy will still be used for as many as 30 days to improve
        CloudWatch Logs Insights queries. If the deleted policy included facet configurations, those facets will no
        longer be available for interactive exploration in the CloudWatch Logs Insights console for this log group.
        However, facet data is retained for up to 30 days. You can't use this operation to delete an account-level index
        policy. Instead, use DeleteAccountPolicy. If you delete a log-group level field index policy and there is an
        account-level field index policy, in a few minutes the log group begins using that account-wide policy to index
        new incoming log events. This operation only affects log group-level policies, including any facet
        configurations, and preserves any data source-based account policies that may apply to the log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_index_policy(x_amz_target, request_options=request_options))

    def describe_index_policies(
        self, x_amz_target: XAmzTargetDescribeIndexPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the field index policies of the specified log group. For more information about field index policies,
        see PutIndexPolicy. If a specified log group has a log-group level index policy, that policy is returned by this
        operation. If a specified log group doesn't have a log-group level index policy, but an account-wide index
        policy applies to it, that account-wide policy is returned by this operation. To find information about only
        account-level policies, use DescribeAccountPolicies instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_index_policies(x_amz_target, request_options=request_options))

    def put_index_policy(
        self, x_amz_target: XAmzTargetPutIndexPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a field index policy for the specified log group. Only log groups in the Standard log
        class support field index policies. For more information about log classes, see Log classes. You can use field
        index policies to create field indexes on fields found in log events in the log group. Creating field indexes
        speeds up and lowers the costs for CloudWatch Logs Insights queries that reference those field indexes, because
        these queries attempt to skip the processing of log events that are known to not match the indexed field. Good
        fields to index are fields that you often need to query for and fields or values that match only a small
        fraction of the total log events. Common examples of indexes include request ID, session ID, userID, and
        instance IDs. For more information, see Create field indexes to improve query performance and reduce costs. You
        can configure indexed fields as facets to enable interactive exploration and filtering of your logs in the
        CloudWatch Logs Insights console. Facets allow you to view value distributions and counts for indexed fields
        without running queries. When you create a field index, you can optionally set it as a facet to enable this
        inter

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_index_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> IndexPolicyApiWithRawResponse:
        return self._with_raw_response


class AsyncIndexPolicyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIndexPolicyApiWithRawResponse(client, server, auth)

    async def delete_index_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a log-group level field index policy that was applied to a single log group. The indexing of the log
        events that happened before you delete the policy will still be used for as many as 30 days to improve
        CloudWatch Logs Insights queries. If the deleted policy included facet configurations, those facets will no
        longer be available for interactive exploration in the CloudWatch Logs Insights console for this log group.
        However, facet data is retained for up to 30 days. You can't use this operation to delete an account-level index
        policy. Instead, use DeleteAccountPolicy. If you delete a log-group level field index policy and there is an
        account-level field index policy, in a few minutes the log group begins using that account-wide policy to index
        new incoming log events. This operation only affects log group-level policies, including any facet
        configurations, and preserves any data source-based account policies that may apply to the log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_index_policy(x_amz_target, request_options=request_options))

    async def describe_index_policies(
        self,
        x_amz_target: XAmzTargetDescribeIndexPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the field index policies of the specified log group. For more information about field index policies,
        see PutIndexPolicy. If a specified log group has a log-group level index policy, that policy is returned by this
        operation. If a specified log group doesn't have a log-group level index policy, but an account-wide index
        policy applies to it, that account-wide policy is returned by this operation. To find information about only
        account-level policies, use DescribeAccountPolicies instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_index_policies(x_amz_target, request_options=request_options)
        )

    async def put_index_policy(
        self, x_amz_target: XAmzTargetPutIndexPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a field index policy for the specified log group. Only log groups in the Standard log
        class support field index policies. For more information about log classes, see Log classes. You can use field
        index policies to create field indexes on fields found in log events in the log group. Creating field indexes
        speeds up and lowers the costs for CloudWatch Logs Insights queries that reference those field indexes, because
        these queries attempt to skip the processing of log events that are known to not match the indexed field. Good
        fields to index are fields that you often need to query for and fields or values that match only a small
        fraction of the total log events. Common examples of indexes include request ID, session ID, userID, and
        instance IDs. For more information, see Create field indexes to improve query performance and reduce costs. You
        can configure indexed fields as facets to enable interactive exploration and filtering of your logs in the
        CloudWatch Logs Insights console. Facets allow you to view value distributions and counts for indexed fields
        without running queries. When you create a field index, you can optionally set it as a facet to enable this
        inter

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_index_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIndexPolicyApiWithRawResponse:
        return self._with_raw_response


class IndexPolicyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_index_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIndexPolicyErrorBody]:
        """Deletes a log-group level field index policy that was applied to a single log group. The indexing of the log
        events that happened before you delete the policy will still be used for as many as 30 days to improve
        CloudWatch Logs Insights queries. If the deleted policy included facet configurations, those facets will no
        longer be available for interactive exploration in the CloudWatch Logs Insights console for this log group.
        However, facet data is retained for up to 30 days. You can't use this operation to delete an account-level index
        policy. Instead, use DeleteAccountPolicy. If you delete a log-group level field index policy and there is an
        account-level field index policy, in a few minutes the log group begins using that account-wide policy to index
        new incoming log events. This operation only affects log group-level policies, including any facet
        configurations, and preserves any data source-based account policies that may apply to the log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIndexPolicy"),
            headers=[
                param[XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_index_policy_error_mapper,
            request_options=request_options,
        )

    def describe_index_policies(
        self, x_amz_target: XAmzTargetDescribeIndexPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeIndexPoliciesErrorBody]:
        """Returns the field index policies of the specified log group. For more information about field index policies,
        see PutIndexPolicy. If a specified log group has a log-group level index policy, that policy is returned by this
        operation. If a specified log group doesn't have a log-group level index policy, but an account-wide index
        policy applies to it, that account-wide policy is returned by this operation. To find information about only
        account-level policies, use DescribeAccountPolicies instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeIndexPolicies"),
            headers=[
                param[XAmzTargetDescribeIndexPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_index_policies_error_mapper,
            request_options=request_options,
        )

    def put_index_policy(
        self, x_amz_target: XAmzTargetPutIndexPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutIndexPolicyErrorBody]:
        """Creates or updates a field index policy for the specified log group. Only log groups in the Standard log
        class support field index policies. For more information about log classes, see Log classes. You can use field
        index policies to create field indexes on fields found in log events in the log group. Creating field indexes
        speeds up and lowers the costs for CloudWatch Logs Insights queries that reference those field indexes, because
        these queries attempt to skip the processing of log events that are known to not match the indexed field. Good
        fields to index are fields that you often need to query for and fields or values that match only a small
        fraction of the total log events. Common examples of indexes include request ID, session ID, userID, and
        instance IDs. For more information, see Create field indexes to improve query performance and reduce costs. You
        can configure indexed fields as facets to enable interactive exploration and filtering of your logs in the
        CloudWatch Logs Insights console. Facets allow you to view value distributions and counts for indexed fields
        without running queries. When you create a field index, you can optionally set it as a facet to enable this
        inter

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutIndexPolicy"),
            headers=[
                param[XAmzTargetPutIndexPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_index_policy_error_mapper,
            request_options=request_options,
        )


class AsyncIndexPolicyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_index_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIndexPolicyErrorBody]:
        """Deletes a log-group level field index policy that was applied to a single log group. The indexing of the log
        events that happened before you delete the policy will still be used for as many as 30 days to improve
        CloudWatch Logs Insights queries. If the deleted policy included facet configurations, those facets will no
        longer be available for interactive exploration in the CloudWatch Logs Insights console for this log group.
        However, facet data is retained for up to 30 days. You can't use this operation to delete an account-level index
        policy. Instead, use DeleteAccountPolicy. If you delete a log-group level field index policy and there is an
        account-level field index policy, in a few minutes the log group begins using that account-wide policy to index
        new incoming log events. This operation only affects log group-level policies, including any facet
        configurations, and preserves any data source-based account policies that may apply to the log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIndexPolicy"),
            headers=[
                param[XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_index_policy_error_mapper,
            request_options=request_options,
        )

    async def describe_index_policies(
        self,
        x_amz_target: XAmzTargetDescribeIndexPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeIndexPoliciesErrorBody]:
        """Returns the field index policies of the specified log group. For more information about field index policies,
        see PutIndexPolicy. If a specified log group has a log-group level index policy, that policy is returned by this
        operation. If a specified log group doesn't have a log-group level index policy, but an account-wide index
        policy applies to it, that account-wide policy is returned by this operation. To find information about only
        account-level policies, use DescribeAccountPolicies instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeIndexPolicies"),
            headers=[
                param[XAmzTargetDescribeIndexPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_index_policies_error_mapper,
            request_options=request_options,
        )

    async def put_index_policy(
        self, x_amz_target: XAmzTargetPutIndexPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutIndexPolicyErrorBody]:
        """Creates or updates a field index policy for the specified log group. Only log groups in the Standard log
        class support field index policies. For more information about log classes, see Log classes. You can use field
        index policies to create field indexes on fields found in log events in the log group. Creating field indexes
        speeds up and lowers the costs for CloudWatch Logs Insights queries that reference those field indexes, because
        these queries attempt to skip the processing of log events that are known to not match the indexed field. Good
        fields to index are fields that you often need to query for and fields or values that match only a small
        fraction of the total log events. Common examples of indexes include request ID, session ID, userID, and
        instance IDs. For more information, see Create field indexes to improve query performance and reduce costs. You
        can configure indexed fields as facets to enable interactive exploration and filtering of your logs in the
        CloudWatch Logs Insights console. Facets allow you to view value distributions and counts for indexed fields
        without running queries. When you create a field index, you can optionally set it as a facet to enable this
        inter

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutIndexPolicy"),
            headers=[
                param[XAmzTargetPutIndexPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_index_policy_error_mapper,
            request_options=request_options,
        )
