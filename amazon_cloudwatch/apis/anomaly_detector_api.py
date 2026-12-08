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
from ..errors.delete_anomaly_detector_error import DeleteAnomalyDetectorErrorBody, delete_anomaly_detector_error_mapper
from ..errors.describe_anomaly_detectors_error import (
    DescribeAnomalyDetectorsErrorBody,
    describe_anomaly_detectors_error_mapper,
)
from ..errors.put_anomaly_detector_error import PutAnomalyDetectorErrorBody, put_anomaly_detector_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_anomaly_detector_api import (
    XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr,
)
from ..models.enums.x_amz_target_describe_anomaly_detectors import XAmzTargetDescribeAnomalyDetectorsOrStr
from ..models.enums.x_amz_target_put_anomaly_detector import XAmzTargetPutAnomalyDetectorOrStr
from ..server.server import Server


class AnomalyDetectorApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnomalyDetectorApiWithRawResponse(client, server, auth)

    def delete_anomaly_detector(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified anomaly detection model from your account. For more information about how to delete an
        anomaly detection model, see Deleting an anomaly detection model in the CloudWatch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterCombinationException; InvalidParameterValueException;
                MissingRequiredParameterException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_anomaly_detector(x_amz_target, request_options=request_options))

    def describe_anomaly_detectors(
        self,
        x_amz_target: XAmzTargetDescribeAnomalyDetectorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the anomaly detection models that you have created in your account. For single metric anomaly
        detectors, you can list all of the models in your account or filter the results to only the models that are
        related to a certain namespace, metric name, or metric dimension. For metric math anomaly detectors, you can
        list them by adding METRIC_MATH to the AnomalyDetectorTypes array. This will return all metric math anomaly
        detectors in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidNextToken; InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_anomaly_detectors(x_amz_target, request_options=request_options))

    def put_anomaly_detector(
        self, x_amz_target: XAmzTargetPutAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an anomaly detection model for a CloudWatch metric. You can use the model to display a band of
        expected normal values when the metric is graphed. If you have enabled unified cross-account observability, and
        this account is a monitoring account, the metric can be in the same account or a source account. You can specify
        the account ID in the object you specify in the SingleMetricAnomalyDetector parameter. For more information, see
        CloudWatch Anomaly Detection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterCombinationException; InvalidParameterValueException;
                LimitExceededException; MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_anomaly_detector(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AnomalyDetectorApiWithRawResponse:
        return self._with_raw_response


class AsyncAnomalyDetectorApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnomalyDetectorApiWithRawResponse(client, server, auth)

    async def delete_anomaly_detector(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified anomaly detection model from your account. For more information about how to delete an
        anomaly detection model, see Deleting an anomaly detection model in the CloudWatch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterCombinationException; InvalidParameterValueException;
                MissingRequiredParameterException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_anomaly_detector(x_amz_target, request_options=request_options)
        )

    async def describe_anomaly_detectors(
        self,
        x_amz_target: XAmzTargetDescribeAnomalyDetectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the anomaly detection models that you have created in your account. For single metric anomaly
        detectors, you can list all of the models in your account or filter the results to only the models that are
        related to a certain namespace, metric name, or metric dimension. For metric math anomaly detectors, you can
        list them by adding METRIC_MATH to the AnomalyDetectorTypes array. This will return all metric math anomaly
        detectors in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidNextToken; InvalidParameterCombinationException;
                InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_anomaly_detectors(x_amz_target, request_options=request_options)
        )

    async def put_anomaly_detector(
        self,
        x_amz_target: XAmzTargetPutAnomalyDetectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an anomaly detection model for a CloudWatch metric. You can use the model to display a band of
        expected normal values when the metric is graphed. If you have enabled unified cross-account observability, and
        this account is a monitoring account, the metric can be in the same account or a source account. You can specify
        the account ID in the object you specify in the SingleMetricAnomalyDetector parameter. For more information, see
        CloudWatch Anomaly Detection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterCombinationException; InvalidParameterValueException;
                LimitExceededException; MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_anomaly_detector(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAnomalyDetectorApiWithRawResponse:
        return self._with_raw_response


class AnomalyDetectorApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_anomaly_detector(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAnomalyDetectorErrorBody]:
        """Deletes the specified anomaly detection model from your account. For more information about how to delete an
        anomaly detection model, see Deleting an anomaly detection model in the CloudWatch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteAnomalyDetector"),
            headers=[
                param[XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_anomaly_detector_error_mapper,
            request_options=request_options,
        )

    def describe_anomaly_detectors(
        self,
        x_amz_target: XAmzTargetDescribeAnomalyDetectorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAnomalyDetectorsErrorBody]:
        """Lists the anomaly detection models that you have created in your account. For single metric anomaly
        detectors, you can list all of the models in your account or filter the results to only the models that are
        related to a certain namespace, metric name, or metric dimension. For metric math anomaly detectors, you can
        list them by adding METRIC_MATH to the AnomalyDetectorTypes array. This will return all metric math anomaly
        detectors in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeAnomalyDetectors"),
            headers=[
                param[XAmzTargetDescribeAnomalyDetectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_anomaly_detectors_error_mapper,
            request_options=request_options,
        )

    def put_anomaly_detector(
        self, x_amz_target: XAmzTargetPutAnomalyDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAnomalyDetectorErrorBody]:
        """Creates an anomaly detection model for a CloudWatch metric. You can use the model to display a band of
        expected normal values when the metric is graphed. If you have enabled unified cross-account observability, and
        this account is a monitoring account, the metric can be in the same account or a source account. You can specify
        the account ID in the object you specify in the SingleMetricAnomalyDetector parameter. For more information, see
        CloudWatch Anomaly Detection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutAnomalyDetector"),
            headers=[
                param[XAmzTargetPutAnomalyDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_anomaly_detector_error_mapper,
            request_options=request_options,
        )


class AsyncAnomalyDetectorApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_anomaly_detector(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAnomalyDetectorErrorBody]:
        """Deletes the specified anomaly detection model from your account. For more information about how to delete an
        anomaly detection model, see Deleting an anomaly detection model in the CloudWatch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteAnomalyDetector"),
            headers=[
                param[XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_anomaly_detector_error_mapper,
            request_options=request_options,
        )

    async def describe_anomaly_detectors(
        self,
        x_amz_target: XAmzTargetDescribeAnomalyDetectorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAnomalyDetectorsErrorBody]:
        """Lists the anomaly detection models that you have created in your account. For single metric anomaly
        detectors, you can list all of the models in your account or filter the results to only the models that are
        related to a certain namespace, metric name, or metric dimension. For metric math anomaly detectors, you can
        list them by adding METRIC_MATH to the AnomalyDetectorTypes array. This will return all metric math anomaly
        detectors in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeAnomalyDetectors"),
            headers=[
                param[XAmzTargetDescribeAnomalyDetectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_anomaly_detectors_error_mapper,
            request_options=request_options,
        )

    async def put_anomaly_detector(
        self,
        x_amz_target: XAmzTargetPutAnomalyDetectorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutAnomalyDetectorErrorBody]:
        """Creates an anomaly detection model for a CloudWatch metric. You can use the model to display a band of
        expected normal values when the metric is graphed. If you have enabled unified cross-account observability, and
        this account is a monitoring account, the metric can be in the same account or a source account. You can specify
        the account ID in the object you specify in the SingleMetricAnomalyDetector parameter. For more information, see
        CloudWatch Anomaly Detection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutAnomalyDetector"),
            headers=[
                param[XAmzTargetPutAnomalyDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_anomaly_detector_error_mapper,
            request_options=request_options,
        )
