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
from ..errors.associate_source_to_s3_table_integration_error import (
    AssociateSourceToS3TableIntegrationErrorBody,
    associate_source_to_s3_table_integration_error_mapper,
)
from ..errors.disassociate_source_from_s3_table_integration_error import (
    DisassociateSourceFromS3TableIntegrationErrorBody,
    disassociate_source_from_s3_table_integration_error_mapper,
)
from ..errors.list_sources_for_s3_table_integration_error import (
    ListSourcesForS3TableIntegrationErrorBody,
    list_sources_for_s3_table_integration_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cloud_watch_source_api import XAmzTargetAmazonCloudWatchSourceApiOrStr
from ..models.enums.x_amz_target_disassociate_source_from_s3_table_integration import (
    XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr,
)
from ..models.enums.x_amz_target_list_sources_for_s3_table_integration import (
    XAmzTargetListSourcesForS3TableIntegrationOrStr,
)
from ..server.server import Server


class SourceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SourceApiWithRawResponse(client, server, auth)

    def associate_source_to_s3_table_integration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSourceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a data source with an S3 Table Integration for query access in the 'logs' namespace. This enables
        querying log data using analytics engines that support Iceberg such as Amazon Athena, Amazon Redshift, and
        Apache Spark.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.associate_source_to_s3_table_integration(
                x_amz_target, request_options=request_options
            ),
        )

    def disassociate_source_from_s3_table_integration(
        self,
        x_amz_target: XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a data source from an S3 Table Integration, removing query access and deleting all associated
        data from the integration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_source_from_s3_table_integration(
                x_amz_target, request_options=request_options
            ),
        )

    def list_sources_for_s3_table_integration(
        self,
        x_amz_target: XAmzTargetListSourcesForS3TableIntegrationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of data source associations for a specified S3 Table Integration, showing which data sources
        are currently associated for query access.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_sources_for_s3_table_integration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SourceApiWithRawResponse:
        return self._with_raw_response


class AsyncSourceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSourceApiWithRawResponse(client, server, auth)

    async def associate_source_to_s3_table_integration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSourceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a data source with an S3 Table Integration for query access in the 'logs' namespace. This enables
        querying log data using analytics engines that support Iceberg such as Amazon Athena, Amazon Redshift, and
        Apache Spark.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_source_to_s3_table_integration(
                x_amz_target, request_options=request_options
            ),
        )

    async def disassociate_source_from_s3_table_integration(
        self,
        x_amz_target: XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a data source from an S3 Table Integration, removing query access and deleting all associated
        data from the integration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_source_from_s3_table_integration(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_sources_for_s3_table_integration(
        self,
        x_amz_target: XAmzTargetListSourcesForS3TableIntegrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of data source associations for a specified S3 Table Integration, showing which data sources
        are currently associated for query access.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ResourceNotFoundException; ThrottlingException; ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_sources_for_s3_table_integration(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSourceApiWithRawResponse:
        return self._with_raw_response


class SourceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_source_to_s3_table_integration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSourceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateSourceToS3TableIntegrationErrorBody]:
        """Associates a data source with an S3 Table Integration for query access in the 'logs' namespace. This enables
        querying log data using analytics engines that support Iceberg such as Amazon Athena, Amazon Redshift, and
        Apache Spark.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateSourceToS3TableIntegration"),
            headers=[
                param[XAmzTargetAmazonCloudWatchSourceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_source_to_s3_table_integration_error_mapper,
            request_options=request_options,
        )

    def disassociate_source_from_s3_table_integration(
        self,
        x_amz_target: XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateSourceFromS3TableIntegrationErrorBody]:
        """Disassociates a data source from an S3 Table Integration, removing query access and deleting all associated
        data from the integration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateSourceFromS3TableIntegration"),
            headers=[
                param[XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_source_from_s3_table_integration_error_mapper,
            request_options=request_options,
        )

    def list_sources_for_s3_table_integration(
        self,
        x_amz_target: XAmzTargetListSourcesForS3TableIntegrationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSourcesForS3TableIntegrationErrorBody]:
        """Returns a list of data source associations for a specified S3 Table Integration, showing which data sources
        are currently associated for query access.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSourcesForS3TableIntegration"),
            headers=[
                param[XAmzTargetListSourcesForS3TableIntegrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_sources_for_s3_table_integration_error_mapper,
            request_options=request_options,
        )


class AsyncSourceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_source_to_s3_table_integration(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchSourceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateSourceToS3TableIntegrationErrorBody]:
        """Associates a data source with an S3 Table Integration for query access in the 'logs' namespace. This enables
        querying log data using analytics engines that support Iceberg such as Amazon Athena, Amazon Redshift, and
        Apache Spark.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateSourceToS3TableIntegration"),
            headers=[
                param[XAmzTargetAmazonCloudWatchSourceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_source_to_s3_table_integration_error_mapper,
            request_options=request_options,
        )

    async def disassociate_source_from_s3_table_integration(
        self,
        x_amz_target: XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateSourceFromS3TableIntegrationErrorBody]:
        """Disassociates a data source from an S3 Table Integration, removing query access and deleting all associated
        data from the integration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateSourceFromS3TableIntegration"),
            headers=[
                param[XAmzTargetDisassociateSourceFromS3TableIntegrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_source_from_s3_table_integration_error_mapper,
            request_options=request_options,
        )

    async def list_sources_for_s3_table_integration(
        self,
        x_amz_target: XAmzTargetListSourcesForS3TableIntegrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSourcesForS3TableIntegrationErrorBody]:
        """Returns a list of data source associations for a specified S3 Table Integration, showing which data sources
        are currently associated for query access.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSourcesForS3TableIntegration"),
            headers=[
                param[XAmzTargetListSourcesForS3TableIntegrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_sources_for_s3_table_integration_error_mapper,
            request_options=request_options,
        )
