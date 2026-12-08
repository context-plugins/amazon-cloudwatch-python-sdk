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
from ..errors.delete_insight_rules_error import DeleteInsightRulesErrorBody, delete_insight_rules_error_mapper
from ..errors.describe_insight_rules_error import DescribeInsightRulesErrorBody, describe_insight_rules_error_mapper
from ..errors.disable_insight_rules_error import DisableInsightRulesErrorBody, disable_insight_rules_error_mapper
from ..errors.enable_insight_rules_error import EnableInsightRulesErrorBody, enable_insight_rules_error_mapper
from ..errors.put_insight_rule_error import PutInsightRuleErrorBody, put_insight_rule_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_insight_rule_api import (
    XAmzTargetAmazonCloudWatchInsightRuleApiOrStr,
)
from ..models.enums.x_amz_target_describe_insight_rules import XAmzTargetDescribeInsightRulesOrStr
from ..models.enums.x_amz_target_disable_insight_rules import XAmzTargetDisableInsightRulesOrStr
from ..models.enums.x_amz_target_enable_insight_rules import XAmzTargetEnableInsightRulesOrStr
from ..models.enums.x_amz_target_put_insight_rule import XAmzTargetPutInsightRuleOrStr
from ..server.server import Server


class InsightRuleApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InsightRuleApiWithRawResponse(client, server, auth)

    def delete_insight_rules(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchInsightRuleApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes the specified Contributor Insights rules. If you create a rule, delete it, and then
        re-create it with the same name, historical data from the first time the rule was created might not be
        available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_insight_rules(x_amz_target, request_options=request_options))

    def describe_insight_rules(
        self, x_amz_target: XAmzTargetDescribeInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all the Contributor Insights rules in your account. For more information about Contributor
        Insights, see Using Contributor Insights to Analyze High-Cardinality Data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_insight_rules(x_amz_target, request_options=request_options))

    def disable_insight_rules(
        self, x_amz_target: XAmzTargetDisableInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disables the specified Contributor Insights rules. When rules are disabled, they do not analyze log groups
        and do not incur costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_insight_rules(x_amz_target, request_options=request_options))

    def enable_insight_rules(
        self, x_amz_target: XAmzTargetEnableInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables the specified Contributor Insights rules. When rules are enabled, they immediately begin analyzing
        log data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; LimitExceededException; MissingRequiredParameterException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_insight_rules(x_amz_target, request_options=request_options))

    def put_insight_rule(
        self, x_amz_target: XAmzTargetPutInsightRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a Contributor Insights rule. Rules evaluate log events in a CloudWatch Logs log group, enabling you
        to find contributor data for the log events in that log group. For more information, see Using Contributor
        Insights to Analyze High-Cardinality Data. If you create a rule, delete it, and then re-create it with the same
        name, historical data from the first time the rule was created might not be available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; LimitExceededException; MissingRequiredParameterException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_insight_rule(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> InsightRuleApiWithRawResponse:
        return self._with_raw_response


class AsyncInsightRuleApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInsightRuleApiWithRawResponse(client, server, auth)

    async def delete_insight_rules(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchInsightRuleApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes the specified Contributor Insights rules. If you create a rule, delete it, and then
        re-create it with the same name, historical data from the first time the rule was created might not be
        available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_insight_rules(x_amz_target, request_options=request_options))

    async def describe_insight_rules(
        self,
        x_amz_target: XAmzTargetDescribeInsightRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all the Contributor Insights rules in your account. For more information about Contributor
        Insights, see Using Contributor Insights to Analyze High-Cardinality Data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_insight_rules(x_amz_target, request_options=request_options)
        )

    async def disable_insight_rules(
        self,
        x_amz_target: XAmzTargetDisableInsightRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the specified Contributor Insights rules. When rules are disabled, they do not analyze log groups
        and do not incur costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; MissingRequiredParameterException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_insight_rules(x_amz_target, request_options=request_options)
        )

    async def enable_insight_rules(
        self,
        x_amz_target: XAmzTargetEnableInsightRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the specified Contributor Insights rules. When rules are enabled, they immediately begin analyzing
        log data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; LimitExceededException; MissingRequiredParameterException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_insight_rules(x_amz_target, request_options=request_options))

    async def put_insight_rule(
        self, x_amz_target: XAmzTargetPutInsightRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a Contributor Insights rule. Rules evaluate log events in a CloudWatch Logs log group, enabling you
        to find contributor data for the log events in that log group. For more information, see Using Contributor
        Insights to Analyze High-Cardinality Data. If you create a rule, delete it, and then re-create it with the same
        name, historical data from the first time the rule was created might not be available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; LimitExceededException; MissingRequiredParameterException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_insight_rule(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInsightRuleApiWithRawResponse:
        return self._with_raw_response


class InsightRuleApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_insight_rules(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchInsightRuleApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInsightRulesErrorBody]:
        """Permanently deletes the specified Contributor Insights rules. If you create a rule, delete it, and then
        re-create it with the same name, historical data from the first time the rule was created might not be
        available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteInsightRules"),
            headers=[
                param[XAmzTargetAmazonCloudWatchInsightRuleApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_insight_rules_error_mapper,
            request_options=request_options,
        )

    def describe_insight_rules(
        self, x_amz_target: XAmzTargetDescribeInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeInsightRulesErrorBody]:
        """Returns a list of all the Contributor Insights rules in your account. For more information about Contributor
        Insights, see Using Contributor Insights to Analyze High-Cardinality Data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeInsightRules"),
            headers=[
                param[XAmzTargetDescribeInsightRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_insight_rules_error_mapper,
            request_options=request_options,
        )

    def disable_insight_rules(
        self, x_amz_target: XAmzTargetDisableInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableInsightRulesErrorBody]:
        """Disables the specified Contributor Insights rules. When rules are disabled, they do not analyze log groups
        and do not incur costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DisableInsightRules"),
            headers=[
                param[XAmzTargetDisableInsightRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_insight_rules_error_mapper,
            request_options=request_options,
        )

    def enable_insight_rules(
        self, x_amz_target: XAmzTargetEnableInsightRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableInsightRulesErrorBody]:
        """Enables the specified Contributor Insights rules. When rules are enabled, they immediately begin analyzing
        log data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#EnableInsightRules"),
            headers=[
                param[XAmzTargetEnableInsightRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_insight_rules_error_mapper,
            request_options=request_options,
        )

    def put_insight_rule(
        self, x_amz_target: XAmzTargetPutInsightRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutInsightRuleErrorBody]:
        """Creates a Contributor Insights rule. Rules evaluate log events in a CloudWatch Logs log group, enabling you
        to find contributor data for the log events in that log group. For more information, see Using Contributor
        Insights to Analyze High-Cardinality Data. If you create a rule, delete it, and then re-create it with the same
        name, historical data from the first time the rule was created might not be available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutInsightRule"),
            headers=[
                param[XAmzTargetPutInsightRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_insight_rule_error_mapper,
            request_options=request_options,
        )


class AsyncInsightRuleApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_insight_rules(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchInsightRuleApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInsightRulesErrorBody]:
        """Permanently deletes the specified Contributor Insights rules. If you create a rule, delete it, and then
        re-create it with the same name, historical data from the first time the rule was created might not be
        available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteInsightRules"),
            headers=[
                param[XAmzTargetAmazonCloudWatchInsightRuleApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_insight_rules_error_mapper,
            request_options=request_options,
        )

    async def describe_insight_rules(
        self,
        x_amz_target: XAmzTargetDescribeInsightRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeInsightRulesErrorBody]:
        """Returns a list of all the Contributor Insights rules in your account. For more information about Contributor
        Insights, see Using Contributor Insights to Analyze High-Cardinality Data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DescribeInsightRules"),
            headers=[
                param[XAmzTargetDescribeInsightRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_insight_rules_error_mapper,
            request_options=request_options,
        )

    async def disable_insight_rules(
        self,
        x_amz_target: XAmzTargetDisableInsightRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableInsightRulesErrorBody]:
        """Disables the specified Contributor Insights rules. When rules are disabled, they do not analyze log groups
        and do not incur costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DisableInsightRules"),
            headers=[
                param[XAmzTargetDisableInsightRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_insight_rules_error_mapper,
            request_options=request_options,
        )

    async def enable_insight_rules(
        self,
        x_amz_target: XAmzTargetEnableInsightRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableInsightRulesErrorBody]:
        """Enables the specified Contributor Insights rules. When rules are enabled, they immediately begin analyzing
        log data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#EnableInsightRules"),
            headers=[
                param[XAmzTargetEnableInsightRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_insight_rules_error_mapper,
            request_options=request_options,
        )

    async def put_insight_rule(
        self, x_amz_target: XAmzTargetPutInsightRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutInsightRuleErrorBody]:
        """Creates a Contributor Insights rule. Rules evaluate log events in a CloudWatch Logs log group, enabling you
        to find contributor data for the log events in that log group. For more information, see Using Contributor
        Insights to Analyze High-Cardinality Data. If you create a rule, delete it, and then re-create it with the same
        name, historical data from the first time the rule was created might not be available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutInsightRule"),
            headers=[
                param[XAmzTargetPutInsightRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_insight_rule_error_mapper,
            request_options=request_options,
        )
