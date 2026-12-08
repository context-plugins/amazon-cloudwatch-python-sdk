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
from ..errors.create_resource_metrics_configuration_error import (
    CreateResourceMetricsConfigurationErrorBody,
    create_resource_metrics_configuration_error_mapper,
)
from ..errors.delete_resource_metrics_configuration_error import (
    DeleteResourceMetricsConfigurationErrorBody,
    delete_resource_metrics_configuration_error_mapper,
)
from ..errors.get_resource_metrics_configuration_error import (
    GetResourceMetricsConfigurationErrorBody,
    get_resource_metrics_configuration_error_mapper,
)
from ..errors.update_resource_metrics_configuration_error import (
    UpdateResourceMetricsConfigurationErrorBody,
    update_resource_metrics_configuration_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cloud_watch_resource_metrics_configuration_api import (
    XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr,
)
from ..models.enums.x_amz_target_delete_resource_metrics_configuration import (
    XAmzTargetDeleteResourceMetricsConfigurationOrStr,
)
from ..models.enums.x_amz_target_get_resource_metrics_configuration import (
    XAmzTargetGetResourceMetricsConfigurationOrStr,
)
from ..models.enums.x_amz_target_update_resource_metrics_configuration import (
    XAmzTargetUpdateResourceMetricsConfigurationOrStr,
)
from ..server.server import Server


class ResourceMetricsConfigurationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourceMetricsConfigurationApiWithRawResponse(client, server, auth)

    def create_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a resource metrics configuration for an Amazon Web Services resource. After you create a
        configuration, Amazon CloudWatch collects detailed metrics for that resource. Each Amazon Web Services resource
        can have only one resource metrics configuration. If a configuration already exists for the specified resource
        ARN, this operation returns a ConflictException. To modify an existing configuration, use
        UpdateResourceMetricsConfiguration. If the Amazon Web Services resource that you specify in ResourceArn does not
        exist, this operation returns a ResourceNotFoundException. Verify that the resource ARN is correct and that the
        resource exists before you retry the request. To create a resource metrics configuration, you must have the
        cloudwatch:CreateResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_resource_metrics_configuration(x_amz_target, request_options=request_options)
        )

    def delete_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetDeleteResourceMetricsConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the resource metrics configuration for an Amazon Web Services resource. After you delete the
        configuration, Amazon CloudWatch stops collecting detailed metrics for the resource. Metric data that Amazon
        CloudWatch already collected for the resource is not deleted. This operation returns a ResourceNotFoundException
        if no resource metrics configuration exists for the specified resource ARN. Verify that the resource ARN is
        correct. To delete a resource metrics configuration, you must have the
        cloudwatch:DeleteResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_resource_metrics_configuration(x_amz_target, request_options=request_options)
        )

    def get_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetGetResourceMetricsConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the current resource metrics configuration for an Amazon Web Services resource. The response
        includes the resource ARN, any metric selections, and the times at which the configuration was created and last
        updated. This operation returns a ResourceNotFoundException if no resource metrics configuration exists for the
        specified resource ARN. To create a configuration, use CreateResourceMetricsConfiguration. To retrieve a
        resource metrics configuration, you must have the cloudwatch:GetResourceMetricsConfiguration permission. For
        information about scoping this permission to specific resources, see Condition keys for resource metrics
        configuration access in the Amazon CloudWatch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_resource_metrics_configuration(x_amz_target, request_options=request_options)
        )

    def update_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetUpdateResourceMetricsConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the resource metrics configuration for an Amazon Web Services resource. The MetricSelections value
        that you provide replaces any existing metric selections for the resource; it is not merged with them. If you
        omit MetricSelections, Amazon CloudWatch removes any existing metric selection filter and collects all available
        detailed metrics for the resource. This operation returns a ResourceNotFoundException if no resource metrics
        configuration exists for the specified resource ARN. To create a configuration, use
        CreateResourceMetricsConfiguration. To update a resource metrics configuration, you must have the
        cloudwatch:UpdateResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_resource_metrics_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ResourceMetricsConfigurationApiWithRawResponse:
        return self._with_raw_response


class AsyncResourceMetricsConfigurationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourceMetricsConfigurationApiWithRawResponse(client, server, auth)

    async def create_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a resource metrics configuration for an Amazon Web Services resource. After you create a
        configuration, Amazon CloudWatch collects detailed metrics for that resource. Each Amazon Web Services resource
        can have only one resource metrics configuration. If a configuration already exists for the specified resource
        ARN, this operation returns a ConflictException. To modify an existing configuration, use
        UpdateResourceMetricsConfiguration. If the Amazon Web Services resource that you specify in ResourceArn does not
        exist, this operation returns a ResourceNotFoundException. Verify that the resource ARN is correct and that the
        resource exists before you retry the request. To create a resource metrics configuration, you must have the
        cloudwatch:CreateResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_resource_metrics_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetDeleteResourceMetricsConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the resource metrics configuration for an Amazon Web Services resource. After you delete the
        configuration, Amazon CloudWatch stops collecting detailed metrics for the resource. Metric data that Amazon
        CloudWatch already collected for the resource is not deleted. This operation returns a ResourceNotFoundException
        if no resource metrics configuration exists for the specified resource ARN. Verify that the resource ARN is
        correct. To delete a resource metrics configuration, you must have the
        cloudwatch:DeleteResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_metrics_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetGetResourceMetricsConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the current resource metrics configuration for an Amazon Web Services resource. The response
        includes the resource ARN, any metric selections, and the times at which the configuration was created and last
        updated. This operation returns a ResourceNotFoundException if no resource metrics configuration exists for the
        specified resource ARN. To create a configuration, use CreateResourceMetricsConfiguration. To retrieve a
        resource metrics configuration, you must have the cloudwatch:GetResourceMetricsConfiguration permission. For
        information about scoping this permission to specific resources, see Condition keys for resource metrics
        configuration access in the Amazon CloudWatch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource_metrics_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetUpdateResourceMetricsConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the resource metrics configuration for an Amazon Web Services resource. The MetricSelections value
        that you provide replaces any existing metric selections for the resource; it is not merged with them. If you
        omit MetricSelections, Amazon CloudWatch removes any existing metric selection filter and collects all available
        detailed metrics for the resource. This operation returns a ResourceNotFoundException if no resource metrics
        configuration exists for the specified resource ARN. To create a configuration, use
        CreateResourceMetricsConfiguration. To update a resource metrics configuration, you must have the
        cloudwatch:UpdateResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_resource_metrics_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncResourceMetricsConfigurationApiWithRawResponse:
        return self._with_raw_response


class ResourceMetricsConfigurationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateResourceMetricsConfigurationErrorBody]:
        """Creates a resource metrics configuration for an Amazon Web Services resource. After you create a
        configuration, Amazon CloudWatch collects detailed metrics for that resource. Each Amazon Web Services resource
        can have only one resource metrics configuration. If a configuration already exists for the specified resource
        ARN, this operation returns a ConflictException. To modify an existing configuration, use
        UpdateResourceMetricsConfiguration. If the Amazon Web Services resource that you specify in ResourceArn does not
        exist, this operation returns a ResourceNotFoundException. Verify that the resource ARN is correct and that the
        resource exists before you retry the request. To create a resource metrics configuration, you must have the
        cloudwatch:CreateResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api(
                "/#CreateResourceMetricsConfiguration"
            ),
            headers=[
                param[XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_resource_metrics_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetDeleteResourceMetricsConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourceMetricsConfigurationErrorBody]:
        """Deletes the resource metrics configuration for an Amazon Web Services resource. After you delete the
        configuration, Amazon CloudWatch stops collecting detailed metrics for the resource. Metric data that Amazon
        CloudWatch already collected for the resource is not deleted. This operation returns a ResourceNotFoundException
        if no resource metrics configuration exists for the specified resource ARN. Verify that the resource ARN is
        correct. To delete a resource metrics configuration, you must have the
        cloudwatch:DeleteResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api(
                "/#DeleteResourceMetricsConfiguration"
            ),
            headers=[
                param[XAmzTargetDeleteResourceMetricsConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_resource_metrics_configuration_error_mapper,
            request_options=request_options,
        )

    def get_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetGetResourceMetricsConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourceMetricsConfigurationErrorBody]:
        """Retrieves the current resource metrics configuration for an Amazon Web Services resource. The response
        includes the resource ARN, any metric selections, and the times at which the configuration was created and last
        updated. This operation returns a ResourceNotFoundException if no resource metrics configuration exists for the
        specified resource ARN. To create a configuration, use CreateResourceMetricsConfiguration. To retrieve a
        resource metrics configuration, you must have the cloudwatch:GetResourceMetricsConfiguration permission. For
        information about scoping this permission to specific resources, see Condition keys for resource metrics
        configuration access in the Amazon CloudWatch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api(
                "/#GetResourceMetricsConfiguration"
            ),
            headers=[
                param[XAmzTargetGetResourceMetricsConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_resource_metrics_configuration_error_mapper,
            request_options=request_options,
        )

    def update_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetUpdateResourceMetricsConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateResourceMetricsConfigurationErrorBody]:
        """Updates the resource metrics configuration for an Amazon Web Services resource. The MetricSelections value
        that you provide replaces any existing metric selections for the resource; it is not merged with them. If you
        omit MetricSelections, Amazon CloudWatch removes any existing metric selection filter and collects all available
        detailed metrics for the resource. This operation returns a ResourceNotFoundException if no resource metrics
        configuration exists for the specified resource ARN. To create a configuration, use
        CreateResourceMetricsConfiguration. To update a resource metrics configuration, you must have the
        cloudwatch:UpdateResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api(
                "/#UpdateResourceMetricsConfiguration"
            ),
            headers=[
                param[XAmzTargetUpdateResourceMetricsConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_resource_metrics_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncResourceMetricsConfigurationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateResourceMetricsConfigurationErrorBody]:
        """Creates a resource metrics configuration for an Amazon Web Services resource. After you create a
        configuration, Amazon CloudWatch collects detailed metrics for that resource. Each Amazon Web Services resource
        can have only one resource metrics configuration. If a configuration already exists for the specified resource
        ARN, this operation returns a ConflictException. To modify an existing configuration, use
        UpdateResourceMetricsConfiguration. If the Amazon Web Services resource that you specify in ResourceArn does not
        exist, this operation returns a ResourceNotFoundException. Verify that the resource ARN is correct and that the
        resource exists before you retry the request. To create a resource metrics configuration, you must have the
        cloudwatch:CreateResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api(
                "/#CreateResourceMetricsConfiguration"
            ),
            headers=[
                param[XAmzTargetAmazonCloudWatchResourceMetricsConfigurationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_resource_metrics_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetDeleteResourceMetricsConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourceMetricsConfigurationErrorBody]:
        """Deletes the resource metrics configuration for an Amazon Web Services resource. After you delete the
        configuration, Amazon CloudWatch stops collecting detailed metrics for the resource. Metric data that Amazon
        CloudWatch already collected for the resource is not deleted. This operation returns a ResourceNotFoundException
        if no resource metrics configuration exists for the specified resource ARN. Verify that the resource ARN is
        correct. To delete a resource metrics configuration, you must have the
        cloudwatch:DeleteResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api(
                "/#DeleteResourceMetricsConfiguration"
            ),
            headers=[
                param[XAmzTargetDeleteResourceMetricsConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_resource_metrics_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetGetResourceMetricsConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourceMetricsConfigurationErrorBody]:
        """Retrieves the current resource metrics configuration for an Amazon Web Services resource. The response
        includes the resource ARN, any metric selections, and the times at which the configuration was created and last
        updated. This operation returns a ResourceNotFoundException if no resource metrics configuration exists for the
        specified resource ARN. To create a configuration, use CreateResourceMetricsConfiguration. To retrieve a
        resource metrics configuration, you must have the cloudwatch:GetResourceMetricsConfiguration permission. For
        information about scoping this permission to specific resources, see Condition keys for resource metrics
        configuration access in the Amazon CloudWatch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api(
                "/#GetResourceMetricsConfiguration"
            ),
            headers=[
                param[XAmzTargetGetResourceMetricsConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_resource_metrics_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_resource_metrics_configuration(
        self,
        x_amz_target: XAmzTargetUpdateResourceMetricsConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateResourceMetricsConfigurationErrorBody]:
        """Updates the resource metrics configuration for an Amazon Web Services resource. The MetricSelections value
        that you provide replaces any existing metric selections for the resource; it is not merged with them. If you
        omit MetricSelections, Amazon CloudWatch removes any existing metric selection filter and collects all available
        detailed metrics for the resource. This operation returns a ResourceNotFoundException if no resource metrics
        configuration exists for the specified resource ARN. To create a configuration, use
        CreateResourceMetricsConfiguration. To update a resource metrics configuration, you must have the
        cloudwatch:UpdateResourceMetricsConfiguration permission. For information about scoping this permission to
        specific resources, see Condition keys for resource metrics configuration access in the Amazon CloudWatch User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_watch_alarm_mute_rule_api(
                "/#UpdateResourceMetricsConfiguration"
            ),
            headers=[
                param[XAmzTargetUpdateResourceMetricsConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_resource_metrics_configuration_error_mapper,
            request_options=request_options,
        )
