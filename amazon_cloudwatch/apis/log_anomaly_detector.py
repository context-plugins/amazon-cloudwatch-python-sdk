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
from ..errors.create_log_anomaly_detector_error import (
    CreateLogAnomalyDetectorErrorBody,
    create_log_anomaly_detector_error_mapper,
)
from ..errors.delete_log_anomaly_detector_error import (
    DeleteLogAnomalyDetectorErrorBody,
    delete_log_anomaly_detector_error_mapper,
)
from ..errors.get_log_anomaly_detector_error import (
    GetLogAnomalyDetectorErrorBody,
    get_log_anomaly_detector_error_mapper,
)
from ..errors.list_log_anomaly_detectors_error import (
    ListLogAnomalyDetectorsErrorBody,
    list_log_anomaly_detectors_error_mapper,
)
from ..errors.update_log_anomaly_detector_error import (
    UpdateLogAnomalyDetectorErrorBody,
    update_log_anomaly_detector_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cloud_watch_log_anomaly_detector_api import (
    XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr,
)
from ..models.enums.x_amz_target_delete_log_anomaly_detector import XAmzTargetDeleteLogAnomalyDetectorOrStr
from ..models.enums.x_amz_target_get_log_anomaly_detector import XAmzTargetGetLogAnomalyDetectorOrStr
from ..models.enums.x_amz_target_list_log_anomaly_detectors import XAmzTargetListLogAnomalyDetectorsOrStr
from ..models.enums.x_amz_target_update_log_anomaly_detector import XAmzTargetUpdateLogAnomalyDetectorOrStr
from ..server.server import Server


class LogAnomalyDetector:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LogAnomalyDetectorWithRawResponse(client, server, auth)

    def create_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an anomaly detector that regularly scans one or more log groups and look for patterns and anomalies
        in the logs. An anomaly detector can help surface issues by automatically discovering anomalies in your log
        event traffic. An anomaly detector uses machine learning algorithms to scan log events and find patterns. A
        pattern is a shared text structure that recurs among your log fields. Patterns provide a useful tool for
        analyzing large sets of logs because a large number of log events can often be compressed into a few patterns.
        The anomaly detector uses pattern recognition to find anomalies, which are unusual log events. It uses the
        evaluationFrequency to compare current log events and patterns with trained baselines. Fields within a pattern
        are called tokens. Fields that vary within a pattern, such as a request ID or timestamp, are referred to as
        dynamic tokens and represented by . The following is an example of a pattern: [INFO] Request time: ms This
        pattern represents log events like [INFO] Request time: 327 ms and other similar log events that differ only by
        the number, in this csse 327. When the pattern is displayed, the different numbers are replaced by Any parts of
        log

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
            self._with_raw_response.create_log_anomaly_detector(x_amz_target, request_options=request_options)
        )

    def delete_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetDeleteLogAnomalyDetectorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified CloudWatch Logs anomaly detector.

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
            self._with_raw_response.delete_log_anomaly_detector(x_amz_target, request_options=request_options)
        )

    def get_log_anomaly_detector(
        self, x_amz_target: XAmzTargetGetLogAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about the log anomaly detector that you specify. The KMS key ARN detected is valid.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_log_anomaly_detector(x_amz_target, request_options=request_options))

    def list_log_anomaly_detectors(
        self,
        x_amz_target: XAmzTargetListLogAnomalyDetectorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of the log anomaly detectors in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_log_anomaly_detectors(x_amz_target, request_options=request_options))

    def update_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetUpdateLogAnomalyDetectorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing log anomaly detector.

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
            self._with_raw_response.update_log_anomaly_detector(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LogAnomalyDetectorWithRawResponse:
        return self._with_raw_response


class AsyncLogAnomalyDetector:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLogAnomalyDetectorWithRawResponse(client, server, auth)

    async def create_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an anomaly detector that regularly scans one or more log groups and look for patterns and anomalies
        in the logs. An anomaly detector can help surface issues by automatically discovering anomalies in your log
        event traffic. An anomaly detector uses machine learning algorithms to scan log events and find patterns. A
        pattern is a shared text structure that recurs among your log fields. Patterns provide a useful tool for
        analyzing large sets of logs because a large number of log events can often be compressed into a few patterns.
        The anomaly detector uses pattern recognition to find anomalies, which are unusual log events. It uses the
        evaluationFrequency to compare current log events and patterns with trained baselines. Fields within a pattern
        are called tokens. Fields that vary within a pattern, such as a request ID or timestamp, are referred to as
        dynamic tokens and represented by . The following is an example of a pattern: [INFO] Request time: ms This
        pattern represents log events like [INFO] Request time: 327 ms and other similar log events that differ only by
        the number, in this csse 327. When the pattern is displayed, the different numbers are replaced by Any parts of
        log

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
            await self._with_raw_response.create_log_anomaly_detector(x_amz_target, request_options=request_options)
        )

    async def delete_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetDeleteLogAnomalyDetectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified CloudWatch Logs anomaly detector.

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
            await self._with_raw_response.delete_log_anomaly_detector(x_amz_target, request_options=request_options)
        )

    async def get_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetGetLogAnomalyDetectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the log anomaly detector that you specify. The KMS key ARN detected is valid.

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
            await self._with_raw_response.get_log_anomaly_detector(x_amz_target, request_options=request_options)
        )

    async def list_log_anomaly_detectors(
        self,
        x_amz_target: XAmzTargetListLogAnomalyDetectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of the log anomaly detectors in the account.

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
            await self._with_raw_response.list_log_anomaly_detectors(x_amz_target, request_options=request_options)
        )

    async def update_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetUpdateLogAnomalyDetectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing log anomaly detector.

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
            await self._with_raw_response.update_log_anomaly_detector(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLogAnomalyDetectorWithRawResponse:
        return self._with_raw_response


class LogAnomalyDetectorWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLogAnomalyDetectorErrorBody]:
        """Creates an anomaly detector that regularly scans one or more log groups and look for patterns and anomalies
        in the logs. An anomaly detector can help surface issues by automatically discovering anomalies in your log
        event traffic. An anomaly detector uses machine learning algorithms to scan log events and find patterns. A
        pattern is a shared text structure that recurs among your log fields. Patterns provide a useful tool for
        analyzing large sets of logs because a large number of log events can often be compressed into a few patterns.
        The anomaly detector uses pattern recognition to find anomalies, which are unusual log events. It uses the
        evaluationFrequency to compare current log events and patterns with trained baselines. Fields within a pattern
        are called tokens. Fields that vary within a pattern, such as a request ID or timestamp, are referred to as
        dynamic tokens and represented by . The following is an example of a pattern: [INFO] Request time: ms This
        pattern represents log events like [INFO] Request time: 327 ms and other similar log events that differ only by
        the number, in this csse 327. When the pattern is displayed, the different numbers are replaced by Any parts of
        log

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLogAnomalyDetector"),
            headers=[
                param[XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_log_anomaly_detector_error_mapper,
            request_options=request_options,
        )

    def delete_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetDeleteLogAnomalyDetectorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLogAnomalyDetectorErrorBody]:
        """Deletes the specified CloudWatch Logs anomaly detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLogAnomalyDetector"),
            headers=[
                param[XAmzTargetDeleteLogAnomalyDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_log_anomaly_detector_error_mapper,
            request_options=request_options,
        )

    def get_log_anomaly_detector(
        self, x_amz_target: XAmzTargetGetLogAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLogAnomalyDetectorErrorBody]:
        """Retrieves information about the log anomaly detector that you specify. The KMS key ARN detected is valid.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogAnomalyDetector"),
            headers=[
                param[XAmzTargetGetLogAnomalyDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_log_anomaly_detector_error_mapper,
            request_options=request_options,
        )

    def list_log_anomaly_detectors(
        self,
        x_amz_target: XAmzTargetListLogAnomalyDetectorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLogAnomalyDetectorsErrorBody]:
        """Retrieves a list of the log anomaly detectors in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLogAnomalyDetectors"),
            headers=[
                param[XAmzTargetListLogAnomalyDetectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_log_anomaly_detectors_error_mapper,
            request_options=request_options,
        )

    def update_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetUpdateLogAnomalyDetectorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLogAnomalyDetectorErrorBody]:
        """Updates an existing log anomaly detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLogAnomalyDetector"),
            headers=[
                param[XAmzTargetUpdateLogAnomalyDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_log_anomaly_detector_error_mapper,
            request_options=request_options,
        )


class AsyncLogAnomalyDetectorWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLogAnomalyDetectorErrorBody]:
        """Creates an anomaly detector that regularly scans one or more log groups and look for patterns and anomalies
        in the logs. An anomaly detector can help surface issues by automatically discovering anomalies in your log
        event traffic. An anomaly detector uses machine learning algorithms to scan log events and find patterns. A
        pattern is a shared text structure that recurs among your log fields. Patterns provide a useful tool for
        analyzing large sets of logs because a large number of log events can often be compressed into a few patterns.
        The anomaly detector uses pattern recognition to find anomalies, which are unusual log events. It uses the
        evaluationFrequency to compare current log events and patterns with trained baselines. Fields within a pattern
        are called tokens. Fields that vary within a pattern, such as a request ID or timestamp, are referred to as
        dynamic tokens and represented by . The following is an example of a pattern: [INFO] Request time: ms This
        pattern represents log events like [INFO] Request time: 327 ms and other similar log events that differ only by
        the number, in this csse 327. When the pattern is displayed, the different numbers are replaced by Any parts of
        log

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLogAnomalyDetector"),
            headers=[
                param[XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_log_anomaly_detector_error_mapper,
            request_options=request_options,
        )

    async def delete_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetDeleteLogAnomalyDetectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLogAnomalyDetectorErrorBody]:
        """Deletes the specified CloudWatch Logs anomaly detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLogAnomalyDetector"),
            headers=[
                param[XAmzTargetDeleteLogAnomalyDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_log_anomaly_detector_error_mapper,
            request_options=request_options,
        )

    async def get_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetGetLogAnomalyDetectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLogAnomalyDetectorErrorBody]:
        """Retrieves information about the log anomaly detector that you specify. The KMS key ARN detected is valid.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLogAnomalyDetector"),
            headers=[
                param[XAmzTargetGetLogAnomalyDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_log_anomaly_detector_error_mapper,
            request_options=request_options,
        )

    async def list_log_anomaly_detectors(
        self,
        x_amz_target: XAmzTargetListLogAnomalyDetectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLogAnomalyDetectorsErrorBody]:
        """Retrieves a list of the log anomaly detectors in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLogAnomalyDetectors"),
            headers=[
                param[XAmzTargetListLogAnomalyDetectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_log_anomaly_detectors_error_mapper,
            request_options=request_options,
        )

    async def update_log_anomaly_detector(
        self,
        x_amz_target: XAmzTargetUpdateLogAnomalyDetectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLogAnomalyDetectorErrorBody]:
        """Updates an existing log anomaly detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLogAnomalyDetector"),
            headers=[
                param[XAmzTargetUpdateLogAnomalyDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_log_anomaly_detector_error_mapper,
            request_options=request_options,
        )
