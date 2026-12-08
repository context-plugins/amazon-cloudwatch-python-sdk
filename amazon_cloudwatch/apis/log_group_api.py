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
from ..errors.create_log_group_error import CreateLogGroupErrorBody, create_log_group_error_mapper
from ..errors.delete_log_group_error import DeleteLogGroupErrorBody, delete_log_group_error_mapper
from ..errors.describe_log_groups_error import DescribeLogGroupsErrorBody, describe_log_groups_error_mapper
from ..errors.list_log_groups_error import ListLogGroupsErrorBody, list_log_groups_error_mapper
from ..errors.list_log_groups_for_query_error import (
    ListLogGroupsForQueryErrorBody,
    list_log_groups_for_query_error_mapper,
)
from ..errors.tag_log_group_error import TagLogGroupErrorBody, tag_log_group_error_mapper
from ..errors.untag_log_group_error import UntagLogGroupErrorBody, untag_log_group_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_log_group_api import XAmzTargetAmazonCloudWatchLogGroupApiOrStr
from ..models.enums.x_amz_target_delete_log_group import XAmzTargetDeleteLogGroupOrStr
from ..models.enums.x_amz_target_describe_log_groups import XAmzTargetDescribeLogGroupsOrStr
from ..models.enums.x_amz_target_list_log_groups import XAmzTargetListLogGroupsOrStr
from ..models.enums.x_amz_target_list_log_groups_for_query import XAmzTargetListLogGroupsForQueryOrStr
from ..models.enums.x_amz_target_tag_log_group import XAmzTargetTagLogGroupOrStr
from ..models.enums.x_amz_target_untag_log_group import XAmzTargetUntagLogGroupOrStr
from ..server.server import Server


class LogGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LogGroupApiWithRawResponse(client, server, auth)

    def create_log_group(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a log group with the specified name. You can create up to 1,000,000 log groups per Region per
        account. You must use the following guidelines when naming a log group: Log group names must be unique within a
        Region for an Amazon Web Services account. Log group names can be between 1 and 512 characters long. Log group
        names consist of the following characters: a-z, A-Z, 0-9, '_' (underscore), '-' (hyphen), '/' (forward slash),
        '.' (period), and '#' (number sign) Log group names can't start with the string aws/ When you create a log
        group, by default the log events in the log group do not expire. To set a retention policy so that events expire
        and are deleted after a specified time, use PutRetentionPolicy. If you associate an KMS key with the log group,
        ingested data is encrypted using the KMS key. This association is stored as long as the data encrypted with the
        KMS key is still within CloudWatch Logs. This enables CloudWatch Logs to decrypt this data whenever it is
        requested. If you attempt to associate a KMS key with the log group but the KMS key does not exist or the KMS
        key is disabled, you receive an InvalidParameterException error. CloudWatch Logs supports only symmetric

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceAlreadyExistsException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_log_group(x_amz_target, request_options=request_options))

    def delete_log_group(
        self, x_amz_target: XAmzTargetDeleteLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified log group and permanently deletes all the archived log events associated with the log
        group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_log_group(x_amz_target, request_options=request_options))

    def describe_log_groups(
        self, x_amz_target: XAmzTargetDescribeLogGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about log groups, including data sources that ingest into each log group. You can return
        all your log groups or filter the results by prefix. The results are ASCII-sorted by log group name. If an
        account-level retention policy applies to a log group, retentionInDays shows the retention period from that
        policy, and retentionPolicyName shows the name of the policy. CloudWatch Logs doesn't support IAM policies that
        control access to the DescribeLogGroups action by using the aws:ResourceTag/key-name condition key. Other
        CloudWatch Logs actions do support the use of the aws:ResourceTag/key-name condition key to control access. For
        more information about using tags to control access, see Controlling access to Amazon Web Services resources
        using tags. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring
        account and view data from the linked source accounts. For more information, see CloudWatch cross-account
        observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_log_groups(x_amz_target, request_options=request_options))

    def list_log_groups(
        self, x_amz_target: XAmzTargetListLogGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of log groups in the Region in your account. If you are performing this action in a monitoring
        account, you can choose to also return log groups from source accounts that are linked to the monitoring
        account. For more information about using cross-account observability to set up monitoring accounts and source
        accounts, see CloudWatch cross-account observability. You can optionally filter the results by log group class,
        log group name pattern, field indexes, data sources, field index names, or log group tags. If you specify more
        than one filter type, the results include log groups that satisfy all filters. This operation is paginated. By
        default, your first use of this operation returns 50 results, and includes a token to use in a subsequent
        operation to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_log_groups(x_amz_target, request_options=request_options))

    def list_log_groups_for_query(
        self, x_amz_target: XAmzTargetListLogGroupsForQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of the log groups that were analyzed during a single CloudWatch Logs Insights query. This can
        be useful for queries that use log group name prefixes or the filterIndex command, because the log groups are
        dynamically selected in these cases. For more information about field indexes, see Create field indexes to
        improve query performance and reduce costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_log_groups_for_query(x_amz_target, request_options=request_options))

    def tag_log_group(
        self, x_amz_target: XAmzTargetTagLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The TagLogGroup operation is on the path to deprecation. We recommend that you use TagResource instead. Adds
        or updates the specified tags for the specified log group. To list the tags for a log group, use
        ListTagsForResource. To remove tags, use UntagResource. For more information about tags, see Tag Log Groups in
        Amazon CloudWatch Logs in the Amazon CloudWatch Logs User Guide. CloudWatch Logs doesn't support IAM policies
        that prevent users from assigning specified tags to log groups using the aws:Resource/key-name or aws:TagKeys
        condition keys. For more information about using tags to control access, see Controlling access to Amazon Web
        Services resources using tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_log_group(x_amz_target, request_options=request_options))

    def untag_log_group(
        self, x_amz_target: XAmzTargetUntagLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The UntagLogGroup operation is on the path to deprecation. We recommend that you use UntagResource instead.
        Removes the specified tags from the specified log group. To list the tags for a log group, use
        ListTagsForResource. To add tags, use TagResource. When using IAM policies to control tag management for
        CloudWatch Logs log groups, the condition keys aws:Resource/key-name and aws:TagKeys cannot be used to restrict
        which tags users can assign.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_log_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LogGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncLogGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLogGroupApiWithRawResponse(client, server, auth)

    async def create_log_group(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a log group with the specified name. You can create up to 1,000,000 log groups per Region per
        account. You must use the following guidelines when naming a log group: Log group names must be unique within a
        Region for an Amazon Web Services account. Log group names can be between 1 and 512 characters long. Log group
        names consist of the following characters: a-z, A-Z, 0-9, '_' (underscore), '-' (hyphen), '/' (forward slash),
        '.' (period), and '#' (number sign) Log group names can't start with the string aws/ When you create a log
        group, by default the log events in the log group do not expire. To set a retention policy so that events expire
        and are deleted after a specified time, use PutRetentionPolicy. If you associate an KMS key with the log group,
        ingested data is encrypted using the KMS key. This association is stored as long as the data encrypted with the
        KMS key is still within CloudWatch Logs. This enables CloudWatch Logs to decrypt this data whenever it is
        requested. If you attempt to associate a KMS key with the log group but the KMS key does not exist or the KMS
        key is disabled, you receive an InvalidParameterException error. CloudWatch Logs supports only symmetric

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceAlreadyExistsException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_log_group(x_amz_target, request_options=request_options))

    async def delete_log_group(
        self, x_amz_target: XAmzTargetDeleteLogGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified log group and permanently deletes all the archived log events associated with the log
        group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException;
                ValidationException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_log_group(x_amz_target, request_options=request_options))

    async def describe_log_groups(
        self,
        x_amz_target: XAmzTargetDescribeLogGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about log groups, including data sources that ingest into each log group. You can return
        all your log groups or filter the results by prefix. The results are ASCII-sorted by log group name. If an
        account-level retention policy applies to a log group, retentionInDays shows the retention period from that
        policy, and retentionPolicyName shows the name of the policy. CloudWatch Logs doesn't support IAM policies that
        control access to the DescribeLogGroups action by using the aws:ResourceTag/key-name condition key. Other
        CloudWatch Logs actions do support the use of the aws:ResourceTag/key-name condition key to control access. For
        more information about using tags to control access, see Controlling access to Amazon Web Services resources
        using tags. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring
        account and view data from the linked source accounts. For more information, see CloudWatch cross-account
        observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_log_groups(x_amz_target, request_options=request_options))

    async def list_log_groups(
        self, x_amz_target: XAmzTargetListLogGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of log groups in the Region in your account. If you are performing this action in a monitoring
        account, you can choose to also return log groups from source accounts that are linked to the monitoring
        account. For more information about using cross-account observability to set up monitoring accounts and source
        accounts, see CloudWatch cross-account observability. You can optionally filter the results by log group class,
        log group name pattern, field indexes, data sources, field index names, or log group tags. If you specify more
        than one filter type, the results include log groups that satisfy all filters. This operation is paginated. By
        default, your first use of this operation returns 50 results, and includes a token to use in a subsequent
        operation to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_log_groups(x_amz_target, request_options=request_options))

    async def list_log_groups_for_query(
        self,
        x_amz_target: XAmzTargetListLogGroupsForQueryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the log groups that were analyzed during a single CloudWatch Logs Insights query. This can
        be useful for queries that use log group name prefixes or the filterIndex command, because the log groups are
        dynamically selected in these cases. For more information about field indexes, see Create field indexes to
        improve query performance and reduce costs.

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
            await self._with_raw_response.list_log_groups_for_query(x_amz_target, request_options=request_options)
        )

    async def tag_log_group(
        self, x_amz_target: XAmzTargetTagLogGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The TagLogGroup operation is on the path to deprecation. We recommend that you use TagResource instead. Adds
        or updates the specified tags for the specified log group. To list the tags for a log group, use
        ListTagsForResource. To remove tags, use UntagResource. For more information about tags, see Tag Log Groups in
        Amazon CloudWatch Logs in the Amazon CloudWatch Logs User Guide. CloudWatch Logs doesn't support IAM policies
        that prevent users from assigning specified tags to log groups using the aws:Resource/key-name or aws:TagKeys
        condition keys. For more information about using tags to control access, see Controlling access to Amazon Web
        Services resources using tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_log_group(x_amz_target, request_options=request_options))

    async def untag_log_group(
        self, x_amz_target: XAmzTargetUntagLogGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The UntagLogGroup operation is on the path to deprecation. We recommend that you use UntagResource instead.
        Removes the specified tags from the specified log group. To list the tags for a log group, use
        ListTagsForResource. To add tags, use TagResource. When using IAM policies to control tag management for
        CloudWatch Logs log groups, the condition keys aws:Resource/key-name and aws:TagKeys cannot be used to restrict
        which tags users can assign.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_log_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLogGroupApiWithRawResponse:
        return self._with_raw_response


class LogGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_log_group(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLogGroupErrorBody]:
        """Creates a log group with the specified name. You can create up to 1,000,000 log groups per Region per
        account. You must use the following guidelines when naming a log group: Log group names must be unique within a
        Region for an Amazon Web Services account. Log group names can be between 1 and 512 characters long. Log group
        names consist of the following characters: a-z, A-Z, 0-9, '_' (underscore), '-' (hyphen), '/' (forward slash),
        '.' (period), and '#' (number sign) Log group names can't start with the string aws/ When you create a log
        group, by default the log events in the log group do not expire. To set a retention policy so that events expire
        and are deleted after a specified time, use PutRetentionPolicy. If you associate an KMS key with the log group,
        ingested data is encrypted using the KMS key. This association is stored as long as the data encrypted with the
        KMS key is still within CloudWatch Logs. This enables CloudWatch Logs to decrypt this data whenever it is
        requested. If you attempt to associate a KMS key with the log group but the KMS key does not exist or the KMS
        key is disabled, you receive an InvalidParameterException error. CloudWatch Logs supports only symmetric

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLogGroup"),
            headers=[
                param[XAmzTargetAmazonCloudWatchLogGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_log_group_error_mapper,
            request_options=request_options,
        )

    def delete_log_group(
        self, x_amz_target: XAmzTargetDeleteLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLogGroupErrorBody]:
        """Deletes the specified log group and permanently deletes all the archived log events associated with the log
        group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLogGroup"),
            headers=[
                param[XAmzTargetDeleteLogGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_log_group_error_mapper,
            request_options=request_options,
        )

    def describe_log_groups(
        self, x_amz_target: XAmzTargetDescribeLogGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLogGroupsErrorBody]:
        """Returns information about log groups, including data sources that ingest into each log group. You can return
        all your log groups or filter the results by prefix. The results are ASCII-sorted by log group name. If an
        account-level retention policy applies to a log group, retentionInDays shows the retention period from that
        policy, and retentionPolicyName shows the name of the policy. CloudWatch Logs doesn't support IAM policies that
        control access to the DescribeLogGroups action by using the aws:ResourceTag/key-name condition key. Other
        CloudWatch Logs actions do support the use of the aws:ResourceTag/key-name condition key to control access. For
        more information about using tags to control access, see Controlling access to Amazon Web Services resources
        using tags. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring
        account and view data from the linked source accounts. For more information, see CloudWatch cross-account
        observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLogGroups"),
            headers=[
                param[XAmzTargetDescribeLogGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_log_groups_error_mapper,
            request_options=request_options,
        )

    def list_log_groups(
        self, x_amz_target: XAmzTargetListLogGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLogGroupsErrorBody]:
        """Returns a list of log groups in the Region in your account. If you are performing this action in a monitoring
        account, you can choose to also return log groups from source accounts that are linked to the monitoring
        account. For more information about using cross-account observability to set up monitoring accounts and source
        accounts, see CloudWatch cross-account observability. You can optionally filter the results by log group class,
        log group name pattern, field indexes, data sources, field index names, or log group tags. If you specify more
        than one filter type, the results include log groups that satisfy all filters. This operation is paginated. By
        default, your first use of this operation returns 50 results, and includes a token to use in a subsequent
        operation to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLogGroups"),
            headers=[
                param[XAmzTargetListLogGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_log_groups_error_mapper,
            request_options=request_options,
        )

    def list_log_groups_for_query(
        self, x_amz_target: XAmzTargetListLogGroupsForQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLogGroupsForQueryErrorBody]:
        """Returns a list of the log groups that were analyzed during a single CloudWatch Logs Insights query. This can
        be useful for queries that use log group name prefixes or the filterIndex command, because the log groups are
        dynamically selected in these cases. For more information about field indexes, see Create field indexes to
        improve query performance and reduce costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLogGroupsForQuery"),
            headers=[
                param[XAmzTargetListLogGroupsForQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_log_groups_for_query_error_mapper,
            request_options=request_options,
        )

    def tag_log_group(
        self, x_amz_target: XAmzTargetTagLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagLogGroupErrorBody]:
        """The TagLogGroup operation is on the path to deprecation. We recommend that you use TagResource instead. Adds
        or updates the specified tags for the specified log group. To list the tags for a log group, use
        ListTagsForResource. To remove tags, use UntagResource. For more information about tags, see Tag Log Groups in
        Amazon CloudWatch Logs in the Amazon CloudWatch Logs User Guide. CloudWatch Logs doesn't support IAM policies
        that prevent users from assigning specified tags to log groups using the aws:Resource/key-name or aws:TagKeys
        condition keys. For more information about using tags to control access, see Controlling access to Amazon Web
        Services resources using tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagLogGroup"),
            headers=[
                param[XAmzTargetTagLogGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_log_group_error_mapper,
            request_options=request_options,
        )

    def untag_log_group(
        self, x_amz_target: XAmzTargetUntagLogGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagLogGroupErrorBody]:
        """The UntagLogGroup operation is on the path to deprecation. We recommend that you use UntagResource instead.
        Removes the specified tags from the specified log group. To list the tags for a log group, use
        ListTagsForResource. To add tags, use TagResource. When using IAM policies to control tag management for
        CloudWatch Logs log groups, the condition keys aws:Resource/key-name and aws:TagKeys cannot be used to restrict
        which tags users can assign.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagLogGroup"),
            headers=[
                param[XAmzTargetUntagLogGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_log_group_error_mapper,
            request_options=request_options,
        )


class AsyncLogGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_log_group(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLogGroupErrorBody]:
        """Creates a log group with the specified name. You can create up to 1,000,000 log groups per Region per
        account. You must use the following guidelines when naming a log group: Log group names must be unique within a
        Region for an Amazon Web Services account. Log group names can be between 1 and 512 characters long. Log group
        names consist of the following characters: a-z, A-Z, 0-9, '_' (underscore), '-' (hyphen), '/' (forward slash),
        '.' (period), and '#' (number sign) Log group names can't start with the string aws/ When you create a log
        group, by default the log events in the log group do not expire. To set a retention policy so that events expire
        and are deleted after a specified time, use PutRetentionPolicy. If you associate an KMS key with the log group,
        ingested data is encrypted using the KMS key. This association is stored as long as the data encrypted with the
        KMS key is still within CloudWatch Logs. This enables CloudWatch Logs to decrypt this data whenever it is
        requested. If you attempt to associate a KMS key with the log group but the KMS key does not exist or the KMS
        key is disabled, you receive an InvalidParameterException error. CloudWatch Logs supports only symmetric

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLogGroup"),
            headers=[
                param[XAmzTargetAmazonCloudWatchLogGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_log_group_error_mapper,
            request_options=request_options,
        )

    async def delete_log_group(
        self, x_amz_target: XAmzTargetDeleteLogGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLogGroupErrorBody]:
        """Deletes the specified log group and permanently deletes all the archived log events associated with the log
        group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLogGroup"),
            headers=[
                param[XAmzTargetDeleteLogGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_log_group_error_mapper,
            request_options=request_options,
        )

    async def describe_log_groups(
        self,
        x_amz_target: XAmzTargetDescribeLogGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLogGroupsErrorBody]:
        """Returns information about log groups, including data sources that ingest into each log group. You can return
        all your log groups or filter the results by prefix. The results are ASCII-sorted by log group name. If an
        account-level retention policy applies to a log group, retentionInDays shows the retention period from that
        policy, and retentionPolicyName shows the name of the policy. CloudWatch Logs doesn't support IAM policies that
        control access to the DescribeLogGroups action by using the aws:ResourceTag/key-name condition key. Other
        CloudWatch Logs actions do support the use of the aws:ResourceTag/key-name condition key to control access. For
        more information about using tags to control access, see Controlling access to Amazon Web Services resources
        using tags. If you are using CloudWatch cross-account observability, you can use this operation in a monitoring
        account and view data from the linked source accounts. For more information, see CloudWatch cross-account
        observability.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLogGroups"),
            headers=[
                param[XAmzTargetDescribeLogGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_log_groups_error_mapper,
            request_options=request_options,
        )

    async def list_log_groups(
        self, x_amz_target: XAmzTargetListLogGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLogGroupsErrorBody]:
        """Returns a list of log groups in the Region in your account. If you are performing this action in a monitoring
        account, you can choose to also return log groups from source accounts that are linked to the monitoring
        account. For more information about using cross-account observability to set up monitoring accounts and source
        accounts, see CloudWatch cross-account observability. You can optionally filter the results by log group class,
        log group name pattern, field indexes, data sources, field index names, or log group tags. If you specify more
        than one filter type, the results include log groups that satisfy all filters. This operation is paginated. By
        default, your first use of this operation returns 50 results, and includes a token to use in a subsequent
        operation to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLogGroups"),
            headers=[
                param[XAmzTargetListLogGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_log_groups_error_mapper,
            request_options=request_options,
        )

    async def list_log_groups_for_query(
        self,
        x_amz_target: XAmzTargetListLogGroupsForQueryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLogGroupsForQueryErrorBody]:
        """Returns a list of the log groups that were analyzed during a single CloudWatch Logs Insights query. This can
        be useful for queries that use log group name prefixes or the filterIndex command, because the log groups are
        dynamically selected in these cases. For more information about field indexes, see Create field indexes to
        improve query performance and reduce costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLogGroupsForQuery"),
            headers=[
                param[XAmzTargetListLogGroupsForQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_log_groups_for_query_error_mapper,
            request_options=request_options,
        )

    async def tag_log_group(
        self, x_amz_target: XAmzTargetTagLogGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagLogGroupErrorBody]:
        """The TagLogGroup operation is on the path to deprecation. We recommend that you use TagResource instead. Adds
        or updates the specified tags for the specified log group. To list the tags for a log group, use
        ListTagsForResource. To remove tags, use UntagResource. For more information about tags, see Tag Log Groups in
        Amazon CloudWatch Logs in the Amazon CloudWatch Logs User Guide. CloudWatch Logs doesn't support IAM policies
        that prevent users from assigning specified tags to log groups using the aws:Resource/key-name or aws:TagKeys
        condition keys. For more information about using tags to control access, see Controlling access to Amazon Web
        Services resources using tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagLogGroup"),
            headers=[
                param[XAmzTargetTagLogGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_log_group_error_mapper,
            request_options=request_options,
        )

    async def untag_log_group(
        self, x_amz_target: XAmzTargetUntagLogGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagLogGroupErrorBody]:
        """The UntagLogGroup operation is on the path to deprecation. We recommend that you use UntagResource instead.
        Removes the specified tags from the specified log group. To list the tags for a log group, use
        ListTagsForResource. To add tags, use TagResource. When using IAM policies to control tag management for
        CloudWatch Logs log groups, the condition keys aws:Resource/key-name and aws:TagKeys cannot be used to restrict
        which tags users can assign.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagLogGroup"),
            headers=[
                param[XAmzTargetUntagLogGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_log_group_error_mapper,
            request_options=request_options,
        )
