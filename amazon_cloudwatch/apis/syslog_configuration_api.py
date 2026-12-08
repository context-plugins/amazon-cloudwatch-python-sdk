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
from ..errors.delete_syslog_configuration_error import (
    DeleteSyslogConfigurationErrorBody,
    delete_syslog_configuration_error_mapper,
)
from ..errors.list_syslog_configurations_error import (
    ListSyslogConfigurationsErrorBody,
    list_syslog_configurations_error_mapper,
)
from ..errors.put_syslog_configuration_error import (
    PutSyslogConfigurationErrorBody,
    put_syslog_configuration_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cloud_watch_syslog_configuration_api import (
    XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr,
)
from ..models.enums.x_amz_target_list_syslog_configurations import XAmzTargetListSyslogConfigurationsOrStr
from ..models.enums.x_amz_target_put_syslog_configuration import XAmzTargetPutSyslogConfigurationOrStr
from ..server.server import Server


class SyslogConfigurationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SyslogConfigurationApiWithRawResponse(client, server, auth)

    def delete_syslog_configuration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a syslog configuration for a log group. After deletion, syslog data is no longer ingested through the
        specified VPC endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                OperationAbortedException; ResourceNotFoundException; ThrottlingException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_syslog_configuration(x_amz_target, request_options=request_options)
        )

    def list_syslog_configurations(
        self,
        x_amz_target: XAmzTargetListSyslogConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of syslog configurations. You can optionally filter the results by log group or VPC endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                ResourceNotFoundException; ThrottlingException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_syslog_configurations(x_amz_target, request_options=request_options))

    def put_syslog_configuration(
        self,
        x_amz_target: XAmzTargetPutSyslogConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a syslog configuration for a log group. This enables ingestion of syslog data through the
        specified VPC endpoint into the log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                OperationAbortedException; ResourceNotFoundException; ThrottlingException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_syslog_configuration(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SyslogConfigurationApiWithRawResponse:
        return self._with_raw_response


class AsyncSyslogConfigurationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSyslogConfigurationApiWithRawResponse(client, server, auth)

    async def delete_syslog_configuration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a syslog configuration for a log group. After deletion, syslog data is no longer ingested through the
        specified VPC endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                OperationAbortedException; ResourceNotFoundException; ThrottlingException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_syslog_configuration(x_amz_target, request_options=request_options)
        )

    async def list_syslog_configurations(
        self,
        x_amz_target: XAmzTargetListSyslogConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of syslog configurations. You can optionally filter the results by log group or VPC endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                ResourceNotFoundException; ThrottlingException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_syslog_configurations(x_amz_target, request_options=request_options)
        )

    async def put_syslog_configuration(
        self,
        x_amz_target: XAmzTargetPutSyslogConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a syslog configuration for a log group. This enables ingestion of syslog data through the
        specified VPC endpoint into the log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; InvalidOperationException; InvalidParameterException;
                OperationAbortedException; ResourceNotFoundException; ThrottlingException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_syslog_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSyslogConfigurationApiWithRawResponse:
        return self._with_raw_response


class SyslogConfigurationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_syslog_configuration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSyslogConfigurationErrorBody]:
        """Deletes a syslog configuration for a log group. After deletion, syslog data is no longer ingested through the
        specified VPC endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSyslogConfiguration"),
            headers=[
                param[XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_syslog_configuration_error_mapper,
            request_options=request_options,
        )

    def list_syslog_configurations(
        self,
        x_amz_target: XAmzTargetListSyslogConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSyslogConfigurationsErrorBody]:
        """Returns a list of syslog configurations. You can optionally filter the results by log group or VPC endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSyslogConfigurations"),
            headers=[
                param[XAmzTargetListSyslogConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_syslog_configurations_error_mapper,
            request_options=request_options,
        )

    def put_syslog_configuration(
        self,
        x_amz_target: XAmzTargetPutSyslogConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutSyslogConfigurationErrorBody]:
        """Creates or updates a syslog configuration for a log group. This enables ingestion of syslog data through the
        specified VPC endpoint into the log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutSyslogConfiguration"),
            headers=[
                param[XAmzTargetPutSyslogConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_syslog_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncSyslogConfigurationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_syslog_configuration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSyslogConfigurationErrorBody]:
        """Deletes a syslog configuration for a log group. After deletion, syslog data is no longer ingested through the
        specified VPC endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSyslogConfiguration"),
            headers=[
                param[XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_syslog_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_syslog_configurations(
        self,
        x_amz_target: XAmzTargetListSyslogConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSyslogConfigurationsErrorBody]:
        """Returns a list of syslog configurations. You can optionally filter the results by log group or VPC endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSyslogConfigurations"),
            headers=[
                param[XAmzTargetListSyslogConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_syslog_configurations_error_mapper,
            request_options=request_options,
        )

    async def put_syslog_configuration(
        self,
        x_amz_target: XAmzTargetPutSyslogConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutSyslogConfigurationErrorBody]:
        """Creates or updates a syslog configuration for a log group. This enables ingestion of syslog data through the
        specified VPC endpoint into the log group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutSyslogConfiguration"),
            headers=[
                param[XAmzTargetPutSyslogConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_syslog_configuration_error_mapper,
            request_options=request_options,
        )
