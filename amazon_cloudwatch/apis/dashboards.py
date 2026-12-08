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
from ..errors.delete_dashboards_error import DeleteDashboardsErrorBody, delete_dashboards_error_mapper
from ..errors.get_dashboard_error import GetDashboardErrorBody, get_dashboard_error_mapper
from ..errors.list_dashboards_error import ListDashboardsErrorBody, list_dashboards_error_mapper
from ..errors.put_dashboard_error import PutDashboardErrorBody, put_dashboard_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_dashboards_api import XAmzTargetAmazonCloudWatchDashboardsApiOrStr
from ..models.enums.x_amz_target_get_dashboard import XAmzTargetGetDashboardOrStr
from ..models.enums.x_amz_target_list_dashboards import XAmzTargetListDashboardsOrStr
from ..models.enums.x_amz_target_put_dashboard import XAmzTargetPutDashboardOrStr
from ..server.server import Server


class Dashboards:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DashboardsWithRawResponse(client, server, auth)

    def delete_dashboards(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDashboardsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes all dashboards that you specify. You can specify up to 100 dashboards to delete. If there is an error
        during this call, the operation attempts to delete as many dashboards as possible.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServiceFault InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_dashboards(x_amz_target, request_options=request_options))

    def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Displays the details of the dashboard that you specify. To copy an existing dashboard, use GetDashboard, and
        then use the data returned within DashboardBody as the template for the new dashboard when you call PutDashboard
        to create the copy. You might have recently enabled an opt-in Region (Region that is disabled by default) for
        your account. In that Region, GetDashboard can return an access denied error for up to 24 hours after you enable
        the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your
        permissions. Because dashboards are global, you can call GetDashboard in any other enabled Region, or retry
        after propagation completes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DashboardNotFoundError InternalServiceFault InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_dashboard(x_amz_target, request_options=request_options))

    def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of the dashboards for your account. If you include DashboardNamePrefix, only those dashboards
        with names starting with the prefix are listed. Otherwise, all dashboards in your account are listed.
        ListDashboards returns up to 1000 results on one page. If there are more than 1000 dashboards, you can call
        ListDashboards again and include the value you received for NextToken in the first call, to receive the next
        1000 results. You might have recently enabled an opt-in Region (Region that is disabled by default) for your
        account. In that Region, ListDashboards can return an access denied error for up to 24 hours after you enable
        the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your
        permissions. Because dashboards are global, you can call ListDashboards in any other enabled Region, or retry
        after propagation completes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_dashboards(x_amz_target, request_options=request_options))

    def put_dashboard(
        self, x_amz_target: XAmzTargetPutDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a dashboard if it does not already exist, or updates an existing dashboard. If you update a
        dashboard, the entire contents are replaced with what you specify here. All dashboards in your account are
        global, not region-specific. A simple way to create a dashboard using PutDashboard is to copy an existing
        dashboard. To copy an existing dashboard using the console, you can load the dashboard and then use the
        View/edit source command in the Actions menu to display the JSON block for that dashboard. Another way to copy a
        dashboard is to use GetDashboard, and then use the data returned within DashboardBody as the template for the
        new dashboard when you call PutDashboard. When you create a dashboard with PutDashboard, a good practice is to
        add a text widget at the top of the dashboard with a message that the dashboard was created by script and should
        not be changed in the console. This message could also point console users to the location of the DashboardBody
        script or the CloudFormation template used to create the dashboard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DashboardInvalidInputError InternalServiceFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_dashboard(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DashboardsWithRawResponse:
        return self._with_raw_response


class AsyncDashboards:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDashboardsWithRawResponse(client, server, auth)

    async def delete_dashboards(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDashboardsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes all dashboards that you specify. You can specify up to 100 dashboards to delete. If there is an error
        during this call, the operation attempts to delete as many dashboards as possible.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServiceFault InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_dashboards(x_amz_target, request_options=request_options))

    async def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Displays the details of the dashboard that you specify. To copy an existing dashboard, use GetDashboard, and
        then use the data returned within DashboardBody as the template for the new dashboard when you call PutDashboard
        to create the copy. You might have recently enabled an opt-in Region (Region that is disabled by default) for
        your account. In that Region, GetDashboard can return an access denied error for up to 24 hours after you enable
        the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your
        permissions. Because dashboards are global, you can call GetDashboard in any other enabled Region, or retry
        after propagation completes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DashboardNotFoundError InternalServiceFault InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_dashboard(x_amz_target, request_options=request_options))

    async def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of the dashboards for your account. If you include DashboardNamePrefix, only those dashboards
        with names starting with the prefix are listed. Otherwise, all dashboards in your account are listed.
        ListDashboards returns up to 1000 results on one page. If there are more than 1000 dashboards, you can call
        ListDashboards again and include the value you received for NextToken in the first call, to receive the next
        1000 results. You might have recently enabled an opt-in Region (Region that is disabled by default) for your
        account. In that Region, ListDashboards can return an access denied error for up to 24 hours after you enable
        the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your
        permissions. Because dashboards are global, you can call ListDashboards in any other enabled Region, or retry
        after propagation completes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceFault InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_dashboards(x_amz_target, request_options=request_options))

    async def put_dashboard(
        self, x_amz_target: XAmzTargetPutDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a dashboard if it does not already exist, or updates an existing dashboard. If you update a
        dashboard, the entire contents are replaced with what you specify here. All dashboards in your account are
        global, not region-specific. A simple way to create a dashboard using PutDashboard is to copy an existing
        dashboard. To copy an existing dashboard using the console, you can load the dashboard and then use the
        View/edit source command in the Actions menu to display the JSON block for that dashboard. Another way to copy a
        dashboard is to use GetDashboard, and then use the data returned within DashboardBody as the template for the
        new dashboard when you call PutDashboard. When you create a dashboard with PutDashboard, a good practice is to
        add a text widget at the top of the dashboard with a message that the dashboard was created by script and should
        not be changed in the console. This message could also point console users to the location of the DashboardBody
        script or the CloudFormation template used to create the dashboard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DashboardInvalidInputError InternalServiceFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_dashboard(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDashboardsWithRawResponse:
        return self._with_raw_response


class DashboardsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_dashboards(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDashboardsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDashboardsErrorBody]:
        """Deletes all dashboards that you specify. You can specify up to 100 dashboards to delete. If there is an error
        during this call, the operation attempts to delete as many dashboards as possible.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteDashboards"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDashboardsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_dashboards_error_mapper,
            request_options=request_options,
        )

    def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDashboardErrorBody]:
        """Displays the details of the dashboard that you specify. To copy an existing dashboard, use GetDashboard, and
        then use the data returned within DashboardBody as the template for the new dashboard when you call PutDashboard
        to create the copy. You might have recently enabled an opt-in Region (Region that is disabled by default) for
        your account. In that Region, GetDashboard can return an access denied error for up to 24 hours after you enable
        the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your
        permissions. Because dashboards are global, you can call GetDashboard in any other enabled Region, or retry
        after propagation completes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetDashboard"),
            headers=[
                param[XAmzTargetGetDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_dashboard_error_mapper,
            request_options=request_options,
        )

    def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDashboardsErrorBody]:
        """Returns a list of the dashboards for your account. If you include DashboardNamePrefix, only those dashboards
        with names starting with the prefix are listed. Otherwise, all dashboards in your account are listed.
        ListDashboards returns up to 1000 results on one page. If there are more than 1000 dashboards, you can call
        ListDashboards again and include the value you received for NextToken in the first call, to receive the next
        1000 results. You might have recently enabled an opt-in Region (Region that is disabled by default) for your
        account. In that Region, ListDashboards can return an access denied error for up to 24 hours after you enable
        the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your
        permissions. Because dashboards are global, you can call ListDashboards in any other enabled Region, or retry
        after propagation completes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListDashboards"),
            headers=[
                param[XAmzTargetListDashboardsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_dashboards_error_mapper,
            request_options=request_options,
        )

    def put_dashboard(
        self, x_amz_target: XAmzTargetPutDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutDashboardErrorBody]:
        """Creates a dashboard if it does not already exist, or updates an existing dashboard. If you update a
        dashboard, the entire contents are replaced with what you specify here. All dashboards in your account are
        global, not region-specific. A simple way to create a dashboard using PutDashboard is to copy an existing
        dashboard. To copy an existing dashboard using the console, you can load the dashboard and then use the
        View/edit source command in the Actions menu to display the JSON block for that dashboard. Another way to copy a
        dashboard is to use GetDashboard, and then use the data returned within DashboardBody as the template for the
        new dashboard when you call PutDashboard. When you create a dashboard with PutDashboard, a good practice is to
        add a text widget at the top of the dashboard with a message that the dashboard was created by script and should
        not be changed in the console. This message could also point console users to the location of the DashboardBody
        script or the CloudFormation template used to create the dashboard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutDashboard"),
            headers=[
                param[XAmzTargetPutDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_dashboard_error_mapper,
            request_options=request_options,
        )


class AsyncDashboardsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_dashboards(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDashboardsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDashboardsErrorBody]:
        """Deletes all dashboards that you specify. You can specify up to 100 dashboards to delete. If there is an error
        during this call, the operation attempts to delete as many dashboards as possible.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#DeleteDashboards"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDashboardsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_dashboards_error_mapper,
            request_options=request_options,
        )

    async def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDashboardErrorBody]:
        """Displays the details of the dashboard that you specify. To copy an existing dashboard, use GetDashboard, and
        then use the data returned within DashboardBody as the template for the new dashboard when you call PutDashboard
        to create the copy. You might have recently enabled an opt-in Region (Region that is disabled by default) for
        your account. In that Region, GetDashboard can return an access denied error for up to 24 hours after you enable
        the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your
        permissions. Because dashboards are global, you can call GetDashboard in any other enabled Region, or retry
        after propagation completes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetDashboard"),
            headers=[
                param[XAmzTargetGetDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_dashboard_error_mapper,
            request_options=request_options,
        )

    async def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDashboardsErrorBody]:
        """Returns a list of the dashboards for your account. If you include DashboardNamePrefix, only those dashboards
        with names starting with the prefix are listed. Otherwise, all dashboards in your account are listed.
        ListDashboards returns up to 1000 results on one page. If there are more than 1000 dashboards, you can call
        ListDashboards again and include the value you received for NextToken in the first call, to receive the next
        1000 results. You might have recently enabled an opt-in Region (Region that is disabled by default) for your
        account. In that Region, ListDashboards can return an access denied error for up to 24 hours after you enable
        the Region. This delay occurs while dashboard data propagates. The error does not indicate a problem with your
        permissions. Because dashboards are global, you can call ListDashboards in any other enabled Region, or retry
        after propagation completes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#ListDashboards"),
            headers=[
                param[XAmzTargetListDashboardsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_dashboards_error_mapper,
            request_options=request_options,
        )

    async def put_dashboard(
        self, x_amz_target: XAmzTargetPutDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutDashboardErrorBody]:
        """Creates a dashboard if it does not already exist, or updates an existing dashboard. If you update a
        dashboard, the entire contents are replaced with what you specify here. All dashboards in your account are
        global, not region-specific. A simple way to create a dashboard using PutDashboard is to copy an existing
        dashboard. To copy an existing dashboard using the console, you can load the dashboard and then use the
        View/edit source command in the Actions menu to display the JSON block for that dashboard. Another way to copy a
        dashboard is to use GetDashboard, and then use the data returned within DashboardBody as the template for the
        new dashboard when you call PutDashboard. When you create a dashboard with PutDashboard, a good practice is to
        add a text widget at the top of the dashboard with a message that the dashboard was created by script and should
        not be changed in the console. This message could also point console users to the location of the DashboardBody
        script or the CloudFormation template used to create the dashboard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#PutDashboard"),
            headers=[
                param[XAmzTargetPutDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_dashboard_error_mapper,
            request_options=request_options,
        )
