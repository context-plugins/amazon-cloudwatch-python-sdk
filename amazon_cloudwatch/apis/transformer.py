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
from ..errors.delete_transformer_error import DeleteTransformerErrorBody, delete_transformer_error_mapper
from ..errors.get_transformer_error import GetTransformerErrorBody, get_transformer_error_mapper
from ..errors.put_transformer_error import PutTransformerErrorBody, put_transformer_error_mapper
from ..errors.test_transformer_error import TestTransformerErrorBody, test_transformer_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_watch_transformer_api import XAmzTargetAmazonCloudWatchTransformerApiOrStr
from ..models.enums.x_amz_target_get_transformer import XAmzTargetGetTransformerOrStr
from ..models.enums.x_amz_target_put_transformer import XAmzTargetPutTransformerOrStr
from ..models.enums.x_amz_target_test_transformer import XAmzTargetTestTransformerOrStr
from ..server.server import Server


class Transformer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransformerWithRawResponse(client, server, auth)

    def delete_transformer(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchTransformerApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the log transformer for the specified log group. As soon as you do this, the transformation of
        incoming log events according to that transformer stops. If this account has an account-level transformer that
        applies to this log group, the log group begins using that account-level transformer when this log-group level
        transformer is deleted. After you delete a transformer, be sure to edit any metric filters or subscription
        filters that relied on the transformed versions of the log events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_transformer(x_amz_target, request_options=request_options))

    def get_transformer(
        self, x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the information about the log transformer associated with this log group. This operation returns data
        only for transformers created at the log group level. To get information for an account-level transformer, use
        DescribeAccountPolicies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_transformer(x_amz_target, request_options=request_options))

    def put_transformer(
        self, x_amz_target: XAmzTargetPutTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a log transformer for a single log group. You use log transformers to transform log events
        into a different format, making them easier for you to process and analyze. You can also transform logs from
        different sources into standardized formats that contains relevant, source-specific information. After you have
        created a transformer, CloudWatch Logs performs the transformations at the time of log ingestion. You can then
        refer to the transformed versions of the logs during operations such as querying with CloudWatch Logs Insights
        or creating metric filters or subscription filers. You can also use a transformer to copy metadata from metadata
        keys into the log events themselves. This metadata can include log group name, log stream name, account ID and
        Region. A transformer for a log group is a series of processors, where each processor applies one type of
        transformation to the log events ingested into this log group. The processors work one after another, in the
        order that you list them, like a pipeline. For more information about the available processors to use in a
        transformer, see Processors that you can use. Having log events in standardized format enables visibi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException; LimitExceededException;
                OperationAbortedException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_transformer(x_amz_target, request_options=request_options))

    def test_transformer(
        self, x_amz_target: XAmzTargetTestTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Use this operation to test a log transformer. You enter the transformer configuration and a set of log events
        to test with. The operation responds with an array that includes the original log events and the transformed
        versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.test_transformer(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TransformerWithRawResponse:
        return self._with_raw_response


class AsyncTransformer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransformerWithRawResponse(client, server, auth)

    async def delete_transformer(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchTransformerApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the log transformer for the specified log group. As soon as you do this, the transformation of
        incoming log events according to that transformer stops. If this account has an account-level transformer that
        applies to this log group, the log group begins using that account-level transformer when this log-group level
        transformer is deleted. After you delete a transformer, be sure to edit any metric filters or subscription
        filters that relied on the transformed versions of the log events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_transformer(x_amz_target, request_options=request_options))

    async def get_transformer(
        self, x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the information about the log transformer associated with this log group. This operation returns data
        only for transformers created at the log group level. To get information for an account-level transformer, use
        DescribeAccountPolicies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_transformer(x_amz_target, request_options=request_options))

    async def put_transformer(
        self, x_amz_target: XAmzTargetPutTransformerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a log transformer for a single log group. You use log transformers to transform log events
        into a different format, making them easier for you to process and analyze. You can also transform logs from
        different sources into standardized formats that contains relevant, source-specific information. After you have
        created a transformer, CloudWatch Logs performs the transformations at the time of log ingestion. You can then
        refer to the transformed versions of the logs during operations such as querying with CloudWatch Logs Insights
        or creating metric filters or subscription filers. You can also use a transformer to copy metadata from metadata
        keys into the log events themselves. This metadata can include log group name, log stream name, account ID and
        Region. A transformer for a log group is a series of processors, where each processor applies one type of
        transformation to the log events ingested into this log group. The processors work one after another, in the
        order that you list them, like a pipeline. For more information about the available processors to use in a
        transformer, see Processors that you can use. Having log events in standardized format enables visibi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException; LimitExceededException;
                OperationAbortedException; ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.put_transformer(x_amz_target, request_options=request_options))

    async def test_transformer(
        self, x_amz_target: XAmzTargetTestTransformerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Use this operation to test a log transformer. You enter the transformer configuration and a set of log events
        to test with. The operation responds with an array that includes the original log events and the transformed
        versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidOperationException; InvalidParameterException ServiceUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.test_transformer(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTransformerWithRawResponse:
        return self._with_raw_response


class TransformerWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_transformer(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchTransformerApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTransformerErrorBody]:
        """Deletes the log transformer for the specified log group. As soon as you do this, the transformation of
        incoming log events according to that transformer stops. If this account has an account-level transformer that
        applies to this log group, the log group begins using that account-level transformer when this log-group level
        transformer is deleted. After you delete a transformer, be sure to edit any metric filters or subscription
        filters that relied on the transformed versions of the log events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTransformer"),
            headers=[
                param[XAmzTargetAmazonCloudWatchTransformerApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_transformer_error_mapper,
            request_options=request_options,
        )

    def get_transformer(
        self, x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTransformerErrorBody]:
        """Returns the information about the log transformer associated with this log group. This operation returns data
        only for transformers created at the log group level. To get information for an account-level transformer, use
        DescribeAccountPolicies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTransformer"),
            headers=[
                param[XAmzTargetGetTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_transformer_error_mapper,
            request_options=request_options,
        )

    def put_transformer(
        self, x_amz_target: XAmzTargetPutTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutTransformerErrorBody]:
        """Creates or updates a log transformer for a single log group. You use log transformers to transform log events
        into a different format, making them easier for you to process and analyze. You can also transform logs from
        different sources into standardized formats that contains relevant, source-specific information. After you have
        created a transformer, CloudWatch Logs performs the transformations at the time of log ingestion. You can then
        refer to the transformed versions of the logs during operations such as querying with CloudWatch Logs Insights
        or creating metric filters or subscription filers. You can also use a transformer to copy metadata from metadata
        keys into the log events themselves. This metadata can include log group name, log stream name, account ID and
        Region. A transformer for a log group is a series of processors, where each processor applies one type of
        transformation to the log events ingested into this log group. The processors work one after another, in the
        order that you list them, like a pipeline. For more information about the available processors to use in a
        transformer, see Processors that you can use. Having log events in standardized format enables visibi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutTransformer"),
            headers=[
                param[XAmzTargetPutTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_transformer_error_mapper,
            request_options=request_options,
        )

    def test_transformer(
        self, x_amz_target: XAmzTargetTestTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestTransformerErrorBody]:
        """Use this operation to test a log transformer. You enter the transformer configuration and a set of log events
        to test with. The operation responds with an array that includes the original log events and the transformed
        versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestTransformer"),
            headers=[
                param[XAmzTargetTestTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_transformer_error_mapper,
            request_options=request_options,
        )


class AsyncTransformerWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_transformer(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchTransformerApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTransformerErrorBody]:
        """Deletes the log transformer for the specified log group. As soon as you do this, the transformation of
        incoming log events according to that transformer stops. If this account has an account-level transformer that
        applies to this log group, the log group begins using that account-level transformer when this log-group level
        transformer is deleted. After you delete a transformer, be sure to edit any metric filters or subscription
        filters that relied on the transformed versions of the log events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTransformer"),
            headers=[
                param[XAmzTargetAmazonCloudWatchTransformerApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_transformer_error_mapper,
            request_options=request_options,
        )

    async def get_transformer(
        self, x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTransformerErrorBody]:
        """Returns the information about the log transformer associated with this log group. This operation returns data
        only for transformers created at the log group level. To get information for an account-level transformer, use
        DescribeAccountPolicies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTransformer"),
            headers=[
                param[XAmzTargetGetTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_transformer_error_mapper,
            request_options=request_options,
        )

    async def put_transformer(
        self, x_amz_target: XAmzTargetPutTransformerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutTransformerErrorBody]:
        """Creates or updates a log transformer for a single log group. You use log transformers to transform log events
        into a different format, making them easier for you to process and analyze. You can also transform logs from
        different sources into standardized formats that contains relevant, source-specific information. After you have
        created a transformer, CloudWatch Logs performs the transformations at the time of log ingestion. You can then
        refer to the transformed versions of the logs during operations such as querying with CloudWatch Logs Insights
        or creating metric filters or subscription filers. You can also use a transformer to copy metadata from metadata
        keys into the log events themselves. This metadata can include log group name, log stream name, account ID and
        Region. A transformer for a log group is a series of processors, where each processor applies one type of
        transformation to the log events ingested into this log group. The processors work one after another, in the
        order that you list them, like a pipeline. For more information about the available processors to use in a
        transformer, see Processors that you can use. Having log events in standardized format enables visibi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutTransformer"),
            headers=[
                param[XAmzTargetPutTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_transformer_error_mapper,
            request_options=request_options,
        )

    async def test_transformer(
        self, x_amz_target: XAmzTargetTestTransformerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestTransformerErrorBody]:
        """Use this operation to test a log transformer. You enter the transformer configuration and a set of log events
        to test with. The operation responds with an array that includes the original log events and the transformed
        versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestTransformer"),
            headers=[
                param[XAmzTargetTestTransformerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_transformer_error_mapper,
            request_options=request_options,
        )
