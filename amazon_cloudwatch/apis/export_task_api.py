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
from ..errors.cancel_export_task_error import CancelExportTaskErrorBody, cancel_export_task_error_mapper
from ..errors.create_export_task_error import CreateExportTaskErrorBody, create_export_task_error_mapper
from ..errors.describe_export_tasks_error import DescribeExportTasksErrorBody, describe_export_tasks_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_export_task_api import XAmzTargetAmazonCloudWatchExportTaskApiOrStr
from ..models.enums.x_amz_target_create_export_task import XAmzTargetCreateExportTaskOrStr
from ..models.enums.x_amz_target_describe_export_tasks import XAmzTargetDescribeExportTasksOrStr
from ..server.server import Server


class ExportTaskApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExportTaskApiWithRawResponse(client, server, auth)

    def cancel_export_task(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchExportTaskApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified export task. The task must be in the PENDING or RUNNING state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_export_task(x_amz_target, request_options=request_options))

    def create_export_task(
        self, x_amz_target: XAmzTargetCreateExportTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an export task so that you can efficiently export data from a log group to an Amazon S3 bucket. When
        you perform a CreateExportTask operation, you must use credentials that have permission to write to the S3
        bucket that you specify as the destination. Exporting log data to S3 buckets that are encrypted by KMS is
        supported. Exporting log data to Amazon S3 buckets that have S3 Object Lock enabled with a retention period is
        also supported. Exporting to S3 buckets that are encrypted with AES-256 is supported. This is an asynchronous
        call. If all the required information is provided, this operation initiates an export task and responds with the
        ID of the task. After the task has started, you can use DescribeExportTasks to get the status of the export
        task. Each account can only have one active (RUNNING or PENDING) export task at a time. To cancel an export
        task, use CancelExportTask. You can export logs from multiple log groups or multiple time ranges to the same S3
        bucket. To separate log data for each export task, specify a prefix to be used as the Amazon S3 key prefix for
        all exported objects. We recommend that you don't regularly export to Amazon S3 as a way to continuously

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceAlreadyExistsException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_export_task(x_amz_target, request_options=request_options))

    def describe_export_tasks(
        self, x_amz_target: XAmzTargetDescribeExportTasksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the specified export tasks. You can list all your export tasks or filter the results based on task ID
        or task status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_export_tasks(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ExportTaskApiWithRawResponse:
        return self._with_raw_response


class AsyncExportTaskApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExportTaskApiWithRawResponse(client, server, auth)

    async def cancel_export_task(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchExportTaskApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified export task. The task must be in the PENDING or RUNNING state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_export_task(x_amz_target, request_options=request_options))

    async def create_export_task(
        self, x_amz_target: XAmzTargetCreateExportTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an export task so that you can efficiently export data from a log group to an Amazon S3 bucket. When
        you perform a CreateExportTask operation, you must use credentials that have permission to write to the S3
        bucket that you specify as the destination. Exporting log data to S3 buckets that are encrypted by KMS is
        supported. Exporting log data to Amazon S3 buckets that have S3 Object Lock enabled with a retention period is
        also supported. Exporting to S3 buckets that are encrypted with AES-256 is supported. This is an asynchronous
        call. If all the required information is provided, this operation initiates an export task and responds with the
        ID of the task. After the task has started, you can use DescribeExportTasks to get the status of the export
        task. Each account can only have one active (RUNNING or PENDING) export task at a time. To cancel an export
        task, use CancelExportTask. You can export logs from multiple log groups or multiple time ranges to the same S3
        bucket. To separate log data for each export task, specify a prefix to be used as the Amazon S3 key prefix for
        all exported objects. We recommend that you don't regularly export to Amazon S3 as a way to continuously

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceAlreadyExistsException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_export_task(x_amz_target, request_options=request_options))

    async def describe_export_tasks(
        self,
        x_amz_target: XAmzTargetDescribeExportTasksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the specified export tasks. You can list all your export tasks or filter the results based on task ID
        or task status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_export_tasks(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncExportTaskApiWithRawResponse:
        return self._with_raw_response


class ExportTaskApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_export_task(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchExportTaskApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelExportTaskErrorBody]:
        """Cancels the specified export task. The task must be in the PENDING or RUNNING state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelExportTask"),
            headers=[
                param[XAmzTargetAmazonCloudWatchExportTaskApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_export_task_error_mapper,
            request_options=request_options,
        )

    def create_export_task(
        self, x_amz_target: XAmzTargetCreateExportTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateExportTaskErrorBody]:
        """Creates an export task so that you can efficiently export data from a log group to an Amazon S3 bucket. When
        you perform a CreateExportTask operation, you must use credentials that have permission to write to the S3
        bucket that you specify as the destination. Exporting log data to S3 buckets that are encrypted by KMS is
        supported. Exporting log data to Amazon S3 buckets that have S3 Object Lock enabled with a retention period is
        also supported. Exporting to S3 buckets that are encrypted with AES-256 is supported. This is an asynchronous
        call. If all the required information is provided, this operation initiates an export task and responds with the
        ID of the task. After the task has started, you can use DescribeExportTasks to get the status of the export
        task. Each account can only have one active (RUNNING or PENDING) export task at a time. To cancel an export
        task, use CancelExportTask. You can export logs from multiple log groups or multiple time ranges to the same S3
        bucket. To separate log data for each export task, specify a prefix to be used as the Amazon S3 key prefix for
        all exported objects. We recommend that you don't regularly export to Amazon S3 as a way to continuously

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateExportTask"),
            headers=[
                param[XAmzTargetCreateExportTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_export_task_error_mapper,
            request_options=request_options,
        )

    def describe_export_tasks(
        self, x_amz_target: XAmzTargetDescribeExportTasksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeExportTasksErrorBody]:
        """Lists the specified export tasks. You can list all your export tasks or filter the results based on task ID
        or task status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeExportTasks"),
            headers=[
                param[XAmzTargetDescribeExportTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_export_tasks_error_mapper,
            request_options=request_options,
        )


class AsyncExportTaskApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_export_task(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchExportTaskApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelExportTaskErrorBody]:
        """Cancels the specified export task. The task must be in the PENDING or RUNNING state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelExportTask"),
            headers=[
                param[XAmzTargetAmazonCloudWatchExportTaskApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_export_task_error_mapper,
            request_options=request_options,
        )

    async def create_export_task(
        self, x_amz_target: XAmzTargetCreateExportTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateExportTaskErrorBody]:
        """Creates an export task so that you can efficiently export data from a log group to an Amazon S3 bucket. When
        you perform a CreateExportTask operation, you must use credentials that have permission to write to the S3
        bucket that you specify as the destination. Exporting log data to S3 buckets that are encrypted by KMS is
        supported. Exporting log data to Amazon S3 buckets that have S3 Object Lock enabled with a retention period is
        also supported. Exporting to S3 buckets that are encrypted with AES-256 is supported. This is an asynchronous
        call. If all the required information is provided, this operation initiates an export task and responds with the
        ID of the task. After the task has started, you can use DescribeExportTasks to get the status of the export
        task. Each account can only have one active (RUNNING or PENDING) export task at a time. To cancel an export
        task, use CancelExportTask. You can export logs from multiple log groups or multiple time ranges to the same S3
        bucket. To separate log data for each export task, specify a prefix to be used as the Amazon S3 key prefix for
        all exported objects. We recommend that you don't regularly export to Amazon S3 as a way to continuously

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateExportTask"),
            headers=[
                param[XAmzTargetCreateExportTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_export_task_error_mapper,
            request_options=request_options,
        )

    async def describe_export_tasks(
        self,
        x_amz_target: XAmzTargetDescribeExportTasksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeExportTasksErrorBody]:
        """Lists the specified export tasks. You can list all your export tasks or filter the results based on task ID
        or task status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeExportTasks"),
            headers=[
                param[XAmzTargetDescribeExportTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_export_tasks_error_mapper,
            request_options=request_options,
        )
