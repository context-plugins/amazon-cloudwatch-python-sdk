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
from ..errors.create_monitor_error import CreateMonitorErrorBody, create_monitor_error_mapper
from ..errors.delete_monitor_error import DeleteMonitorErrorBody, delete_monitor_error_mapper
from ..errors.get_monitor_error import GetMonitorErrorBody, get_monitor_error_mapper
from ..errors.list_monitors_error import ListMonitorsErrorBody, list_monitors_error_mapper
from ..errors.update_monitor_error import UpdateMonitorErrorBody, update_monitor_error_mapper
from ..models.create_monitor_output import CreateMonitorOutput
from ..models.get_monitor_output import GetMonitorOutput
from ..models.list_monitors_output import ListMonitorsOutput
from ..models.update_monitor_output import UpdateMonitorOutput
from ..models.v20210603_monitors_request import V20210603MonitorsRequest, V20210603MonitorsRequestDict
from ..models.v20210603_monitors_request_update_monitor import (
    V20210603MonitorsRequestUpdateMonitor,
    V20210603MonitorsRequestUpdateMonitorDict,
)
from ..server.server import Server


class Monitors:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MonitorsWithRawResponse(client, server, auth)

    def create_monitor(
        self,
        *,
        body: V20210603MonitorsRequest | V20210603MonitorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMonitorOutput:
        """Creates a monitor in Amazon CloudWatch Internet Monitor. A monitor is built based on information from the
        application resources that you add: VPCs, Network Load Balancers (NLBs), Amazon CloudFront distributions, and
        Amazon WorkSpaces directories. Internet Monitor then publishes internet measurements from Amazon Web Services
        that are specific to the city-networks. That is, the locations and ASNs (typically internet service providers or
        ISPs), where clients access your application. For more information, see Using Amazon CloudWatch Internet Monitor
        in the Amazon CloudWatch User Guide. When you create a monitor, you choose the percentage of traffic that you
        want to monitor. You can also set a maximum limit for the number of city-networks where client traffic is
        monitored, that caps the total traffic that Internet Monitor monitors. A city-network maximum is the limit of
        city-networks, but you only pay for the number of city-networks that are actually monitored. You can update your
        monitor at any time to change the percentage of traffic to monitor or the city-networks maximum. For more
        information, see Choosing a city-network maximum value in the Amazon CloudWatch User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException ConflictException InternalServerException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorConflictException | InternetmonitorThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_monitor(body=body, request_options=request_options))

    def delete_monitor(
        self, monitor_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a monitor in Amazon CloudWatch Internet Monitor.

        Args:
            monitor_name: The name of the monitor to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_monitor(monitor_name, request_options=request_options))

    def get_monitor(
        self,
        monitor_name: str,
        *,
        linked_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMonitorOutput:
        """Gets information about a monitor in Amazon CloudWatch Internet Monitor based on a monitor name. The
        information returned includes the Amazon Resource Name (ARN), create time, modified time, resources included in
        the monitor, and status information.

        Args:
            monitor_name: The name of the monitor.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_monitor(
                monitor_name, linked_account_id=linked_account_id, request_options=request_options
            ),
        )

    def list_monitors(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        monitor_status: str | None = None,
        include_linked_accounts: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMonitorsOutput:
        """Lists all of your monitors for Amazon CloudWatch Internet Monitor and their statuses, along with the Amazon
        Resource Name (ARN) and name of each monitor.

        Args:
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of monitor objects that you want to return with this call.
            monitor_status: The status of a monitor. This includes the status of the data processing for the monitor and
                the status of the monitor itself. For information about the statuses for a monitor, see Monitor.
            include_linked_accounts: A boolean option that you can set to TRUE to include monitors for linked accounts
                in a list of monitors, when you've set up cross-account sharing in Amazon CloudWatch Internet Monitor.
                You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more
                information, see Internet Monitor cross-account observability in the Amazon CloudWatch Internet Monitor
                User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_monitors(
                next_token=next_token,
                max_results=max_results,
                monitor_status=monitor_status,
                include_linked_accounts=include_linked_accounts,
                request_options=request_options,
            ),
        )

    def update_monitor(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsRequestUpdateMonitor | V20210603MonitorsRequestUpdateMonitorDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateMonitorOutput:
        """Updates a monitor. You can update a monitor to change the percentage of traffic to monitor or the maximum
        number of city-networks (locations and ASNs), to add or remove resources, or to change the status of the
        monitor. Note that you can't change the name of a monitor. The city-network maximum that you choose is the
        limit, but you only pay for the number of city-networks that are actually monitored. For more information, see
        Choosing a city-network maximum value in the Amazon CloudWatch User Guide.

        Args:
            monitor_name: The name of the monitor.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorResourceNotFoundException | InternetmonitorThrottlingException | InternalServerException
                | RawError``."""
        return unwrap(self._with_raw_response.update_monitor(monitor_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MonitorsWithRawResponse:
        return self._with_raw_response


class AsyncMonitors:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMonitorsWithRawResponse(client, server, auth)

    async def create_monitor(
        self,
        *,
        body: V20210603MonitorsRequest | V20210603MonitorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMonitorOutput:
        """Creates a monitor in Amazon CloudWatch Internet Monitor. A monitor is built based on information from the
        application resources that you add: VPCs, Network Load Balancers (NLBs), Amazon CloudFront distributions, and
        Amazon WorkSpaces directories. Internet Monitor then publishes internet measurements from Amazon Web Services
        that are specific to the city-networks. That is, the locations and ASNs (typically internet service providers or
        ISPs), where clients access your application. For more information, see Using Amazon CloudWatch Internet Monitor
        in the Amazon CloudWatch User Guide. When you create a monitor, you choose the percentage of traffic that you
        want to monitor. You can also set a maximum limit for the number of city-networks where client traffic is
        monitored, that caps the total traffic that Internet Monitor monitors. A city-network maximum is the limit of
        city-networks, but you only pay for the number of city-networks that are actually monitored. You can update your
        monitor at any time to change the percentage of traffic to monitor or the city-networks maximum. For more
        information, see Choosing a city-network maximum value in the Amazon CloudWatch User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException ConflictException InternalServerException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorConflictException | InternetmonitorThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_monitor(body=body, request_options=request_options))

    async def delete_monitor(
        self, monitor_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a monitor in Amazon CloudWatch Internet Monitor.

        Args:
            monitor_name: The name of the monitor to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_monitor(monitor_name, request_options=request_options))

    async def get_monitor(
        self,
        monitor_name: str,
        *,
        linked_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMonitorOutput:
        """Gets information about a monitor in Amazon CloudWatch Internet Monitor based on a monitor name. The
        information returned includes the Amazon Resource Name (ARN), create time, modified time, resources included in
        the monitor, and status information.

        Args:
            monitor_name: The name of the monitor.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_monitor(
                monitor_name, linked_account_id=linked_account_id, request_options=request_options
            ),
        )

    async def list_monitors(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        monitor_status: str | None = None,
        include_linked_accounts: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMonitorsOutput:
        """Lists all of your monitors for Amazon CloudWatch Internet Monitor and their statuses, along with the Amazon
        Resource Name (ARN) and name of each monitor.

        Args:
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of monitor objects that you want to return with this call.
            monitor_status: The status of a monitor. This includes the status of the data processing for the monitor and
                the status of the monitor itself. For information about the statuses for a monitor, see Monitor.
            include_linked_accounts: A boolean option that you can set to TRUE to include monitors for linked accounts
                in a list of monitors, when you've set up cross-account sharing in Amazon CloudWatch Internet Monitor.
                You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more
                information, see Internet Monitor cross-account observability in the Amazon CloudWatch Internet Monitor
                User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternetmonitorThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_monitors(
                next_token=next_token,
                max_results=max_results,
                monitor_status=monitor_status,
                include_linked_accounts=include_linked_accounts,
                request_options=request_options,
            ),
        )

    async def update_monitor(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsRequestUpdateMonitor | V20210603MonitorsRequestUpdateMonitorDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateMonitorOutput:
        """Updates a monitor. You can update a monitor to change the percentage of traffic to monitor or the maximum
        number of city-networks (locations and ASNs), to add or remove resources, or to change the status of the
        monitor. Note that you can't change the name of a monitor. The city-network maximum that you choose is the
        limit, but you only pay for the number of city-networks that are actually monitored. For more information, see
        Choosing a city-network maximum value in the Amazon CloudWatch User Guide.

        Args:
            monitor_name: The name of the monitor.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                InternetmonitorResourceNotFoundException | InternetmonitorThrottlingException | InternalServerException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.update_monitor(monitor_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMonitorsWithRawResponse:
        return self._with_raw_response


class MonitorsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_monitor(
        self,
        *,
        body: V20210603MonitorsRequest | V20210603MonitorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMonitorOutput, CreateMonitorErrorBody]:
        """Creates a monitor in Amazon CloudWatch Internet Monitor. A monitor is built based on information from the
        application resources that you add: VPCs, Network Load Balancers (NLBs), Amazon CloudFront distributions, and
        Amazon WorkSpaces directories. Internet Monitor then publishes internet measurements from Amazon Web Services
        that are specific to the city-networks. That is, the locations and ASNs (typically internet service providers or
        ISPs), where clients access your application. For more information, see Using Amazon CloudWatch Internet Monitor
        in the Amazon CloudWatch User Guide. When you create a monitor, you choose the percentage of traffic that you
        want to monitor. You can also set a maximum limit for the number of city-networks where client traffic is
        monitored, that caps the total traffic that Internet Monitor monitors. A city-network maximum is the limit of
        city-networks, but you only pay for the number of city-networks that are actually monitored. You can update your
        monitor at any time to change the percentage of traffic to monitor or the city-networks maximum. For more
        information, see Choosing a city-network maximum value in the Amazon CloudWatch User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/Monitors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V20210603MonitorsRequest | V20210603MonitorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMonitorOutput],
            error_mapper=create_monitor_error_mapper,
            request_options=request_options,
        )

    def delete_monitor(
        self, monitor_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMonitorErrorBody]:
        """Deletes a monitor in Amazon CloudWatch Internet Monitor.

        Args:
            monitor_name: The name of the monitor to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/Monitors/{MonitorName}"),
            path_params=[param[str]("MonitorName", monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_monitor_error_mapper,
            request_options=request_options,
        )

    def get_monitor(
        self,
        monitor_name: str,
        *,
        linked_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMonitorOutput, GetMonitorErrorBody]:
        """Gets information about a monitor in Amazon CloudWatch Internet Monitor based on a monitor name. The
        information returned includes the Amazon Resource Name (ARN), create time, modified time, resources included in
        the monitor, and status information.

        Args:
            monitor_name: The name of the monitor.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/Monitors/{MonitorName}"),
            path_params=[param[str]("MonitorName", monitor_name)],
            query_params=[param[str | None]("LinkedAccountId", linked_account_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMonitorOutput],
            error_mapper=get_monitor_error_mapper,
            request_options=request_options,
        )

    def list_monitors(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        monitor_status: str | None = None,
        include_linked_accounts: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMonitorsOutput, ListMonitorsErrorBody]:
        """Lists all of your monitors for Amazon CloudWatch Internet Monitor and their statuses, along with the Amazon
        Resource Name (ARN) and name of each monitor.

        Args:
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of monitor objects that you want to return with this call.
            monitor_status: The status of a monitor. This includes the status of the data processing for the monitor and
                the status of the monitor itself. For information about the statuses for a monitor, see Monitor.
            include_linked_accounts: A boolean option that you can set to TRUE to include monitors for linked accounts
                in a list of monitors, when you've set up cross-account sharing in Amazon CloudWatch Internet Monitor.
                You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more
                information, see Internet Monitor cross-account observability in the Amazon CloudWatch Internet Monitor
                User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/Monitors"),
            query_params=[
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
                param[str | None]("MonitorStatus", monitor_status),
                param[bool | None]("IncludeLinkedAccounts", include_linked_accounts),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMonitorsOutput],
            error_mapper=list_monitors_error_mapper,
            request_options=request_options,
        )

    def update_monitor(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsRequestUpdateMonitor | V20210603MonitorsRequestUpdateMonitorDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMonitorOutput, UpdateMonitorErrorBody]:
        """Updates a monitor. You can update a monitor to change the percentage of traffic to monitor or the maximum
        number of city-networks (locations and ASNs), to add or remove resources, or to change the status of the
        monitor. Note that you can't change the name of a monitor. The city-network maximum that you choose is the
        limit, but you only pay for the number of city-networks that are actually monitored. For more information, see
        Choosing a city-network maximum value in the Amazon CloudWatch User Guide.

        Args:
            monitor_name: The name of the monitor.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/Monitors/{MonitorName}"),
            path_params=[param[str]("MonitorName", monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V20210603MonitorsRequestUpdateMonitor | V20210603MonitorsRequestUpdateMonitorDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateMonitorOutput],
            error_mapper=update_monitor_error_mapper,
            request_options=request_options,
        )


class AsyncMonitorsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_monitor(
        self,
        *,
        body: V20210603MonitorsRequest | V20210603MonitorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMonitorOutput, CreateMonitorErrorBody]:
        """Creates a monitor in Amazon CloudWatch Internet Monitor. A monitor is built based on information from the
        application resources that you add: VPCs, Network Load Balancers (NLBs), Amazon CloudFront distributions, and
        Amazon WorkSpaces directories. Internet Monitor then publishes internet measurements from Amazon Web Services
        that are specific to the city-networks. That is, the locations and ASNs (typically internet service providers or
        ISPs), where clients access your application. For more information, see Using Amazon CloudWatch Internet Monitor
        in the Amazon CloudWatch User Guide. When you create a monitor, you choose the percentage of traffic that you
        want to monitor. You can also set a maximum limit for the number of city-networks where client traffic is
        monitored, that caps the total traffic that Internet Monitor monitors. A city-network maximum is the limit of
        city-networks, but you only pay for the number of city-networks that are actually monitored. You can update your
        monitor at any time to change the percentage of traffic to monitor or the city-networks maximum. For more
        information, see Choosing a city-network maximum value in the Amazon CloudWatch User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/Monitors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V20210603MonitorsRequest | V20210603MonitorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMonitorOutput],
            error_mapper=create_monitor_error_mapper,
            request_options=request_options,
        )

    async def delete_monitor(
        self, monitor_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMonitorErrorBody]:
        """Deletes a monitor in Amazon CloudWatch Internet Monitor.

        Args:
            monitor_name: The name of the monitor to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/Monitors/{MonitorName}"),
            path_params=[param[str]("MonitorName", monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_monitor_error_mapper,
            request_options=request_options,
        )

    async def get_monitor(
        self,
        monitor_name: str,
        *,
        linked_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMonitorOutput, GetMonitorErrorBody]:
        """Gets information about a monitor in Amazon CloudWatch Internet Monitor based on a monitor name. The
        information returned includes the Amazon Resource Name (ARN), create time, modified time, resources included in
        the monitor, and status information.

        Args:
            monitor_name: The name of the monitor.
            linked_account_id: The account ID for an account that you've set up cross-account sharing for in Amazon
                CloudWatch Internet Monitor. You configure cross-account sharing by using Amazon CloudWatch
                Observability Access Manager. For more information, see Internet Monitor cross-account observability in
                the Amazon CloudWatch Internet Monitor User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/Monitors/{MonitorName}"),
            path_params=[param[str]("MonitorName", monitor_name)],
            query_params=[param[str | None]("LinkedAccountId", linked_account_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMonitorOutput],
            error_mapper=get_monitor_error_mapper,
            request_options=request_options,
        )

    async def list_monitors(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        monitor_status: str | None = None,
        include_linked_accounts: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMonitorsOutput, ListMonitorsErrorBody]:
        """Lists all of your monitors for Amazon CloudWatch Internet Monitor and their statuses, along with the Amazon
        Resource Name (ARN) and name of each monitor.

        Args:
            next_token: The token for the next set of results. You receive this token from a previous call.
            max_results: The number of monitor objects that you want to return with this call.
            monitor_status: The status of a monitor. This includes the status of the data processing for the monitor and
                the status of the monitor itself. For information about the statuses for a monitor, see Monitor.
            include_linked_accounts: A boolean option that you can set to TRUE to include monitors for linked accounts
                in a list of monitors, when you've set up cross-account sharing in Amazon CloudWatch Internet Monitor.
                You configure cross-account sharing by using Amazon CloudWatch Observability Access Manager. For more
                information, see Internet Monitor cross-account observability in the Amazon CloudWatch Internet Monitor
                User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/Monitors"),
            query_params=[
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
                param[str | None]("MonitorStatus", monitor_status),
                param[bool | None]("IncludeLinkedAccounts", include_linked_accounts),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMonitorsOutput],
            error_mapper=list_monitors_error_mapper,
            request_options=request_options,
        )

    async def update_monitor(
        self,
        monitor_name: str,
        *,
        body: V20210603MonitorsRequestUpdateMonitor | V20210603MonitorsRequestUpdateMonitorDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMonitorOutput, UpdateMonitorErrorBody]:
        """Updates a monitor. You can update a monitor to change the percentage of traffic to monitor or the maximum
        number of city-networks (locations and ASNs), to add or remove resources, or to change the status of the
        monitor. Note that you can't change the name of a monitor. The city-network maximum that you choose is the
        limit, but you only pay for the number of city-networks that are actually monitored. For more information, see
        Choosing a city-network maximum value in the Amazon CloudWatch User Guide.

        Args:
            monitor_name: The name of the monitor.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_cloud_watch_monitors_api("/v20210603/Monitors/{MonitorName}"),
            path_params=[param[str]("MonitorName", monitor_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V20210603MonitorsRequestUpdateMonitor | V20210603MonitorsRequestUpdateMonitorDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateMonitorOutput],
            error_mapper=update_monitor_error_mapper,
            request_options=request_options,
        )
