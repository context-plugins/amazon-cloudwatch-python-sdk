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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_resource_policy_error import DeleteResourcePolicyErrorBody, delete_resource_policy_error_mapper
from ..errors.get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from ..errors.put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from ..models.appmonitor_policy_request import AppmonitorPolicyRequest, AppmonitorPolicyRequestDict
from ..models.delete_resource_policy_response import DeleteResourcePolicyResponse
from ..models.get_resource_policy_response import GetResourcePolicyResponse
from ..models.rum_put_resource_policy_response import RumPutResourcePolicyResponse
from ..server.server import Server


class PolicyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolicyApiWithRawResponse(client, server, auth)

    def delete_resource_policy(
        self, name: str, *, policy_revision_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteResourcePolicyResponse:
        """Removes the association of a resource-based policy from an app monitor.

        Args:
            name: The app monitor that you want to remove the resource policy from.
            policy_revision_id: Specifies a specific policy revision to delete. Provide a PolicyRevisionId to ensure an
                atomic delete operation. If the revision ID that you provide doesn't match the latest policy revision
                ID, the request will be rejected with an InvalidPolicyRevisionIdException error.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException InvalidPolicyRevisionIdException;
                ValidationException PolicyNotFoundException; ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidPolicyRevisionIdException | RumAccessDeniedException | PolicyNotFoundException |
                RumConflictException | ThrottlingException | RumInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_resource_policy(
                name, policy_revision_id=policy_revision_id, request_options=request_options
            ),
        )

    def get_resource_policy(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetResourcePolicyResponse:
        """Use this operation to retrieve information about a resource-based policy that is attached to an app monitor.

        Args:
            name: The name of the app monitor that is associated with the resource-based policy that you want to view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException PolicyNotFoundException;
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RumValidationException
                | RumAccessDeniedException | PolicyNotFoundException | RumConflictException | ThrottlingException |
                RumInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_resource_policy(name, request_options=request_options))

    def put_resource_policy(
        self,
        name: str,
        *,
        body: AppmonitorPolicyRequest | AppmonitorPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RumPutResourcePolicyResponse:
        """Use this operation to assign a resource-based policy to a CloudWatch RUM app monitor to control access to it.
        Each app monitor can have one resource-based policy. The maximum size of the policy is 4 KB. To learn more about
        using resource policies with RUM, see Using resource-based policies with CloudWatch RUM.

        Args:
            name: The name of the app monitor that you want to apply this resource-based policy to. To find the names of
                your app monitors, you can use the ListAppMonitors operation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException InvalidPolicyRevisionIdException;
                MalformedPolicyDocumentException; PolicySizeLimitExceededException; ValidationException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidPolicyRevisionIdException |
                RumAccessDeniedException | RumResourceNotFoundException | RumConflictException | ThrottlingException |
                RumInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.put_resource_policy(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PolicyApiWithRawResponse:
        return self._with_raw_response


class AsyncPolicyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolicyApiWithRawResponse(client, server, auth)

    async def delete_resource_policy(
        self,
        name: str,
        *,
        policy_revision_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteResourcePolicyResponse:
        """Removes the association of a resource-based policy from an app monitor.

        Args:
            name: The app monitor that you want to remove the resource policy from.
            policy_revision_id: Specifies a specific policy revision to delete. Provide a PolicyRevisionId to ensure an
                atomic delete operation. If the revision ID that you provide doesn't match the latest policy revision
                ID, the request will be rejected with an InvalidPolicyRevisionIdException error.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException InvalidPolicyRevisionIdException;
                ValidationException PolicyNotFoundException; ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidPolicyRevisionIdException | RumAccessDeniedException | PolicyNotFoundException |
                RumConflictException | ThrottlingException | RumInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_policy(
                name, policy_revision_id=policy_revision_id, request_options=request_options
            ),
        )

    async def get_resource_policy(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetResourcePolicyResponse:
        """Use this operation to retrieve information about a resource-based policy that is attached to an app monitor.

        Args:
            name: The name of the app monitor that is associated with the resource-based policy that you want to view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException PolicyNotFoundException;
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RumValidationException
                | RumAccessDeniedException | PolicyNotFoundException | RumConflictException | ThrottlingException |
                RumInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_resource_policy(name, request_options=request_options))

    async def put_resource_policy(
        self,
        name: str,
        *,
        body: AppmonitorPolicyRequest | AppmonitorPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RumPutResourcePolicyResponse:
        """Use this operation to assign a resource-based policy to a CloudWatch RUM app monitor to control access to it.
        Each app monitor can have one resource-based policy. The maximum size of the policy is 4 KB. To learn more about
        using resource policies with RUM, see Using resource-based policies with CloudWatch RUM.

        Args:
            name: The name of the app monitor that you want to apply this resource-based policy to. To find the names of
                your app monitors, you can use the ListAppMonitors operation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException InvalidPolicyRevisionIdException;
                MalformedPolicyDocumentException; PolicySizeLimitExceededException; ValidationException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidPolicyRevisionIdException |
                RumAccessDeniedException | RumResourceNotFoundException | RumConflictException | ThrottlingException |
                RumInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_resource_policy(name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPolicyApiWithRawResponse:
        return self._with_raw_response


class PolicyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_resource_policy(
        self, name: str, *, policy_revision_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteResourcePolicyResponse, DeleteResourcePolicyErrorBody]:
        """Removes the association of a resource-based policy from an app monitor.

        Args:
            name: The app monitor that you want to remove the resource policy from.
            policy_revision_id: Specifies a specific policy revision to delete. Provide a PolicyRevisionId to ensure an
                atomic delete operation. If the revision ID that you provide doesn't match the latest policy revision
                ID, the request will be rejected with an InvalidPolicyRevisionIdException error.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}/policy"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("policyRevisionId", policy_revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteResourcePolicyResponse],
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    def get_resource_policy(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]:
        """Use this operation to retrieve information about a resource-based policy that is attached to an app monitor.

        Args:
            name: The name of the app monitor that is associated with the resource-based policy that you want to view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}/policy"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourcePolicyResponse],
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    def put_resource_policy(
        self,
        name: str,
        *,
        body: AppmonitorPolicyRequest | AppmonitorPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RumPutResourcePolicyResponse, PutResourcePolicyErrorBody]:
        """Use this operation to assign a resource-based policy to a CloudWatch RUM app monitor to control access to it.
        Each app monitor can have one resource-based policy. The maximum size of the policy is 4 KB. To learn more about
        using resource policies with RUM, see Using resource-based policies with CloudWatch RUM.

        Args:
            name: The name of the app monitor that you want to apply this resource-based policy to. To find the names of
                your app monitors, you can use the ListAppMonitors operation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}/policy"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorPolicyRequest | AppmonitorPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RumPutResourcePolicyResponse],
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_resource_policy(
        self,
        name: str,
        *,
        policy_revision_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteResourcePolicyResponse, DeleteResourcePolicyErrorBody]:
        """Removes the association of a resource-based policy from an app monitor.

        Args:
            name: The app monitor that you want to remove the resource policy from.
            policy_revision_id: Specifies a specific policy revision to delete. Provide a PolicyRevisionId to ensure an
                atomic delete operation. If the revision ID that you provide doesn't match the latest policy revision
                ID, the request will be rejected with an InvalidPolicyRevisionIdException error.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}/policy"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("policyRevisionId", policy_revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteResourcePolicyResponse],
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def get_resource_policy(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]:
        """Use this operation to retrieve information about a resource-based policy that is attached to an app monitor.

        Args:
            name: The name of the app monitor that is associated with the resource-based policy that you want to view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}/policy"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourcePolicyResponse],
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def put_resource_policy(
        self,
        name: str,
        *,
        body: AppmonitorPolicyRequest | AppmonitorPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RumPutResourcePolicyResponse, PutResourcePolicyErrorBody]:
        """Use this operation to assign a resource-based policy to a CloudWatch RUM app monitor to control access to it.
        Each app monitor can have one resource-based policy. The maximum size of the policy is 4 KB. To learn more about
        using resource policies with RUM, see Using resource-based policies with CloudWatch RUM.

        Args:
            name: The name of the app monitor that you want to apply this resource-based policy to. To find the names of
                your app monitors, you can use the ListAppMonitors operation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_cloud_watch_appmonitor_api("/appmonitor/{Name}/policy"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppmonitorPolicyRequest | AppmonitorPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RumPutResourcePolicyResponse],
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )
