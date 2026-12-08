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
from ..errors.get_alarm_mute_rule_error import GetAlarmMuteRuleErrorBody, get_alarm_mute_rule_error_mapper
from ..errors.list_alarm_mute_rules_error import ListAlarmMuteRulesErrorBody, list_alarm_mute_rules_error_mapper
from ..errors.put_alarm_mute_rule_error import PutAlarmMuteRuleErrorBody, put_alarm_mute_rule_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_alarm_mute_rule_api import (
    XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr,
)
from ..models.enums.x_amz_target_get_alarm_mute_rule import XAmzTargetGetAlarmMuteRuleOrStr
from ..models.enums.x_amz_target_list_alarm_mute_rules import XAmzTargetListAlarmMuteRulesOrStr
from ..models.enums.x_amz_target_put_alarm_mute_rule import XAmzTargetPutAlarmMuteRuleOrStr
from ..server.server import Server


class AlarmMuteRule:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AlarmMuteRuleWithRawResponse(client, server, auth)

    def delete_alarm_mute_rule(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specific alarm mute rule. When you delete a mute rule, any alarms that are currently being muted by
        that rule are immediately unmuted. If those alarms are in an ALARM state, their configured actions will trigger.
        This operation is idempotent. If you delete a mute rule that does not exist, the operation succeeds without
        returning an error. Permissions To delete a mute rule, you need the cloudwatch:DeleteAlarmMuteRule permission on
        the alarm mute rule resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_alarm_mute_rule(x_amz_target, request_options=request_options))

    def get_alarm_mute_rule(
        self, x_amz_target: XAmzTargetGetAlarmMuteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details for a specific alarm mute rule. This operation returns complete information about the mute
        rule, including its configuration, status, targeted alarms, and metadata. The returned status indicates the
        current state of the mute rule: SCHEDULED: The mute rule is configured and will become active in the future
        ACTIVE: The mute rule is currently muting alarm actions EXPIRED: The mute rule has passed its expiration date
        and will no longer become active Permissions To retrieve details for a mute rule, you need the
        cloudwatch:GetAlarmMuteRule permission on the alarm mute rule resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_alarm_mute_rule(x_amz_target, request_options=request_options))

    def list_alarm_mute_rules(
        self, x_amz_target: XAmzTargetListAlarmMuteRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists alarm mute rules in your Amazon Web Services account and region. You can filter the results by alarm
        name to find all mute rules targeting a specific alarm, or by status to find rules that are scheduled, active,
        or expired. This operation supports pagination for accounts with many mute rules. Use the MaxRecords and
        NextToken parameters to retrieve results in multiple calls. Permissions To list mute rules, you need the
        cloudwatch:ListAlarmMuteRules permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_alarm_mute_rules(x_amz_target, request_options=request_options))

    def put_alarm_mute_rule(
        self, x_amz_target: XAmzTargetPutAlarmMuteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an alarm mute rule. Alarm mute rules automatically mute alarm actions during predefined
        time windows. When a mute rule is active, targeted alarms continue to evaluate metrics and transition between
        states, but their configured actions (such as Amazon SNS notifications or Auto Scaling actions) are muted. You
        can create mute rules with recurring schedules using cron expressions or one-time mute windows using at
        expressions. Each mute rule can target up to 100 specific alarms by name. If you specify a rule name that
        already exists, this operation updates the existing rule with the new configuration. Permissions To create or
        update a mute rule, you must have the cloudwatch:PutAlarmMuteRule permission on two types of resources: the
        alarm mute rule resource itself, and each alarm that the rule targets. For example, If you want to allow a user
        to create mute rules that target only specific alarms named "WebServerCPUAlarm" and "DatabaseConnectionAlarm",
        you would create an IAM policy with one statement granting cloudwatch:PutAlarmMuteRule on the alarm mute rule
        resource (arn:aws:cloudwatch:[REGION]:123456789012:alarm-mute-rule:*), and another statement granting cloudwatc

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_alarm_mute_rule(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AlarmMuteRuleWithRawResponse:
        return self._with_raw_response


class AsyncAlarmMuteRule:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAlarmMuteRuleWithRawResponse(client, server, auth)

    async def delete_alarm_mute_rule(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specific alarm mute rule. When you delete a mute rule, any alarms that are currently being muted by
        that rule are immediately unmuted. If those alarms are in an ALARM state, their configured actions will trigger.
        This operation is idempotent. If you delete a mute rule that does not exist, the operation succeeds without
        returning an error. Permissions To delete a mute rule, you need the cloudwatch:DeleteAlarmMuteRule permission on
        the alarm mute rule resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_alarm_mute_rule(x_amz_target, request_options=request_options)
        )

    async def get_alarm_mute_rule(
        self, x_amz_target: XAmzTargetGetAlarmMuteRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details for a specific alarm mute rule. This operation returns complete information about the mute
        rule, including its configuration, status, targeted alarms, and metadata. The returned status indicates the
        current state of the mute rule: SCHEDULED: The mute rule is configured and will become active in the future
        ACTIVE: The mute rule is currently muting alarm actions EXPIRED: The mute rule has passed its expiration date
        and will no longer become active Permissions To retrieve details for a mute rule, you need the
        cloudwatch:GetAlarmMuteRule permission on the alarm mute rule resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_alarm_mute_rule(x_amz_target, request_options=request_options))

    async def list_alarm_mute_rules(
        self,
        x_amz_target: XAmzTargetListAlarmMuteRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists alarm mute rules in your Amazon Web Services account and region. You can filter the results by alarm
        name to find all mute rules targeting a specific alarm, or by status to find rules that are scheduled, active,
        or expired. This operation supports pagination for accounts with many mute rules. Use the MaxRecords and
        NextToken parameters to retrieve results in multiple calls. Permissions To list mute rules, you need the
        cloudwatch:ListAlarmMuteRules permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_alarm_mute_rules(x_amz_target, request_options=request_options)
        )

    async def put_alarm_mute_rule(
        self, x_amz_target: XAmzTargetPutAlarmMuteRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an alarm mute rule. Alarm mute rules automatically mute alarm actions during predefined
        time windows. When a mute rule is active, targeted alarms continue to evaluate metrics and transition between
        states, but their configured actions (such as Amazon SNS notifications or Auto Scaling actions) are muted. You
        can create mute rules with recurring schedules using cron expressions or one-time mute windows using at
        expressions. Each mute rule can target up to 100 specific alarms by name. If you specify a rule name that
        already exists, this operation updates the existing rule with the new configuration. Permissions To create or
        update a mute rule, you must have the cloudwatch:PutAlarmMuteRule permission on two types of resources: the
        alarm mute rule resource itself, and each alarm that the rule targets. For example, If you want to allow a user
        to create mute rules that target only specific alarms named "WebServerCPUAlarm" and "DatabaseConnectionAlarm",
        you would create an IAM policy with one statement granting cloudwatch:PutAlarmMuteRule on the alarm mute rule
        resource (arn:aws:cloudwatch:[REGION]:123456789012:alarm-mute-rule:*), and another statement granting cloudwatc

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_alarm_mute_rule(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAlarmMuteRuleWithRawResponse:
        return self._with_raw_response


class AlarmMuteRuleWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_alarm_mute_rule(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a specific alarm mute rule. When you delete a mute rule, any alarms that are currently being muted by
        that rule are immediately unmuted. If those alarms are in an ALARM state, their configured actions will trigger.
        This operation is idempotent. If you delete a mute rule that does not exist, the operation succeeds without
        returning an error. Permissions To delete a mute rule, you need the cloudwatch:DeleteAlarmMuteRule permission on
        the alarm mute rule resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteAlarmMuteRule"),
            headers=[
                param[XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_alarm_mute_rule(
        self, x_amz_target: XAmzTargetGetAlarmMuteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAlarmMuteRuleErrorBody]:
        """Retrieves details for a specific alarm mute rule. This operation returns complete information about the mute
        rule, including its configuration, status, targeted alarms, and metadata. The returned status indicates the
        current state of the mute rule: SCHEDULED: The mute rule is configured and will become active in the future
        ACTIVE: The mute rule is currently muting alarm actions EXPIRED: The mute rule has passed its expiration date
        and will no longer become active Permissions To retrieve details for a mute rule, you need the
        cloudwatch:GetAlarmMuteRule permission on the alarm mute rule resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetAlarmMuteRule"),
            headers=[
                param[XAmzTargetGetAlarmMuteRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_alarm_mute_rule_error_mapper,
            request_options=request_options,
        )

    def list_alarm_mute_rules(
        self, x_amz_target: XAmzTargetListAlarmMuteRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAlarmMuteRulesErrorBody]:
        """Lists alarm mute rules in your Amazon Web Services account and region. You can filter the results by alarm
        name to find all mute rules targeting a specific alarm, or by status to find rules that are scheduled, active,
        or expired. This operation supports pagination for accounts with many mute rules. Use the MaxRecords and
        NextToken parameters to retrieve results in multiple calls. Permissions To list mute rules, you need the
        cloudwatch:ListAlarmMuteRules permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListAlarmMuteRules"),
            headers=[
                param[XAmzTargetListAlarmMuteRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_alarm_mute_rules_error_mapper,
            request_options=request_options,
        )

    def put_alarm_mute_rule(
        self, x_amz_target: XAmzTargetPutAlarmMuteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAlarmMuteRuleErrorBody]:
        """Creates or updates an alarm mute rule. Alarm mute rules automatically mute alarm actions during predefined
        time windows. When a mute rule is active, targeted alarms continue to evaluate metrics and transition between
        states, but their configured actions (such as Amazon SNS notifications or Auto Scaling actions) are muted. You
        can create mute rules with recurring schedules using cron expressions or one-time mute windows using at
        expressions. Each mute rule can target up to 100 specific alarms by name. If you specify a rule name that
        already exists, this operation updates the existing rule with the new configuration. Permissions To create or
        update a mute rule, you must have the cloudwatch:PutAlarmMuteRule permission on two types of resources: the
        alarm mute rule resource itself, and each alarm that the rule targets. For example, If you want to allow a user
        to create mute rules that target only specific alarms named "WebServerCPUAlarm" and "DatabaseConnectionAlarm",
        you would create an IAM policy with one statement granting cloudwatch:PutAlarmMuteRule on the alarm mute rule
        resource (arn:aws:cloudwatch:[REGION]:123456789012:alarm-mute-rule:*), and another statement granting cloudwatc

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutAlarmMuteRule"),
            headers=[
                param[XAmzTargetPutAlarmMuteRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_alarm_mute_rule_error_mapper,
            request_options=request_options,
        )


class AsyncAlarmMuteRuleWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_alarm_mute_rule(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a specific alarm mute rule. When you delete a mute rule, any alarms that are currently being muted by
        that rule are immediately unmuted. If those alarms are in an ALARM state, their configured actions will trigger.
        This operation is idempotent. If you delete a mute rule that does not exist, the operation succeeds without
        returning an error. Permissions To delete a mute rule, you need the cloudwatch:DeleteAlarmMuteRule permission on
        the alarm mute rule resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteAlarmMuteRule"),
            headers=[
                param[XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_alarm_mute_rule(
        self, x_amz_target: XAmzTargetGetAlarmMuteRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAlarmMuteRuleErrorBody]:
        """Retrieves details for a specific alarm mute rule. This operation returns complete information about the mute
        rule, including its configuration, status, targeted alarms, and metadata. The returned status indicates the
        current state of the mute rule: SCHEDULED: The mute rule is configured and will become active in the future
        ACTIVE: The mute rule is currently muting alarm actions EXPIRED: The mute rule has passed its expiration date
        and will no longer become active Permissions To retrieve details for a mute rule, you need the
        cloudwatch:GetAlarmMuteRule permission on the alarm mute rule resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetAlarmMuteRule"),
            headers=[
                param[XAmzTargetGetAlarmMuteRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_alarm_mute_rule_error_mapper,
            request_options=request_options,
        )

    async def list_alarm_mute_rules(
        self,
        x_amz_target: XAmzTargetListAlarmMuteRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAlarmMuteRulesErrorBody]:
        """Lists alarm mute rules in your Amazon Web Services account and region. You can filter the results by alarm
        name to find all mute rules targeting a specific alarm, or by status to find rules that are scheduled, active,
        or expired. This operation supports pagination for accounts with many mute rules. Use the MaxRecords and
        NextToken parameters to retrieve results in multiple calls. Permissions To list mute rules, you need the
        cloudwatch:ListAlarmMuteRules permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListAlarmMuteRules"),
            headers=[
                param[XAmzTargetListAlarmMuteRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_alarm_mute_rules_error_mapper,
            request_options=request_options,
        )

    async def put_alarm_mute_rule(
        self, x_amz_target: XAmzTargetPutAlarmMuteRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAlarmMuteRuleErrorBody]:
        """Creates or updates an alarm mute rule. Alarm mute rules automatically mute alarm actions during predefined
        time windows. When a mute rule is active, targeted alarms continue to evaluate metrics and transition between
        states, but their configured actions (such as Amazon SNS notifications or Auto Scaling actions) are muted. You
        can create mute rules with recurring schedules using cron expressions or one-time mute windows using at
        expressions. Each mute rule can target up to 100 specific alarms by name. If you specify a rule name that
        already exists, this operation updates the existing rule with the new configuration. Permissions To create or
        update a mute rule, you must have the cloudwatch:PutAlarmMuteRule permission on two types of resources: the
        alarm mute rule resource itself, and each alarm that the rule targets. For example, If you want to allow a user
        to create mute rules that target only specific alarms named "WebServerCPUAlarm" and "DatabaseConnectionAlarm",
        you would create an IAM policy with one statement granting cloudwatch:PutAlarmMuteRule on the alarm mute rule
        resource (arn:aws:cloudwatch:[REGION]:123456789012:alarm-mute-rule:*), and another statement granting cloudwatc

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutAlarmMuteRule"),
            headers=[
                param[XAmzTargetPutAlarmMuteRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_alarm_mute_rule_error_mapper,
            request_options=request_options,
        )
