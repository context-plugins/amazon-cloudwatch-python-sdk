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
from ..errors.start_o_tel_enrichment_error import StartOTelEnrichmentErrorBody, start_o_tel_enrichment_error_mapper
from ..errors.update_o_tel_enrichment_error import UpdateOTelEnrichmentErrorBody, update_o_tel_enrichment_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_o_tel_enrichment_api import (
    XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr,
)
from ..models.enums.x_amz_target_start_o_tel_enrichment import XAmzTargetStartOTelEnrichmentOrStr
from ..models.enums.x_amz_target_stop_o_tel_enrichment import XAmzTargetStopOTelEnrichmentOrStr
from ..models.enums.x_amz_target_update_o_tel_enrichment import XAmzTargetUpdateOTelEnrichmentOrStr
from ..server.server import Server


class OTelEnrichment:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OTelEnrichmentWithRawResponse(client, server, auth)

    def get_o_tel_enrichment(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the current status of vended metric enrichment for the account, including whether CloudWatch vended
        metrics are enriched with resource ARN and resource tag labels and queryable using PromQL. For the list of
        supported resources, see Supported Amazon Web Services infrastructure metrics.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_o_tel_enrichment(x_amz_target, request_options=request_options))

    def start_o_tel_enrichment(
        self, x_amz_target: XAmzTargetStartOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services
        resources in the account. Once enabled, metrics that contain a resource identifier dimension (for example, EC2
        CPUUtilization with an InstanceId dimension) are enriched with resource ARN and resource tag labels and become
        queryable using PromQL. Before calling this operation, you must enable resource tags on telemetry for your
        account. For more information, see Enable resource tags on telemetry. Optionally, IncludeFilters and
        ExcludeFilters limit enrichment to a subset of the account's metrics. These filters are stored only when this
        operation starts enrichment. Calling StartOTelEnrichment for an account where enrichment is already running has
        no effect and does not modify the filters that are applied. To change them, use UpdateOTelEnrichment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_o_tel_enrichment(x_amz_target, request_options=request_options))

    def stop_o_tel_enrichment(
        self, x_amz_target: XAmzTargetStopOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services
        resources in the account. After disabling, these metrics are no longer enriched with resource ARN and resource
        tag labels, and cannot be queried using PromQL.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_o_tel_enrichment(x_amz_target, request_options=request_options))

    def update_o_tel_enrichment(
        self, x_amz_target: XAmzTargetUpdateOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Replaces the filters that determine which CloudWatch vended metrics are enriched with resource ARN and
        resource tag labels for the account. Enrichment must already be running for the account. If it is not, this
        operation returns a ResourceNotFoundException. To start enrichment, use StartOTelEnrichment. The filters in the
        request completely replace the stored filters; they are not merged with them. IncludeFilters and ExcludeFilters
        are replaced as a pair, so a request that specifies only IncludeFilters also clears the stored ExcludeFilters,
        and a request that specifies neither clears both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_o_tel_enrichment(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OTelEnrichmentWithRawResponse:
        return self._with_raw_response


class AsyncOTelEnrichment:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOTelEnrichmentWithRawResponse(client, server, auth)

    async def get_o_tel_enrichment(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the current status of vended metric enrichment for the account, including whether CloudWatch vended
        metrics are enriched with resource ARN and resource tag labels and queryable using PromQL. For the list of
        supported resources, see Supported Amazon Web Services infrastructure metrics.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_o_tel_enrichment(x_amz_target, request_options=request_options))

    async def start_o_tel_enrichment(
        self,
        x_amz_target: XAmzTargetStartOTelEnrichmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services
        resources in the account. Once enabled, metrics that contain a resource identifier dimension (for example, EC2
        CPUUtilization with an InstanceId dimension) are enriched with resource ARN and resource tag labels and become
        queryable using PromQL. Before calling this operation, you must enable resource tags on telemetry for your
        account. For more information, see Enable resource tags on telemetry. Optionally, IncludeFilters and
        ExcludeFilters limit enrichment to a subset of the account's metrics. These filters are stored only when this
        operation starts enrichment. Calling StartOTelEnrichment for an account where enrichment is already running has
        no effect and does not modify the filters that are applied. To change them, use UpdateOTelEnrichment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_o_tel_enrichment(x_amz_target, request_options=request_options)
        )

    async def stop_o_tel_enrichment(
        self,
        x_amz_target: XAmzTargetStopOTelEnrichmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services
        resources in the account. After disabling, these metrics are no longer enriched with resource ARN and resource
        tag labels, and cannot be queried using PromQL.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_o_tel_enrichment(x_amz_target, request_options=request_options)
        )

    async def update_o_tel_enrichment(
        self,
        x_amz_target: XAmzTargetUpdateOTelEnrichmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the filters that determine which CloudWatch vended metrics are enriched with resource ARN and
        resource tag labels for the account. Enrichment must already be running for the account. If it is not, this
        operation returns a ResourceNotFoundException. To start enrichment, use StartOTelEnrichment. The filters in the
        request completely replace the stored filters; they are not merged with them. IncludeFilters and ExcludeFilters
        are replaced as a pair, so a request that specifies only IncludeFilters also clears the stored ExcludeFilters,
        and a request that specifies neither clears both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_o_tel_enrichment(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOTelEnrichmentWithRawResponse:
        return self._with_raw_response


class OTelEnrichmentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_o_tel_enrichment(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the current status of vended metric enrichment for the account, including whether CloudWatch vended
        metrics are enriched with resource ARN and resource tag labels and queryable using PromQL. For the list of
        supported resources, see Supported Amazon Web Services infrastructure metrics.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetOTelEnrichment"),
            headers=[
                param[XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def start_o_tel_enrichment(
        self, x_amz_target: XAmzTargetStartOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartOTelEnrichmentErrorBody]:
        """Enables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services
        resources in the account. Once enabled, metrics that contain a resource identifier dimension (for example, EC2
        CPUUtilization with an InstanceId dimension) are enriched with resource ARN and resource tag labels and become
        queryable using PromQL. Before calling this operation, you must enable resource tags on telemetry for your
        account. For more information, see Enable resource tags on telemetry. Optionally, IncludeFilters and
        ExcludeFilters limit enrichment to a subset of the account's metrics. These filters are stored only when this
        operation starts enrichment. Calling StartOTelEnrichment for an account where enrichment is already running has
        no effect and does not modify the filters that are applied. To change them, use UpdateOTelEnrichment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#StartOTelEnrichment"),
            headers=[
                param[XAmzTargetStartOTelEnrichmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_o_tel_enrichment_error_mapper,
            request_options=request_options,
        )

    def stop_o_tel_enrichment(
        self, x_amz_target: XAmzTargetStopOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Disables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services
        resources in the account. After disabling, these metrics are no longer enriched with resource ARN and resource
        tag labels, and cannot be queried using PromQL.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#StopOTelEnrichment"),
            headers=[
                param[XAmzTargetStopOTelEnrichmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_o_tel_enrichment(
        self, x_amz_target: XAmzTargetUpdateOTelEnrichmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateOTelEnrichmentErrorBody]:
        """Replaces the filters that determine which CloudWatch vended metrics are enriched with resource ARN and
        resource tag labels for the account. Enrichment must already be running for the account. If it is not, this
        operation returns a ResourceNotFoundException. To start enrichment, use StartOTelEnrichment. The filters in the
        request completely replace the stored filters; they are not merged with them. IncludeFilters and ExcludeFilters
        are replaced as a pair, so a request that specifies only IncludeFilters also clears the stored ExcludeFilters,
        and a request that specifies neither clears both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#UpdateOTelEnrichment"),
            headers=[
                param[XAmzTargetUpdateOTelEnrichmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_o_tel_enrichment_error_mapper,
            request_options=request_options,
        )


class AsyncOTelEnrichmentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_o_tel_enrichment(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the current status of vended metric enrichment for the account, including whether CloudWatch vended
        metrics are enriched with resource ARN and resource tag labels and queryable using PromQL. For the list of
        supported resources, see Supported Amazon Web Services infrastructure metrics.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#GetOTelEnrichment"),
            headers=[
                param[XAmzTargetAmazonCloudWatchOTelEnrichmentApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def start_o_tel_enrichment(
        self,
        x_amz_target: XAmzTargetStartOTelEnrichmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartOTelEnrichmentErrorBody]:
        """Enables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services
        resources in the account. Once enabled, metrics that contain a resource identifier dimension (for example, EC2
        CPUUtilization with an InstanceId dimension) are enriched with resource ARN and resource tag labels and become
        queryable using PromQL. Before calling this operation, you must enable resource tags on telemetry for your
        account. For more information, see Enable resource tags on telemetry. Optionally, IncludeFilters and
        ExcludeFilters limit enrichment to a subset of the account's metrics. These filters are stored only when this
        operation starts enrichment. Calling StartOTelEnrichment for an account where enrichment is already running has
        no effect and does not modify the filters that are applied. To change them, use UpdateOTelEnrichment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#StartOTelEnrichment"),
            headers=[
                param[XAmzTargetStartOTelEnrichmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_o_tel_enrichment_error_mapper,
            request_options=request_options,
        )

    async def stop_o_tel_enrichment(
        self,
        x_amz_target: XAmzTargetStopOTelEnrichmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables enrichment and PromQL access for CloudWatch vended metrics for supported Amazon Web Services
        resources in the account. After disabling, these metrics are no longer enriched with resource ARN and resource
        tag labels, and cannot be queried using PromQL.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#StopOTelEnrichment"),
            headers=[
                param[XAmzTargetStopOTelEnrichmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_o_tel_enrichment(
        self,
        x_amz_target: XAmzTargetUpdateOTelEnrichmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateOTelEnrichmentErrorBody]:
        """Replaces the filters that determine which CloudWatch vended metrics are enriched with resource ARN and
        resource tag labels for the account. Enrichment must already be running for the account. If it is not, this
        operation returns a ResourceNotFoundException. To start enrichment, use StartOTelEnrichment. The filters in the
        request completely replace the stored filters; they are not merged with them. IncludeFilters and ExcludeFilters
        are replaced as a pair, so a request that specifies only IncludeFilters also clears the stored ExcludeFilters,
        and a request that specifies neither clears both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api("/#UpdateOTelEnrichment"),
            headers=[
                param[XAmzTargetUpdateOTelEnrichmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_o_tel_enrichment_error_mapper,
            request_options=request_options,
        )
