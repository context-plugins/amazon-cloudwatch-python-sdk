from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_app_monitor_error import CreateAppMonitorErrorBody, create_app_monitor_error_mapper
from ..errors.delete_app_monitor_error import DeleteAppMonitorErrorBody, delete_app_monitor_error_mapper
from ..errors.get_app_monitor_error import GetAppMonitorErrorBody, get_app_monitor_error_mapper
from ..errors.list_app_monitors_error import ListAppMonitorsErrorBody, list_app_monitors_error_mapper
from ..errors.put_rum_events_error import PutRumEventsErrorBody, put_rum_events_error_mapper
from ..errors.update_app_monitor_error import UpdateAppMonitorErrorBody, update_app_monitor_error_mapper
from ..models.appmonitor_request import AppmonitorRequest, AppmonitorRequestDict
from ..models.appmonitor_request_update_app_monitor import (
    AppmonitorRequestUpdateAppMonitor,
    AppmonitorRequestUpdateAppMonitorDict,
)
from ..models.appmonitors_request import AppmonitorsRequest, AppmonitorsRequestDict
from ..models.create_app_monitor_response import CreateAppMonitorResponse
from ..models.get_app_monitor_response import GetAppMonitorResponse
from ..models.list_app_monitors_response import ListAppMonitorsResponse
from ..server.server import Server


class AppmonitorApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AppmonitorApiWithRawResponse(client, server, auth)

    def create_app_monitor(
        self,
        *,
        body: AppmonitorRequest | AppmonitorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAppMonitorResponse:
        """Creates a Amazon CloudWatch RUM app monitor, which collects telemetry data from your application and sends
        that data to RUM. The data includes performance and reliability information such as page load time, client-side
        errors, and user behavior. You use this operation only to create a new app monitor. To update an existing app
        monitor, use UpdateAppMonitor instead. After you create an app monitor, sign in to the CloudWatch RUM console to
        get the JavaScript code snippet to add to your web application. For more information, see How do I find a code
        snippet that I've already generated?

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``RumValidationException | RumServiceQuotaExceededException | RumAccessDeniedException |
                RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_app_monitor(body=body, request_options=request_options))

    def delete_app_monitor(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes an existing app monitor. This immediately stops the collection of data.

        Args:
            name: The name of the app monitor to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException
                | RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException
                | RawError``."""
        return unwrap(self._with_raw_response.delete_app_monitor(name, request_options=request_options))

    def get_app_monitor(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAppMonitorResponse:
        """Retrieves the complete configuration information for one app monitor.

        Args:
            name: The app monitor to retrieve information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException |
                RumResourceNotFoundException | ThrottlingException | RumInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_app_monitor(name, request_options=request_options))

    def list_app_monitors(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAppMonitorsResponse:
        """Returns a list of the Amazon CloudWatch RUM app monitors in the account.

        Args:
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RumValidationException | RumAccessDeniedException | ThrottlingException | RumInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_app_monitors(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def put_rum_events(
        self,
        id_: str,
        *,
        body: AppmonitorsRequest | AppmonitorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code
        snippet that RUM generates for you to add to your application includes PutRumEvents operations to send this data
        to RUM. Each PutRumEvents operation can send a batch of events from one user session.

        Args:
            id_: The ID of the app monitor that is sending this data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException |
                RumResourceNotFoundException | ThrottlingException | RumInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.put_rum_events(id_, body=body, request_options=request_options))

    def update_app_monitor(
        self,
        name: str,
        *,
        body: AppmonitorRequestUpdateAppMonitor | AppmonitorRequestUpdateAppMonitorDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the configuration of an existing app monitor. When you use this operation, only the parts of the app
        monitor configuration that you specify in this operation are changed. For any parameters that you omit, the
        existing values are kept. You can't use this operation to change the tags of an existing app monitor. To change
        the tags of an existing app monitor, use TagResource. To create a new app monitor, use CreateAppMonitor. After
        you update an app monitor, sign in to the CloudWatch RUM console to get the updated JavaScript code snippet to
        add to your web application. For more information, see How do I find a code snippet that I've already generated?

        Args:
            name: The name of the app monitor to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException
                | RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException
                | RawError``."""
        return unwrap(self._with_raw_response.update_app_monitor(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AppmonitorApiWithRawResponse:
        return self._with_raw_response


class AsyncAppmonitorApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAppmonitorApiWithRawResponse(client, server, auth)

    async def create_app_monitor(
        self,
        *,
        body: AppmonitorRequest | AppmonitorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAppMonitorResponse:
        """Creates a Amazon CloudWatch RUM app monitor, which collects telemetry data from your application and sends
        that data to RUM. The data includes performance and reliability information such as page load time, client-side
        errors, and user behavior. You use this operation only to create a new app monitor. To update an existing app
        monitor, use UpdateAppMonitor instead. After you create an app monitor, sign in to the CloudWatch RUM console to
        get the JavaScript code snippet to add to your web application. For more information, see How do I find a code
        snippet that I've already generated?

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``RumValidationException | RumServiceQuotaExceededException | RumAccessDeniedException |
                RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_app_monitor(body=body, request_options=request_options))

    async def delete_app_monitor(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an existing app monitor. This immediately stops the collection of data.

        Args:
            name: The name of the app monitor to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException
                | RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException
                | RawError``."""
        return unwrap(await self._with_raw_response.delete_app_monitor(name, request_options=request_options))

    async def get_app_monitor(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAppMonitorResponse:
        """Retrieves the complete configuration information for one app monitor.

        Args:
            name: The app monitor to retrieve information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException |
                RumResourceNotFoundException | ThrottlingException | RumInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_app_monitor(name, request_options=request_options))

    async def list_app_monitors(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAppMonitorsResponse:
        """Returns a list of the Amazon CloudWatch RUM app monitors in the account.

        Args:
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RumValidationException | RumAccessDeniedException | ThrottlingException | RumInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_app_monitors(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def put_rum_events(
        self,
        id_: str,
        *,
        body: AppmonitorsRequest | AppmonitorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code
        snippet that RUM generates for you to add to your application includes PutRumEvents operations to send this data
        to RUM. Each PutRumEvents operation can send a batch of events from one user session.

        Args:
            id_: The ID of the app monitor that is sending this data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException |
                RumResourceNotFoundException | ThrottlingException | RumInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.put_rum_events(id_, body=body, request_options=request_options))

    async def update_app_monitor(
        self,
        name: str,
        *,
        body: AppmonitorRequestUpdateAppMonitor | AppmonitorRequestUpdateAppMonitorDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the configuration of an existing app monitor. When you use this operation, only the parts of the app
        monitor configuration that you specify in this operation are changed. For any parameters that you omit, the
        existing values are kept. You can't use this operation to change the tags of an existing app monitor. To change
        the tags of an existing app monitor, use TagResource. To create a new app monitor, use CreateAppMonitor. After
        you update an app monitor, sign in to the CloudWatch RUM console to get the updated JavaScript code snippet to
        add to your web application. For more information, see How do I find a code snippet that I've already generated?

        Args:
            name: The name of the app monitor to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RumValidationException | RumAccessDeniedException
                | RumResourceNotFoundException | RumConflictException | ThrottlingException | RumInternalServerException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.update_app_monitor(name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAppmonitorApiWithRawResponse:
        return self._with_raw_response


class AppmonitorApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_app_monitor(
        self,
        *,
        body: AppmonitorRequest | AppmonitorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAppMonitorResponse, CreateAppMonitorErrorBody]:
        """Creates a Amazon CloudWatch RUM app monitor, which collects telemetry data from your application and sends
        that data to RUM. The data includes performance and reliability information such as page load time, client-side
        errors, and user behavior. You use this operation only to create a new app monitor. To update an existing app
        monitor, use UpdateAppMonitor instead. After you create an app monitor, sign in to the CloudWatch RUM console to
        get the JavaScript code snippet to add to your web application. For more information, see How do I find a code
        snippet that I've already generated?

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorRequest | AppmonitorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAppMonitorResponse],
            error_mapper=create_app_monitor_error_mapper,
            request_options=request_options,
        )

    def delete_app_monitor(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAppMonitorErrorBody]:
        """Deletes an existing app monitor. This immediately stops the collection of data.

        Args:
            name: The name of the app monitor to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_app_monitor_error_mapper,
            request_options=request_options,
        )

    def get_app_monitor(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAppMonitorResponse, GetAppMonitorErrorBody]:
        """Retrieves the complete configuration information for one app monitor.

        Args:
            name: The app monitor to retrieve information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAppMonitorResponse],
            error_mapper=get_app_monitor_error_mapper,
            request_options=request_options,
        )

    def list_app_monitors(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAppMonitorsResponse, ListAppMonitorsErrorBody]:
        """Returns a list of the Amazon CloudWatch RUM app monitors in the account.

        Args:
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitors"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAppMonitorsResponse],
            error_mapper=list_app_monitors_error_mapper,
            request_options=request_options,
        )

    def put_rum_events(
        self,
        id_: str,
        *,
        body: AppmonitorsRequest | AppmonitorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutRumEventsErrorBody]:
        """Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code
        snippet that RUM generates for you to add to your application includes PutRumEvents operations to send this data
        to RUM. Each PutRumEvents operation can send a batch of events from one user session.

        Args:
            id_: The ID of the app monitor that is sending this data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitors/{Id}/"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorsRequest | AppmonitorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_rum_events_error_mapper,
            request_options=request_options,
        )

    def update_app_monitor(
        self,
        name: str,
        *,
        body: AppmonitorRequestUpdateAppMonitor | AppmonitorRequestUpdateAppMonitorDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateAppMonitorErrorBody]:
        """Updates the configuration of an existing app monitor. When you use this operation, only the parts of the app
        monitor configuration that you specify in this operation are changed. For any parameters that you omit, the
        existing values are kept. You can't use this operation to change the tags of an existing app monitor. To change
        the tags of an existing app monitor, use TagResource. To create a new app monitor, use CreateAppMonitor. After
        you update an app monitor, sign in to the CloudWatch RUM console to get the updated JavaScript code snippet to
        add to your web application. For more information, see How do I find a code snippet that I've already generated?

        Args:
            name: The name of the app monitor to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorRequestUpdateAppMonitor | AppmonitorRequestUpdateAppMonitorDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_app_monitor_error_mapper,
            request_options=request_options,
        )


class AsyncAppmonitorApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_app_monitor(
        self,
        *,
        body: AppmonitorRequest | AppmonitorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAppMonitorResponse, CreateAppMonitorErrorBody]:
        """Creates a Amazon CloudWatch RUM app monitor, which collects telemetry data from your application and sends
        that data to RUM. The data includes performance and reliability information such as page load time, client-side
        errors, and user behavior. You use this operation only to create a new app monitor. To update an existing app
        monitor, use UpdateAppMonitor instead. After you create an app monitor, sign in to the CloudWatch RUM console to
        get the JavaScript code snippet to add to your web application. For more information, see How do I find a code
        snippet that I've already generated?

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorRequest | AppmonitorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAppMonitorResponse],
            error_mapper=create_app_monitor_error_mapper,
            request_options=request_options,
        )

    async def delete_app_monitor(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAppMonitorErrorBody]:
        """Deletes an existing app monitor. This immediately stops the collection of data.

        Args:
            name: The name of the app monitor to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_app_monitor_error_mapper,
            request_options=request_options,
        )

    async def get_app_monitor(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAppMonitorResponse, GetAppMonitorErrorBody]:
        """Retrieves the complete configuration information for one app monitor.

        Args:
            name: The app monitor to retrieve information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAppMonitorResponse],
            error_mapper=get_app_monitor_error_mapper,
            request_options=request_options,
        )

    async def list_app_monitors(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAppMonitorsResponse, ListAppMonitorsErrorBody]:
        """Returns a list of the Amazon CloudWatch RUM app monitors in the account.

        Args:
            max_results: The maximum number of results to return in one operation. The default is 50. The maximum that
                you can specify is 100.
            next_token: Use the token returned by the previous operation to request the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitors"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAppMonitorsResponse],
            error_mapper=list_app_monitors_error_mapper,
            request_options=request_options,
        )

    async def put_rum_events(
        self,
        id_: str,
        *,
        body: AppmonitorsRequest | AppmonitorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutRumEventsErrorBody]:
        """Sends telemetry events about your application performance and user behavior to CloudWatch RUM. The code
        snippet that RUM generates for you to add to your application includes PutRumEvents operations to send this data
        to RUM. Each PutRumEvents operation can send a batch of events from one user session.

        Args:
            id_: The ID of the app monitor that is sending this data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitors/{Id}/"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorsRequest | AppmonitorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_rum_events_error_mapper,
            request_options=request_options,
        )

    async def update_app_monitor(
        self,
        name: str,
        *,
        body: AppmonitorRequestUpdateAppMonitor | AppmonitorRequestUpdateAppMonitorDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateAppMonitorErrorBody]:
        """Updates the configuration of an existing app monitor. When you use this operation, only the parts of the app
        monitor configuration that you specify in this operation are changed. For any parameters that you omit, the
        existing values are kept. You can't use this operation to change the tags of an existing app monitor. To change
        the tags of an existing app monitor, use TagResource. To create a new app monitor, use CreateAppMonitor. After
        you update an app monitor, sign in to the CloudWatch RUM console to get the updated JavaScript code snippet to
        add to your web application. For more information, see How do I find a code snippet that I've already generated?

        Args:
            name: The name of the app monitor to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorRequestUpdateAppMonitor | AppmonitorRequestUpdateAppMonitorDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_app_monitor_error_mapper,
            request_options=request_options,
        )
