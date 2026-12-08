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
from ..errors.cancel_import_task_error import CancelImportTaskErrorBody, cancel_import_task_error_mapper
from ..errors.create_import_task_error import CreateImportTaskErrorBody, create_import_task_error_mapper
from ..errors.describe_import_tasks_error import DescribeImportTasksErrorBody, describe_import_tasks_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_import_task_api import XAmzTargetAmazonCloudWatchImportTaskApiOrStr
from ..models.enums.x_amz_target_create_import_task import XAmzTargetCreateImportTaskOrStr
from ..models.enums.x_amz_target_describe_import_tasks import XAmzTargetDescribeImportTasksOrStr
from ..server.server import Server


class ImportTask:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImportTaskWithRawResponse(client, server, auth)

    def cancel_import_task(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchImportTaskApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an active import task and stops importing data from the CloudTrail Lake Event Data Store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_import_task(x_amz_target, request_options=request_options))

    def create_import_task(
        self, x_amz_target: XAmzTargetCreateImportTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts an import from a data source to CloudWatch Log and creates a managed log group as the destination for
        the imported data. Currently, CloudTrail Event Data Store is the only supported data source. The import task
        must satisfy the following constraints: The specified source must be in an ACTIVE state. The API caller must
        have permissions to access the data in the provided source and to perform iam:PassRole on the provided import
        role which has the same permissions, as described below. The provided IAM role must trust the
        "cloudtrail.amazonaws.com" principal and have the following permissions: cloudtrail:GetEventDataStoreData
        logs:CreateLogGroup logs:CreateLogStream logs:PutResourcePolicy (If source has an associated Amazon Web Services
        KMS Key) kms:Decrypt (If source has an associated Amazon Web Services KMS Key) kms:GenerateDataKey Example IAM
        policy for provided import role: [ { "Effect": "Allow", "Action": "iam:PassRole", "Resource":
        "arn:aws:iam::123456789012:role/apiCallerCredentials", "Condition": { "StringLike": {
        "iam:AssociatedResourceARN":
        "arn:aws:logs:us-east-1:123456789012:log-group:aws/cloudtrail/f1d45bff-d0e3-4868-b5d9-2eb678aa32fb:*" } } }, {
        "Effect": "Allow",

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConflictException; InvalidOperationException; InvalidParameterException;
                ResourceNotFoundException; ThrottlingException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_import_task(x_amz_target, request_options=request_options))

    def describe_import_tasks(
        self, x_amz_target: XAmzTargetDescribeImportTasksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists and describes import tasks, with optional filtering by import status and source ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_import_tasks(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ImportTaskWithRawResponse:
        return self._with_raw_response


class AsyncImportTask:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImportTaskWithRawResponse(client, server, auth)

    async def cancel_import_task(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchImportTaskApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an active import task and stops importing data from the CloudTrail Lake Event Data Store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_import_task(x_amz_target, request_options=request_options))

    async def create_import_task(
        self, x_amz_target: XAmzTargetCreateImportTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts an import from a data source to CloudWatch Log and creates a managed log group as the destination for
        the imported data. Currently, CloudTrail Event Data Store is the only supported data source. The import task
        must satisfy the following constraints: The specified source must be in an ACTIVE state. The API caller must
        have permissions to access the data in the provided source and to perform iam:PassRole on the provided import
        role which has the same permissions, as described below. The provided IAM role must trust the
        "cloudtrail.amazonaws.com" principal and have the following permissions: cloudtrail:GetEventDataStoreData
        logs:CreateLogGroup logs:CreateLogStream logs:PutResourcePolicy (If source has an associated Amazon Web Services
        KMS Key) kms:Decrypt (If source has an associated Amazon Web Services KMS Key) kms:GenerateDataKey Example IAM
        policy for provided import role: [ { "Effect": "Allow", "Action": "iam:PassRole", "Resource":
        "arn:aws:iam::123456789012:role/apiCallerCredentials", "Condition": { "StringLike": {
        "iam:AssociatedResourceARN":
        "arn:aws:logs:us-east-1:123456789012:log-group:aws/cloudtrail/f1d45bff-d0e3-4868-b5d9-2eb678aa32fb:*" } } }, {
        "Effect": "Allow",

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConflictException; InvalidOperationException; InvalidParameterException;
                ResourceNotFoundException; ThrottlingException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_import_task(x_amz_target, request_options=request_options))

    async def describe_import_tasks(
        self,
        x_amz_target: XAmzTargetDescribeImportTasksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists and describes import tasks, with optional filtering by import status and source ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_import_tasks(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncImportTaskWithRawResponse:
        return self._with_raw_response


class ImportTaskWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_import_task(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchImportTaskApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelImportTaskErrorBody]:
        """Cancels an active import task and stops importing data from the CloudTrail Lake Event Data Store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelImportTask"),
            headers=[
                param[XAmzTargetAmazonCloudWatchImportTaskApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_import_task_error_mapper,
            request_options=request_options,
        )

    def create_import_task(
        self, x_amz_target: XAmzTargetCreateImportTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateImportTaskErrorBody]:
        """Starts an import from a data source to CloudWatch Log and creates a managed log group as the destination for
        the imported data. Currently, CloudTrail Event Data Store is the only supported data source. The import task
        must satisfy the following constraints: The specified source must be in an ACTIVE state. The API caller must
        have permissions to access the data in the provided source and to perform iam:PassRole on the provided import
        role which has the same permissions, as described below. The provided IAM role must trust the
        "cloudtrail.amazonaws.com" principal and have the following permissions: cloudtrail:GetEventDataStoreData
        logs:CreateLogGroup logs:CreateLogStream logs:PutResourcePolicy (If source has an associated Amazon Web Services
        KMS Key) kms:Decrypt (If source has an associated Amazon Web Services KMS Key) kms:GenerateDataKey Example IAM
        policy for provided import role: [ { "Effect": "Allow", "Action": "iam:PassRole", "Resource":
        "arn:aws:iam::123456789012:role/apiCallerCredentials", "Condition": { "StringLike": {
        "iam:AssociatedResourceARN":
        "arn:aws:logs:us-east-1:123456789012:log-group:aws/cloudtrail/f1d45bff-d0e3-4868-b5d9-2eb678aa32fb:*" } } }, {
        "Effect": "Allow",

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateImportTask"),
            headers=[
                param[XAmzTargetCreateImportTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_import_task_error_mapper,
            request_options=request_options,
        )

    def describe_import_tasks(
        self, x_amz_target: XAmzTargetDescribeImportTasksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeImportTasksErrorBody]:
        """Lists and describes import tasks, with optional filtering by import status and source ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImportTasks"),
            headers=[
                param[XAmzTargetDescribeImportTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_import_tasks_error_mapper,
            request_options=request_options,
        )


class AsyncImportTaskWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_import_task(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchImportTaskApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelImportTaskErrorBody]:
        """Cancels an active import task and stops importing data from the CloudTrail Lake Event Data Store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelImportTask"),
            headers=[
                param[XAmzTargetAmazonCloudWatchImportTaskApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_import_task_error_mapper,
            request_options=request_options,
        )

    async def create_import_task(
        self, x_amz_target: XAmzTargetCreateImportTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateImportTaskErrorBody]:
        """Starts an import from a data source to CloudWatch Log and creates a managed log group as the destination for
        the imported data. Currently, CloudTrail Event Data Store is the only supported data source. The import task
        must satisfy the following constraints: The specified source must be in an ACTIVE state. The API caller must
        have permissions to access the data in the provided source and to perform iam:PassRole on the provided import
        role which has the same permissions, as described below. The provided IAM role must trust the
        "cloudtrail.amazonaws.com" principal and have the following permissions: cloudtrail:GetEventDataStoreData
        logs:CreateLogGroup logs:CreateLogStream logs:PutResourcePolicy (If source has an associated Amazon Web Services
        KMS Key) kms:Decrypt (If source has an associated Amazon Web Services KMS Key) kms:GenerateDataKey Example IAM
        policy for provided import role: [ { "Effect": "Allow", "Action": "iam:PassRole", "Resource":
        "arn:aws:iam::123456789012:role/apiCallerCredentials", "Condition": { "StringLike": {
        "iam:AssociatedResourceARN":
        "arn:aws:logs:us-east-1:123456789012:log-group:aws/cloudtrail/f1d45bff-d0e3-4868-b5d9-2eb678aa32fb:*" } } }, {
        "Effect": "Allow",

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateImportTask"),
            headers=[
                param[XAmzTargetCreateImportTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_import_task_error_mapper,
            request_options=request_options,
        )

    async def describe_import_tasks(
        self,
        x_amz_target: XAmzTargetDescribeImportTasksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeImportTasksErrorBody]:
        """Lists and describes import tasks, with optional filtering by import status and source ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImportTasks"),
            headers=[
                param[XAmzTargetDescribeImportTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_import_tasks_error_mapper,
            request_options=request_options,
        )
