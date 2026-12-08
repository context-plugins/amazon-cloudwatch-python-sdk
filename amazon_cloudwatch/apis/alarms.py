from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.delete_alarms_error import DeleteAlarmsErrorBody, delete_alarms_error_mapper
from ..errors.describe_alarms_error import DescribeAlarmsErrorBody, describe_alarms_error_mapper
from ..errors.put_metric_alarm_error import PutMetricAlarmErrorBody, put_metric_alarm_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_alarms_api import XAmzTargetAmazonCloudWatchAlarmsApiOrStr
from ..models.enums.x_amz_target_describe_alarms import XAmzTargetDescribeAlarmsOrStr
from ..models.enums.x_amz_target_describe_alarms_for_metric import XAmzTargetDescribeAlarmsForMetricOrStr
from ..models.enums.x_amz_target_put_metric_alarm import XAmzTargetPutMetricAlarmOrStr
from ..server.server import Server


class Alarms:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AlarmsWithRawResponse(client, server, auth)

    def delete_alarms(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAlarmsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified alarms. You can delete up to 100 alarms in one operation. However, this total can
        include no more than one composite alarm. For example, you could delete 99 metric alarms and one composite
        alarms with one operation, but you can't delete two composite alarms with one operation. Log alarms cannot be
        batch deleted. If you specify any incorrect alarm names, the alarms you specify with correct names are still
        deleted. Other syntax errors might result in no alarms being deleted. To confirm that alarms were deleted
        successfully, you can use the DescribeAlarms operation after using DeleteAlarms. It is possible to create a loop
        or cycle of composite alarms, where composite alarm A depends on composite alarm B, and composite alarm B also
        depends on composite alarm A. In this scenario, you can't delete any composite alarm that is part of the cycle
        because there is always still a composite alarm that depends on that alarm that you want to delete. To get out
        of such a situation, you must break the cycle by changing the rule of one of the composite alarms in the cycle
        to remove a dependency that creates the cycle. The simplest change to make to break a cycle is to change th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceConflict ResourceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_alarms(x_amz_target, request_options=request_options))

    def describe_alarms(
        self, x_amz_target: XAmzTargetDescribeAlarmsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the specified alarms. You can filter the results by specifying a prefix for the alarm name, the
        alarm state, or a prefix for any action. To use this operation and return information about composite alarms,
        you must be signed on with the cloudwatch:DescribeAlarms permission that is scoped to *. You can't return
        information about composite alarms if your cloudwatch:DescribeAlarms permission has a narrower scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_alarms(x_amz_target, request_options=request_options))

    def describe_alarms_for_metric(
        self,
        x_amz_target: XAmzTargetDescribeAlarmsForMetricOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the alarms for the specified metric. To filter the results, specify a statistic, period, or unit.
        This operation retrieves only standard alarms that are based on the specified metric. It does not return alarms
        based on math expressions that use the specified metric, or composite alarms that use the specified metric.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_alarms_for_metric(x_amz_target, request_options=request_options))

    def put_metric_alarm(
        self, x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly
        detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights
        query for an alarm, see Create alarms on Metrics Insights queries. Alarms based on anomaly detection models
        cannot have Auto Scaling actions. When this operation creates an alarm, the alarm state is immediately set to
        INSUFFICIENT_DATA. For PromQL alarms, the alarm state is instead immediately set to OK. The alarm is then
        evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When
        you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous
        configuration of the alarm. If you are an IAM user, you must have Amazon EC2 permissions for some alarm
        operations: The iam:CreateServiceLinkedRole permission for all alarms with EC2 actions The
        iam:CreateServiceLinkedRole permissions to create an alarm with Systems Manager OpsItem or response plan
        actions. The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using
        the PutMetricAlarm API, Clou

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_metric_alarm(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AlarmsWithRawResponse:
        return self._with_raw_response


class AsyncAlarms:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAlarmsWithRawResponse(client, server, auth)

    async def delete_alarms(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAlarmsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified alarms. You can delete up to 100 alarms in one operation. However, this total can
        include no more than one composite alarm. For example, you could delete 99 metric alarms and one composite
        alarms with one operation, but you can't delete two composite alarms with one operation. Log alarms cannot be
        batch deleted. If you specify any incorrect alarm names, the alarms you specify with correct names are still
        deleted. Other syntax errors might result in no alarms being deleted. To confirm that alarms were deleted
        successfully, you can use the DescribeAlarms operation after using DeleteAlarms. It is possible to create a loop
        or cycle of composite alarms, where composite alarm A depends on composite alarm B, and composite alarm B also
        depends on composite alarm A. In this scenario, you can't delete any composite alarm that is part of the cycle
        because there is always still a composite alarm that depends on that alarm that you want to delete. To get out
        of such a situation, you must break the cycle by changing the rule of one of the composite alarms in the cycle
        to remove a dependency that creates the cycle. The simplest change to make to break a cycle is to change th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceConflict ResourceNotFound ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_alarms(x_amz_target, request_options=request_options))

    async def describe_alarms(
        self, x_amz_target: XAmzTargetDescribeAlarmsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the specified alarms. You can filter the results by specifying a prefix for the alarm name, the
        alarm state, or a prefix for any action. To use this operation and return information about composite alarms,
        you must be signed on with the cloudwatch:DescribeAlarms permission that is scoped to *. You can't return
        information about composite alarms if your cloudwatch:DescribeAlarms permission has a narrower scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_alarms(x_amz_target, request_options=request_options))

    async def describe_alarms_for_metric(
        self,
        x_amz_target: XAmzTargetDescribeAlarmsForMetricOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the alarms for the specified metric. To filter the results, specify a statistic, period, or unit.
        This operation retrieves only standard alarms that are based on the specified metric. It does not return alarms
        based on math expressions that use the specified metric, or composite alarms that use the specified metric.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_alarms_for_metric(x_amz_target, request_options=request_options)
        )

    async def put_metric_alarm(
        self, x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly
        detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights
        query for an alarm, see Create alarms on Metrics Insights queries. Alarms based on anomaly detection models
        cannot have Auto Scaling actions. When this operation creates an alarm, the alarm state is immediately set to
        INSUFFICIENT_DATA. For PromQL alarms, the alarm state is instead immediately set to OK. The alarm is then
        evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When
        you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous
        configuration of the alarm. If you are an IAM user, you must have Amazon EC2 permissions for some alarm
        operations: The iam:CreateServiceLinkedRole permission for all alarms with EC2 actions The
        iam:CreateServiceLinkedRole permissions to create an alarm with Systems Manager OpsItem or response plan
        actions. The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using
        the PutMetricAlarm API, Clou

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_metric_alarm(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAlarmsWithRawResponse:
        return self._with_raw_response


class AlarmsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_alarms(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAlarmsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAlarmsErrorBody]:
        """Deletes the specified alarms. You can delete up to 100 alarms in one operation. However, this total can
        include no more than one composite alarm. For example, you could delete 99 metric alarms and one composite
        alarms with one operation, but you can't delete two composite alarms with one operation. Log alarms cannot be
        batch deleted. If you specify any incorrect alarm names, the alarms you specify with correct names are still
        deleted. Other syntax errors might result in no alarms being deleted. To confirm that alarms were deleted
        successfully, you can use the DescribeAlarms operation after using DeleteAlarms. It is possible to create a loop
        or cycle of composite alarms, where composite alarm A depends on composite alarm B, and composite alarm B also
        depends on composite alarm A. In this scenario, you can't delete any composite alarm that is part of the cycle
        because there is always still a composite alarm that depends on that alarm that you want to delete. To get out
        of such a situation, you must break the cycle by changing the rule of one of the composite alarms in the cycle
        to remove a dependency that creates the cycle. The simplest change to make to break a cycle is to change th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteAlarms"),
            headers=[
                param[XAmzTargetAmazonCloudWatchAlarmsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_alarms_error_mapper,
            request_options=request_options,
        )

    def describe_alarms(
        self, x_amz_target: XAmzTargetDescribeAlarmsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeAlarmsErrorBody]:
        """Retrieves the specified alarms. You can filter the results by specifying a prefix for the alarm name, the
        alarm state, or a prefix for any action. To use this operation and return information about composite alarms,
        you must be signed on with the cloudwatch:DescribeAlarms permission that is scoped to *. You can't return
        information about composite alarms if your cloudwatch:DescribeAlarms permission has a narrower scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeAlarms"),
            headers=[
                param[XAmzTargetDescribeAlarmsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_alarms_error_mapper,
            request_options=request_options,
        )

    def describe_alarms_for_metric(
        self,
        x_amz_target: XAmzTargetDescribeAlarmsForMetricOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Retrieves the alarms for the specified metric. To filter the results, specify a statistic, period, or unit.
        This operation retrieves only standard alarms that are based on the specified metric. It does not return alarms
        based on math expressions that use the specified metric, or composite alarms that use the specified metric.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeAlarmsForMetric"),
            headers=[
                param[XAmzTargetDescribeAlarmsForMetricOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def put_metric_alarm(
        self, x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricAlarmErrorBody]:
        """Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly
        detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights
        query for an alarm, see Create alarms on Metrics Insights queries. Alarms based on anomaly detection models
        cannot have Auto Scaling actions. When this operation creates an alarm, the alarm state is immediately set to
        INSUFFICIENT_DATA. For PromQL alarms, the alarm state is instead immediately set to OK. The alarm is then
        evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When
        you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous
        configuration of the alarm. If you are an IAM user, you must have Amazon EC2 permissions for some alarm
        operations: The iam:CreateServiceLinkedRole permission for all alarms with EC2 actions The
        iam:CreateServiceLinkedRole permissions to create an alarm with Systems Manager OpsItem or response plan
        actions. The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using
        the PutMetricAlarm API, Clou

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutMetricAlarm"),
            headers=[
                param[XAmzTargetPutMetricAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_metric_alarm_error_mapper,
            request_options=request_options,
        )


class AsyncAlarmsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_alarms(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAlarmsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAlarmsErrorBody]:
        """Deletes the specified alarms. You can delete up to 100 alarms in one operation. However, this total can
        include no more than one composite alarm. For example, you could delete 99 metric alarms and one composite
        alarms with one operation, but you can't delete two composite alarms with one operation. Log alarms cannot be
        batch deleted. If you specify any incorrect alarm names, the alarms you specify with correct names are still
        deleted. Other syntax errors might result in no alarms being deleted. To confirm that alarms were deleted
        successfully, you can use the DescribeAlarms operation after using DeleteAlarms. It is possible to create a loop
        or cycle of composite alarms, where composite alarm A depends on composite alarm B, and composite alarm B also
        depends on composite alarm A. In this scenario, you can't delete any composite alarm that is part of the cycle
        because there is always still a composite alarm that depends on that alarm that you want to delete. To get out
        of such a situation, you must break the cycle by changing the rule of one of the composite alarms in the cycle
        to remove a dependency that creates the cycle. The simplest change to make to break a cycle is to change th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteAlarms"),
            headers=[
                param[XAmzTargetAmazonCloudWatchAlarmsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_alarms_error_mapper,
            request_options=request_options,
        )

    async def describe_alarms(
        self, x_amz_target: XAmzTargetDescribeAlarmsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeAlarmsErrorBody]:
        """Retrieves the specified alarms. You can filter the results by specifying a prefix for the alarm name, the
        alarm state, or a prefix for any action. To use this operation and return information about composite alarms,
        you must be signed on with the cloudwatch:DescribeAlarms permission that is scoped to *. You can't return
        information about composite alarms if your cloudwatch:DescribeAlarms permission has a narrower scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeAlarms"),
            headers=[
                param[XAmzTargetDescribeAlarmsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_alarms_error_mapper,
            request_options=request_options,
        )

    async def describe_alarms_for_metric(
        self,
        x_amz_target: XAmzTargetDescribeAlarmsForMetricOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Retrieves the alarms for the specified metric. To filter the results, specify a statistic, period, or unit.
        This operation retrieves only standard alarms that are based on the specified metric. It does not return alarms
        based on math expressions that use the specified metric, or composite alarms that use the specified metric.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeAlarmsForMetric"),
            headers=[
                param[XAmzTargetDescribeAlarmsForMetricOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def put_metric_alarm(
        self, x_amz_target: XAmzTargetPutMetricAlarmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutMetricAlarmErrorBody]:
        """Creates or updates an alarm and associates it with the specified metric, metric math expression, anomaly
        detection model, Metrics Insights query, or PromQL query. For more information about using a Metrics Insights
        query for an alarm, see Create alarms on Metrics Insights queries. Alarms based on anomaly detection models
        cannot have Auto Scaling actions. When this operation creates an alarm, the alarm state is immediately set to
        INSUFFICIENT_DATA. For PromQL alarms, the alarm state is instead immediately set to OK. The alarm is then
        evaluated and its state is set appropriately. Any actions associated with the new state are then executed. When
        you update an existing alarm, its state is left unchanged, but the update completely overwrites the previous
        configuration of the alarm. If you are an IAM user, you must have Amazon EC2 permissions for some alarm
        operations: The iam:CreateServiceLinkedRole permission for all alarms with EC2 actions The
        iam:CreateServiceLinkedRole permissions to create an alarm with Systems Manager OpsItem or response plan
        actions. The first time you create an alarm in the Amazon Web Services Management Console, the CLI, or by using
        the PutMetricAlarm API, Clou

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutMetricAlarm"),
            headers=[
                param[XAmzTargetPutMetricAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_metric_alarm_error_mapper,
            request_options=request_options,
        )
