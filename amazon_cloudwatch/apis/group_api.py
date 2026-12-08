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
from ..errors.create_group_error import CreateGroupErrorBody, create_group_error_mapper
from ..errors.delete_group_error import DeleteGroupErrorBody, delete_group_error_mapper
from ..errors.get_group_error import GetGroupErrorBody, get_group_error_mapper
from ..errors.list_associated_groups_error import ListAssociatedGroupsErrorBody, list_associated_groups_error_mapper
from ..errors.list_groups_error import ListGroupsErrorBody, list_groups_error_mapper
from ..models.create_group_response import CreateGroupResponse
from ..models.get_group_response import GetGroupResponse
from ..models.group_request import GroupRequest, GroupRequestDict
from ..models.groups_request import GroupsRequest, GroupsRequestDict
from ..models.list_associated_groups_response import ListAssociatedGroupsResponse
from ..models.list_groups_response import ListGroupsResponse
from ..models.resource_groups_request import ResourceGroupsRequest, ResourceGroupsRequestDict
from ..server.server import Server


class GroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GroupApiWithRawResponse(client, server, auth)

    def create_group(
        self,
        *,
        body: GroupRequest | GroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGroupResponse:
        """Creates a group which you can use to associate canaries with each other, including cross-Region canaries.
        Using groups can help you with managing and automating your canaries, and you can also view aggregated run
        results and statistics for all canaries in a group. Groups are global resources. When you create a group, it is
        replicated across Amazon Web Services Regions, and you can view it and add canaries to it from any Region.
        Although the group ARN format reflects the Region name where it was created, a group is not constrained to any
        Region. This means that you can put canaries from multiple Regions into the same group, and then use that group
        to view and manage all of those canaries in a single view. Groups are supported in all Regions except the
        Regions that are disabled by default. For more information about these Regions, see Enabling a Region. Each
        group can contain as many as 10 canaries. You can have as many as 20 groups in your account. Any single canary
        can be a member of up to 10 groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``SyntheticsValidationException | SyntheticsServiceQuotaExceededException |
                ConflictException | SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_group(body=body, request_options=request_options))

    def delete_group(
        self, group_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a group. The group doesn't need to be empty to be deleted. If there are canaries in the group, they
        are not deleted when you delete the group. Groups are a global resource that appear in all Regions, but the
        request to delete a group must be made from its home Region. You can find the home Region of a group within its
        ARN.

        Args:
            group_identifier: Specifies which group to delete. You can specify the group name, the ARN, or the group ID
                as the GroupIdentifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_group(group_identifier, request_options=request_options))

    def get_group(
        self, group_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGroupResponse:
        """Returns information about one group. Groups are a global resource, so you can use this operation from any
        Region.

        Args:
            group_identifier: Specifies the group to return information for. You can specify the group name, the ARN, or
                the group ID as the GroupIdentifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_group(group_identifier, request_options=request_options))

    def list_associated_groups(
        self,
        resource_arn: str,
        *,
        body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssociatedGroupsResponse:
        """Returns a list of the groups that the specified canary is associated with. The canary that you specify must
        be in the current Region.

        Args:
            resource_arn: The ARN of the canary that you want to view groups for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``SyntheticsValidationException | SyntheticsResourceNotFoundException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_associated_groups(resource_arn, body=body, request_options=request_options)
        )

    def list_groups(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroupsResponse:
        """Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from
        all Regions are returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_groups(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> GroupApiWithRawResponse:
        return self._with_raw_response


class AsyncGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGroupApiWithRawResponse(client, server, auth)

    async def create_group(
        self,
        *,
        body: GroupRequest | GroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGroupResponse:
        """Creates a group which you can use to associate canaries with each other, including cross-Region canaries.
        Using groups can help you with managing and automating your canaries, and you can also view aggregated run
        results and statistics for all canaries in a group. Groups are global resources. When you create a group, it is
        replicated across Amazon Web Services Regions, and you can view it and add canaries to it from any Region.
        Although the group ARN format reflects the Region name where it was created, a group is not constrained to any
        Region. This means that you can put canaries from multiple Regions into the same group, and then use that group
        to view and manage all of those canaries in a single view. Groups are supported in all Regions except the
        Regions that are disabled by default. For more information about these Regions, see Enabling a Region. Each
        group can contain as many as 10 canaries. You can have as many as 20 groups in your account. Any single canary
        can be a member of up to 10 groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``SyntheticsValidationException | SyntheticsServiceQuotaExceededException |
                ConflictException | SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_group(body=body, request_options=request_options))

    async def delete_group(
        self, group_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a group. The group doesn't need to be empty to be deleted. If there are canaries in the group, they
        are not deleted when you delete the group. Groups are a global resource that appear in all Regions, but the
        request to delete a group must be made from its home Region. You can find the home Region of a group within its
        ARN.

        Args:
            group_identifier: Specifies which group to delete. You can specify the group name, the ARN, or the group ID
                as the GroupIdentifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_group(group_identifier, request_options=request_options))

    async def get_group(
        self, group_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGroupResponse:
        """Returns information about one group. Groups are a global resource, so you can use this operation from any
        Region.

        Args:
            group_identifier: Specifies the group to return information for. You can specify the group name, the ARN, or
                the group ID as the GroupIdentifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_group(group_identifier, request_options=request_options))

    async def list_associated_groups(
        self,
        resource_arn: str,
        *,
        body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssociatedGroupsResponse:
        """Returns a list of the groups that the specified canary is associated with. The canary that you specify must
        be in the current Region.

        Args:
            resource_arn: The ARN of the canary that you want to view groups for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``SyntheticsValidationException | SyntheticsResourceNotFoundException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_associated_groups(
                resource_arn, body=body, request_options=request_options
            ),
        )

    async def list_groups(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroupsResponse:
        """Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from
        all Regions are returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_groups(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGroupApiWithRawResponse:
        return self._with_raw_response


class GroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_group(
        self,
        *,
        body: GroupRequest | GroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupResponse, CreateGroupErrorBody]:
        """Creates a group which you can use to associate canaries with each other, including cross-Region canaries.
        Using groups can help you with managing and automating your canaries, and you can also view aggregated run
        results and statistics for all canaries in a group. Groups are global resources. When you create a group, it is
        replicated across Amazon Web Services Regions, and you can view it and add canaries to it from any Region.
        Although the group ARN format reflects the Region name where it was created, a group is not constrained to any
        Region. This means that you can put canaries from multiple Regions into the same group, and then use that group
        to view and manage all of those canaries in a single view. Groups are supported in all Regions except the
        Regions that are disabled by default. For more information about these Regions, see Enabling a Region. Each
        group can contain as many as 10 canaries. You can have as many as 20 groups in your account. Any single canary
        can be a member of up to 10 groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/group"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupRequest | GroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGroupResponse],
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    def delete_group(
        self, group_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGroupErrorBody]:
        """Deletes a group. The group doesn't need to be empty to be deleted. If there are canaries in the group, they
        are not deleted when you delete the group. Groups are a global resource that appear in all Regions, but the
        request to delete a group must be made from its home Region. You can find the home Region of a group within its
        ARN.

        Args:
            group_identifier: Specifies which group to delete. You can specify the group name, the ARN, or the group ID
                as the GroupIdentifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/group/{GroupIdentifier}"),
            path_params=[param[str]("GroupIdentifier", group_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    def get_group(
        self, group_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupResponse, GetGroupErrorBody]:
        """Returns information about one group. Groups are a global resource, so you can use this operation from any
        Region.

        Args:
            group_identifier: Specifies the group to return information for. You can specify the group name, the ARN, or
                the group ID as the GroupIdentifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/group/{GroupIdentifier}"),
            path_params=[param[str]("GroupIdentifier", group_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGroupResponse],
            error_mapper=get_group_error_mapper,
            request_options=request_options,
        )

    def list_associated_groups(
        self,
        resource_arn: str,
        *,
        body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssociatedGroupsResponse, ListAssociatedGroupsErrorBody]:
        """Returns a list of the groups that the specified canary is associated with. The canary that you specify must
        be in the current Region.

        Args:
            resource_arn: The ARN of the canary that you want to view groups for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/resource/{ResourceArn}/groups"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceGroupsRequest | ResourceGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssociatedGroupsResponse],
            error_mapper=list_associated_groups_error_mapper,
            request_options=request_options,
        )

    def list_groups(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsResponse, ListGroupsErrorBody]:
        """Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from
        all Regions are returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsRequest | GroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroupsResponse],
            error_mapper=list_groups_error_mapper,
            request_options=request_options,
        )


class AsyncGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_group(
        self,
        *,
        body: GroupRequest | GroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupResponse, CreateGroupErrorBody]:
        """Creates a group which you can use to associate canaries with each other, including cross-Region canaries.
        Using groups can help you with managing and automating your canaries, and you can also view aggregated run
        results and statistics for all canaries in a group. Groups are global resources. When you create a group, it is
        replicated across Amazon Web Services Regions, and you can view it and add canaries to it from any Region.
        Although the group ARN format reflects the Region name where it was created, a group is not constrained to any
        Region. This means that you can put canaries from multiple Regions into the same group, and then use that group
        to view and manage all of those canaries in a single view. Groups are supported in all Regions except the
        Regions that are disabled by default. For more information about these Regions, see Enabling a Region. Each
        group can contain as many as 10 canaries. You can have as many as 20 groups in your account. Any single canary
        can be a member of up to 10 groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/group"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupRequest | GroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGroupResponse],
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    async def delete_group(
        self, group_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGroupErrorBody]:
        """Deletes a group. The group doesn't need to be empty to be deleted. If there are canaries in the group, they
        are not deleted when you delete the group. Groups are a global resource that appear in all Regions, but the
        request to delete a group must be made from its home Region. You can find the home Region of a group within its
        ARN.

        Args:
            group_identifier: Specifies which group to delete. You can specify the group name, the ARN, or the group ID
                as the GroupIdentifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/group/{GroupIdentifier}"),
            path_params=[param[str]("GroupIdentifier", group_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    async def get_group(
        self, group_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupResponse, GetGroupErrorBody]:
        """Returns information about one group. Groups are a global resource, so you can use this operation from any
        Region.

        Args:
            group_identifier: Specifies the group to return information for. You can specify the group name, the ARN, or
                the group ID as the GroupIdentifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/group/{GroupIdentifier}"),
            path_params=[param[str]("GroupIdentifier", group_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGroupResponse],
            error_mapper=get_group_error_mapper,
            request_options=request_options,
        )

    async def list_associated_groups(
        self,
        resource_arn: str,
        *,
        body: ResourceGroupsRequest | ResourceGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssociatedGroupsResponse, ListAssociatedGroupsErrorBody]:
        """Returns a list of the groups that the specified canary is associated with. The canary that you specify must
        be in the current Region.

        Args:
            resource_arn: The ARN of the canary that you want to view groups for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/resource/{ResourceArn}/groups"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceGroupsRequest | ResourceGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssociatedGroupsResponse],
            error_mapper=list_associated_groups_error_mapper,
            request_options=request_options,
        )

    async def list_groups(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsResponse, ListGroupsErrorBody]:
        """Returns a list of all groups in the account, displaying their names, unique IDs, and ARNs. The groups from
        all Regions are returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsRequest | GroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroupsResponse],
            error_mapper=list_groups_error_mapper,
            request_options=request_options,
        )
