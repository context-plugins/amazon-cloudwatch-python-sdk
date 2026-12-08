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
from ..errors.delete_integration_error import DeleteIntegrationErrorBody, delete_integration_error_mapper
from ..errors.get_integration_error import GetIntegrationErrorBody, get_integration_error_mapper
from ..errors.list_integrations_error import ListIntegrationsErrorBody, list_integrations_error_mapper
from ..errors.put_integration_error import PutIntegrationErrorBody, put_integration_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_integration_api import XAmzTargetAmazonCloudWatchIntegrationApiOrStr
from ..models.enums.x_amz_target_get_integration import XAmzTargetGetIntegrationOrStr
from ..models.enums.x_amz_target_list_integrations import XAmzTargetListIntegrationsOrStr
from ..models.enums.x_amz_target_put_integration import XAmzTargetPutIntegrationOrStr
from ..server.server import Server


class Integration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IntegrationWithRawResponse(client, server, auth)

    def delete_integration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchIntegrationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the integration between CloudWatch Logs and OpenSearch Service. If your integration has active vended
        logs dashboards, you must specify true for the force parameter, otherwise the operation will fail. If you delete
        the integration by setting force to true, all your vended logs dashboards powered by OpenSearch Service will be
        deleted and the data that was on them will no longer be accessible.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_integration(x_amz_target, request_options=request_options))

    def get_integration(
        self, x_amz_target: XAmzTargetGetIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about one integration between CloudWatch Logs and OpenSearch Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_integration(x_amz_target, request_options=request_options))

    def list_integrations(
        self, x_amz_target: XAmzTargetListIntegrationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of integrations between CloudWatch Logs and other services in this account. Currently, only
        one integration can be created in an account, and this integration must be with OpenSearch Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_integrations(x_amz_target, request_options=request_options))

    def put_integration(
        self, x_amz_target: XAmzTargetPutIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an integration between CloudWatch Logs and another service in this account. Currently, only
        integrations with OpenSearch Service are supported, and currently you can have only one integration in your
        account. Integrating with OpenSearch Service makes it possible for you to create curated vended logs dashboards,
        powered by OpenSearch Service analytics. For more information, see Vended log dashboards powered by Amazon
        OpenSearch Service. You can use this operation only to create a new integration. You can't modify an existing
        integration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ValidationException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_integration(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> IntegrationWithRawResponse:
        return self._with_raw_response


class AsyncIntegration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIntegrationWithRawResponse(client, server, auth)

    async def delete_integration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchIntegrationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the integration between CloudWatch Logs and OpenSearch Service. If your integration has active vended
        logs dashboards, you must specify true for the force parameter, otherwise the operation will fail. If you delete
        the integration by setting force to true, all your vended logs dashboards powered by OpenSearch Service will be
        deleted and the data that was on them will no longer be accessible.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException; ValidationException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_integration(x_amz_target, request_options=request_options))

    async def get_integration(
        self, x_amz_target: XAmzTargetGetIntegrationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about one integration between CloudWatch Logs and OpenSearch Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_integration(x_amz_target, request_options=request_options))

    async def list_integrations(
        self, x_amz_target: XAmzTargetListIntegrationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of integrations between CloudWatch Logs and other services in this account. Currently, only
        one integration can be created in an account, and this integration must be with OpenSearch Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_integrations(x_amz_target, request_options=request_options))

    async def put_integration(
        self, x_amz_target: XAmzTargetPutIntegrationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an integration between CloudWatch Logs and another service in this account. Currently, only
        integrations with OpenSearch Service are supported, and currently you can have only one integration in your
        account. Integrating with OpenSearch Service makes it possible for you to create curated vended logs dashboards,
        powered by OpenSearch Service analytics. For more information, see Vended log dashboards powered by Amazon
        OpenSearch Service. You can use this operation only to create a new integration. You can't modify an existing
        integration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ValidationException ServiceUnavailableException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_integration(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIntegrationWithRawResponse:
        return self._with_raw_response


class IntegrationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_integration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchIntegrationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIntegrationErrorBody]:
        """Deletes the integration between CloudWatch Logs and OpenSearch Service. If your integration has active vended
        logs dashboards, you must specify true for the force parameter, otherwise the operation will fail. If you delete
        the integration by setting force to true, all your vended logs dashboards powered by OpenSearch Service will be
        deleted and the data that was on them will no longer be accessible.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIntegration"),
            headers=[
                param[XAmzTargetAmazonCloudWatchIntegrationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_integration_error_mapper,
            request_options=request_options,
        )

    def get_integration(
        self, x_amz_target: XAmzTargetGetIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetIntegrationErrorBody]:
        """Returns information about one integration between CloudWatch Logs and OpenSearch Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetIntegration"),
            headers=[
                param[XAmzTargetGetIntegrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_integration_error_mapper,
            request_options=request_options,
        )

    def list_integrations(
        self, x_amz_target: XAmzTargetListIntegrationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIntegrationsErrorBody]:
        """Returns a list of integrations between CloudWatch Logs and other services in this account. Currently, only
        one integration can be created in an account, and this integration must be with OpenSearch Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIntegrations"),
            headers=[
                param[XAmzTargetListIntegrationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_integrations_error_mapper,
            request_options=request_options,
        )

    def put_integration(
        self, x_amz_target: XAmzTargetPutIntegrationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutIntegrationErrorBody]:
        """Creates an integration between CloudWatch Logs and another service in this account. Currently, only
        integrations with OpenSearch Service are supported, and currently you can have only one integration in your
        account. Integrating with OpenSearch Service makes it possible for you to create curated vended logs dashboards,
        powered by OpenSearch Service analytics. For more information, see Vended log dashboards powered by Amazon
        OpenSearch Service. You can use this operation only to create a new integration. You can't modify an existing
        integration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutIntegration"),
            headers=[
                param[XAmzTargetPutIntegrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_integration_error_mapper,
            request_options=request_options,
        )


class AsyncIntegrationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_integration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchIntegrationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIntegrationErrorBody]:
        """Deletes the integration between CloudWatch Logs and OpenSearch Service. If your integration has active vended
        logs dashboards, you must specify true for the force parameter, otherwise the operation will fail. If you delete
        the integration by setting force to true, all your vended logs dashboards powered by OpenSearch Service will be
        deleted and the data that was on them will no longer be accessible.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIntegration"),
            headers=[
                param[XAmzTargetAmazonCloudWatchIntegrationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_integration_error_mapper,
            request_options=request_options,
        )

    async def get_integration(
        self, x_amz_target: XAmzTargetGetIntegrationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetIntegrationErrorBody]:
        """Returns information about one integration between CloudWatch Logs and OpenSearch Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetIntegration"),
            headers=[
                param[XAmzTargetGetIntegrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_integration_error_mapper,
            request_options=request_options,
        )

    async def list_integrations(
        self, x_amz_target: XAmzTargetListIntegrationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIntegrationsErrorBody]:
        """Returns a list of integrations between CloudWatch Logs and other services in this account. Currently, only
        one integration can be created in an account, and this integration must be with OpenSearch Service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIntegrations"),
            headers=[
                param[XAmzTargetListIntegrationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_integrations_error_mapper,
            request_options=request_options,
        )

    async def put_integration(
        self, x_amz_target: XAmzTargetPutIntegrationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutIntegrationErrorBody]:
        """Creates an integration between CloudWatch Logs and another service in this account. Currently, only
        integrations with OpenSearch Service are supported, and currently you can have only one integration in your
        account. Integrating with OpenSearch Service makes it possible for you to create curated vended logs dashboards,
        powered by OpenSearch Service analytics. For more information, see Vended log dashboards powered by Amazon
        OpenSearch Service. You can use this operation only to create a new integration. You can't modify an existing
        integration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutIntegration"),
            headers=[
                param[XAmzTargetPutIntegrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_integration_error_mapper,
            request_options=request_options,
        )
