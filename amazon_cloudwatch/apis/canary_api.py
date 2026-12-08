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
from ..errors.create_canary_error import CreateCanaryErrorBody, create_canary_error_mapper
from ..errors.delete_canary_error import DeleteCanaryErrorBody, delete_canary_error_mapper
from ..errors.describe_canaries_error import DescribeCanariesErrorBody, describe_canaries_error_mapper
from ..errors.describe_canaries_last_run_error import (
    DescribeCanariesLastRunErrorBody,
    describe_canaries_last_run_error_mapper,
)
from ..errors.get_canary_error import GetCanaryErrorBody, get_canary_error_mapper
from ..errors.update_canary_error import UpdateCanaryErrorBody, update_canary_error_mapper
from ..models.canaries_last_run_request import CanariesLastRunRequest, CanariesLastRunRequestDict
from ..models.canaries_request import CanariesRequest, CanariesRequestDict
from ..models.canary_request import CanaryRequest, CanaryRequestDict
from ..models.canary_request_update_canary import CanaryRequestUpdateCanary, CanaryRequestUpdateCanaryDict
from ..models.create_canary_response import CreateCanaryResponse
from ..models.describe_canaries_last_run_response import DescribeCanariesLastRunResponse
from ..models.describe_canaries_response import DescribeCanariesResponse
from ..models.get_canary_response import GetCanaryResponse
from ..server.server import Server


class CanaryApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CanaryApiWithRawResponse(client, server, auth)

    def create_canary(
        self,
        *,
        body: CanaryRequest | CanaryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCanaryResponse:
        """Creates a canary. Canaries are scripts that monitor your endpoints and APIs from the outside-in. Canaries
        help you check the availability and latency of your web services and troubleshoot anomalies by investigating
        load time data, screenshots of the UI, logs, and metrics. You can set up a canary to run continuously or just
        once. Do not use CreateCanary to modify an existing canary. Use UpdateCanary instead. To create canaries, you
        must have the CloudWatchSyntheticsFullAccess policy. If you are creating a new IAM role for the canary, you also
        need the iam:CreateRole, iam:CreatePolicy and iam:AttachRolePolicy permissions. For more information, see
        Necessary Roles and Permissions. Do not include secrets or proprietary information in your canary names. The
        canary name makes up part of the Amazon Resource Name (ARN) for the canary, and the ARN is included in outbound
        calls over the internet. For more information, see Security Considerations for Synthetics Canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException RequestEntityTooLargeException ValidationException ``error`` is
                ``SyntheticsValidationException | RequestEntityTooLargeException | SyntheticsInternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_canary(body=body, request_options=request_options))

    def delete_canary(
        self, name: str, *, delete_lambda: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Permanently deletes the specified canary. If the canary's ProvisionedResourceCleanup field is set to
        AUTOMATIC or you specify DeleteLambda in this operation as true, CloudWatch Synthetics also deletes the Lambda
        functions and layers that are used by the canary. Other resources used and created by the canary are not
        automatically deleted. After you delete a canary, you should also delete the following: The CloudWatch alarms
        created for this canary. These alarms have a name of
        Synthetics-Alarm-first-198-characters-of-canary-name-canaryId-alarm number Amazon S3 objects and buckets, such
        as the canary's artifact location. IAM roles created for the canary. If they were created in the console, these
        roles have the name role/service-role/CloudWatchSyntheticsRole-First-21-Characters-of-CanaryName CloudWatch Logs
        log groups created for the canary. These logs groups have the name
        /aws/lambda/cwsyn-First-21-Characters-of-CanaryName Before you delete a canary, you might want to use GetCanary
        to display the information about this canary. Make note of the information returned by this operation so that
        you can delete these resources after you delete the canary.

        Args:
            name: The name of the canary that you want to delete. To find the names of your canaries, use
                DescribeCanaries.
            delete_lambda: Specifies whether to also delete the Lambda functions and layers used by this canary. The
                default is false. Your setting for this parameter is used only if the canary doesn't have AUTOMATIC for
                its ProvisionedResourceCleanup field. If that field is set to AUTOMATIC, then the Lambda functions and
                layers will be deleted when this canary is deleted. Type: Boolean
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_canary(name, delete_lambda=delete_lambda, request_options=request_options)
        )

    def describe_canaries(
        self,
        *,
        body: CanariesRequest | CanariesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeCanariesResponse:
        """This operation returns a list of the canaries in your account, along with full details about each canary.
        This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify
        the Names parameter, the operation is successful only if you have authorization to view all the canaries that
        you specify in your request. If you do not have permission to view any of the canaries, the request fails with a
        403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_canaries(body=body, request_options=request_options))

    def describe_canaries_last_run(
        self,
        *,
        body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeCanariesLastRunResponse:
        """Use this operation to see information from the most recent run of each canary that you have created. This
        operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the
        Names parameter, the operation is successful only if you have authorization to view all the canaries that you
        specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403
        response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_canaries_last_run(body=body, request_options=request_options))

    def get_canary(
        self, name: str, *, dry_run_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetCanaryResponse:
        """Retrieves complete information about one canary. You must specify the name of the canary that you want. To
        get a list of canaries and their names, use DescribeCanaries.

        Args:
            name: The name of the canary that you want details for.
            dry_run_id: The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve
                information about the dry run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_canary(name, dry_run_id=dry_run_id, request_options=request_options))

    def update_canary(
        self,
        name: str,
        *,
        body: CanaryRequestUpdateCanary | CanaryRequestUpdateCanaryDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the configuration of a canary that has already been created. For multibrowser canaries, you can add
        or remove browsers by updating the browserConfig list in the update call. For example: To add Firefox to a
        canary that currently uses Chrome, specify browserConfigs as [CHROME, FIREFOX] To remove Firefox and keep only
        Chrome, specify browserConfigs as [CHROME] You can't use this operation to update the tags of an existing
        canary. To change the tags of an existing canary, use TagResource. When you use the dryRunId field when updating
        a canary, the only other field you can provide is the Schedule. Adding any other field will thrown an exception.

        Args:
            name: The name of the canary that you want to update. To find the names of your canaries, use
                DescribeCanaries. You cannot change the name of a canary that has already been created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestEntityTooLargeException
                ResourceNotFoundException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsAccessDeniedException | SyntheticsResourceNotFoundException | ConflictException |
                RequestEntityTooLargeException | SyntheticsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_canary(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CanaryApiWithRawResponse:
        return self._with_raw_response


class AsyncCanaryApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCanaryApiWithRawResponse(client, server, auth)

    async def create_canary(
        self,
        *,
        body: CanaryRequest | CanaryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCanaryResponse:
        """Creates a canary. Canaries are scripts that monitor your endpoints and APIs from the outside-in. Canaries
        help you check the availability and latency of your web services and troubleshoot anomalies by investigating
        load time data, screenshots of the UI, logs, and metrics. You can set up a canary to run continuously or just
        once. Do not use CreateCanary to modify an existing canary. Use UpdateCanary instead. To create canaries, you
        must have the CloudWatchSyntheticsFullAccess policy. If you are creating a new IAM role for the canary, you also
        need the iam:CreateRole, iam:CreatePolicy and iam:AttachRolePolicy permissions. For more information, see
        Necessary Roles and Permissions. Do not include secrets or proprietary information in your canary names. The
        canary name makes up part of the Amazon Resource Name (ARN) for the canary, and the ARN is included in outbound
        calls over the internet. For more information, see Security Considerations for Synthetics Canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException RequestEntityTooLargeException ValidationException ``error`` is
                ``SyntheticsValidationException | RequestEntityTooLargeException | SyntheticsInternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_canary(body=body, request_options=request_options))

    async def delete_canary(
        self, name: str, *, delete_lambda: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Permanently deletes the specified canary. If the canary's ProvisionedResourceCleanup field is set to
        AUTOMATIC or you specify DeleteLambda in this operation as true, CloudWatch Synthetics also deletes the Lambda
        functions and layers that are used by the canary. Other resources used and created by the canary are not
        automatically deleted. After you delete a canary, you should also delete the following: The CloudWatch alarms
        created for this canary. These alarms have a name of
        Synthetics-Alarm-first-198-characters-of-canary-name-canaryId-alarm number Amazon S3 objects and buckets, such
        as the canary's artifact location. IAM roles created for the canary. If they were created in the console, these
        roles have the name role/service-role/CloudWatchSyntheticsRole-First-21-Characters-of-CanaryName CloudWatch Logs
        log groups created for the canary. These logs groups have the name
        /aws/lambda/cwsyn-First-21-Characters-of-CanaryName Before you delete a canary, you might want to use GetCanary
        to display the information about this canary. Make note of the information returned by this operation so that
        you can delete these resources after you delete the canary.

        Args:
            name: The name of the canary that you want to delete. To find the names of your canaries, use
                DescribeCanaries.
            delete_lambda: Specifies whether to also delete the Lambda functions and layers used by this canary. The
                default is false. Your setting for this parameter is used only if the canary doesn't have AUTOMATIC for
                its ProvisionedResourceCleanup field. If that field is set to AUTOMATIC, then the Lambda functions and
                layers will be deleted when this canary is deleted. Type: Boolean
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``SyntheticsValidationException | SyntheticsResourceNotFoundException | ConflictException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_canary(
                name, delete_lambda=delete_lambda, request_options=request_options
            ),
        )

    async def describe_canaries(
        self,
        *,
        body: CanariesRequest | CanariesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeCanariesResponse:
        """This operation returns a list of the canaries in your account, along with full details about each canary.
        This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify
        the Names parameter, the operation is successful only if you have authorization to view all the canaries that
        you specify in your request. If you do not have permission to view any of the canaries, the request fails with a
        403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_canaries(body=body, request_options=request_options))

    async def describe_canaries_last_run(
        self,
        *,
        body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeCanariesLastRunResponse:
        """Use this operation to see information from the most recent run of each canary that you have created. This
        operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the
        Names parameter, the operation is successful only if you have authorization to view all the canaries that you
        specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403
        response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_canaries_last_run(body=body, request_options=request_options)
        )

    async def get_canary(
        self, name: str, *, dry_run_id: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCanaryResponse:
        """Retrieves complete information about one canary. You must specify the name of the canary that you want. To
        get a list of canaries and their names, use DescribeCanaries.

        Args:
            name: The name of the canary that you want details for.
            dry_run_id: The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve
                information about the dry run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_canary(name, dry_run_id=dry_run_id, request_options=request_options)
        )

    async def update_canary(
        self,
        name: str,
        *,
        body: CanaryRequestUpdateCanary | CanaryRequestUpdateCanaryDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the configuration of a canary that has already been created. For multibrowser canaries, you can add
        or remove browsers by updating the browserConfig list in the update call. For example: To add Firefox to a
        canary that currently uses Chrome, specify browserConfigs as [CHROME, FIREFOX] To remove Firefox and keep only
        Chrome, specify browserConfigs as [CHROME] You can't use this operation to update the tags of an existing
        canary. To change the tags of an existing canary, use TagResource. When you use the dryRunId field when updating
        a canary, the only other field you can provide is the Schedule. Adding any other field will thrown an exception.

        Args:
            name: The name of the canary that you want to update. To find the names of your canaries, use
                DescribeCanaries. You cannot change the name of a canary that has already been created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestEntityTooLargeException
                ResourceNotFoundException ValidationException ``error`` is ``SyntheticsValidationException |
                SyntheticsAccessDeniedException | SyntheticsResourceNotFoundException | ConflictException |
                RequestEntityTooLargeException | SyntheticsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_canary(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCanaryApiWithRawResponse:
        return self._with_raw_response


class CanaryApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_canary(
        self,
        *,
        body: CanaryRequest | CanaryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCanaryResponse, CreateCanaryErrorBody]:
        """Creates a canary. Canaries are scripts that monitor your endpoints and APIs from the outside-in. Canaries
        help you check the availability and latency of your web services and troubleshoot anomalies by investigating
        load time data, screenshots of the UI, logs, and metrics. You can set up a canary to run continuously or just
        once. Do not use CreateCanary to modify an existing canary. Use UpdateCanary instead. To create canaries, you
        must have the CloudWatchSyntheticsFullAccess policy. If you are creating a new IAM role for the canary, you also
        need the iam:CreateRole, iam:CreatePolicy and iam:AttachRolePolicy permissions. For more information, see
        Necessary Roles and Permissions. Do not include secrets or proprietary information in your canary names. The
        canary name makes up part of the Amazon Resource Name (ARN) for the canary, and the ARN is included in outbound
        calls over the internet. For more information, see Security Considerations for Synthetics Canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanaryRequest | CanaryRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCanaryResponse],
            error_mapper=create_canary_error_mapper,
            request_options=request_options,
        )

    def delete_canary(
        self, name: str, *, delete_lambda: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCanaryErrorBody]:
        """Permanently deletes the specified canary. If the canary's ProvisionedResourceCleanup field is set to
        AUTOMATIC or you specify DeleteLambda in this operation as true, CloudWatch Synthetics also deletes the Lambda
        functions and layers that are used by the canary. Other resources used and created by the canary are not
        automatically deleted. After you delete a canary, you should also delete the following: The CloudWatch alarms
        created for this canary. These alarms have a name of
        Synthetics-Alarm-first-198-characters-of-canary-name-canaryId-alarm number Amazon S3 objects and buckets, such
        as the canary's artifact location. IAM roles created for the canary. If they were created in the console, these
        roles have the name role/service-role/CloudWatchSyntheticsRole-First-21-Characters-of-CanaryName CloudWatch Logs
        log groups created for the canary. These logs groups have the name
        /aws/lambda/cwsyn-First-21-Characters-of-CanaryName Before you delete a canary, you might want to use GetCanary
        to display the information about this canary. Make note of the information returned by this operation so that
        you can delete these resources after you delete the canary.

        Args:
            name: The name of the canary that you want to delete. To find the names of your canaries, use
                DescribeCanaries.
            delete_lambda: Specifies whether to also delete the Lambda functions and layers used by this canary. The
                default is false. Your setting for this parameter is used only if the canary doesn't have AUTOMATIC for
                its ProvisionedResourceCleanup field. If that field is set to AUTOMATIC, then the Lambda functions and
                layers will be deleted when this canary is deleted. Type: Boolean
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/canary/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[bool | None]("deleteLambda", delete_lambda)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_canary_error_mapper,
            request_options=request_options,
        )

    def describe_canaries(
        self,
        *,
        body: CanariesRequest | CanariesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCanariesResponse, DescribeCanariesErrorBody]:
        """This operation returns a list of the canaries in your account, along with full details about each canary.
        This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify
        the Names parameter, the operation is successful only if you have authorization to view all the canaries that
        you specify in your request. If you do not have permission to view any of the canaries, the request fails with a
        403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canaries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanariesRequest | CanariesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeCanariesResponse],
            error_mapper=describe_canaries_error_mapper,
            request_options=request_options,
        )

    def describe_canaries_last_run(
        self,
        *,
        body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCanariesLastRunResponse, DescribeCanariesLastRunErrorBody]:
        """Use this operation to see information from the most recent run of each canary that you have created. This
        operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the
        Names parameter, the operation is successful only if you have authorization to view all the canaries that you
        specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403
        response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canaries/last-run"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanariesLastRunRequest | CanariesLastRunRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeCanariesLastRunResponse],
            error_mapper=describe_canaries_last_run_error_mapper,
            request_options=request_options,
        )

    def get_canary(
        self, name: str, *, dry_run_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCanaryResponse, GetCanaryErrorBody]:
        """Retrieves complete information about one canary. You must specify the name of the canary that you want. To
        get a list of canaries and their names, use DescribeCanaries.

        Args:
            name: The name of the canary that you want details for.
            dry_run_id: The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve
                information about the dry run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/canary/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("dryRunId", dry_run_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCanaryResponse],
            error_mapper=get_canary_error_mapper,
            request_options=request_options,
        )

    def update_canary(
        self,
        name: str,
        *,
        body: CanaryRequestUpdateCanary | CanaryRequestUpdateCanaryDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCanaryErrorBody]:
        """Updates the configuration of a canary that has already been created. For multibrowser canaries, you can add
        or remove browsers by updating the browserConfig list in the update call. For example: To add Firefox to a
        canary that currently uses Chrome, specify browserConfigs as [CHROME, FIREFOX] To remove Firefox and keep only
        Chrome, specify browserConfigs as [CHROME] You can't use this operation to update the tags of an existing
        canary. To change the tags of an existing canary, use TagResource. When you use the dryRunId field when updating
        a canary, the only other field you can provide is the Schedule. Adding any other field will thrown an exception.

        Args:
            name: The name of the canary that you want to update. To find the names of your canaries, use
                DescribeCanaries. You cannot change the name of a canary that has already been created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/canary/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanaryRequestUpdateCanary | CanaryRequestUpdateCanaryDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_canary_error_mapper,
            request_options=request_options,
        )


class AsyncCanaryApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_canary(
        self,
        *,
        body: CanaryRequest | CanaryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCanaryResponse, CreateCanaryErrorBody]:
        """Creates a canary. Canaries are scripts that monitor your endpoints and APIs from the outside-in. Canaries
        help you check the availability and latency of your web services and troubleshoot anomalies by investigating
        load time data, screenshots of the UI, logs, and metrics. You can set up a canary to run continuously or just
        once. Do not use CreateCanary to modify an existing canary. Use UpdateCanary instead. To create canaries, you
        must have the CloudWatchSyntheticsFullAccess policy. If you are creating a new IAM role for the canary, you also
        need the iam:CreateRole, iam:CreatePolicy and iam:AttachRolePolicy permissions. For more information, see
        Necessary Roles and Permissions. Do not include secrets or proprietary information in your canary names. The
        canary name makes up part of the Amazon Resource Name (ARN) for the canary, and the ARN is included in outbound
        calls over the internet. For more information, see Security Considerations for Synthetics Canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canary"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanaryRequest | CanaryRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCanaryResponse],
            error_mapper=create_canary_error_mapper,
            request_options=request_options,
        )

    async def delete_canary(
        self, name: str, *, delete_lambda: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCanaryErrorBody]:
        """Permanently deletes the specified canary. If the canary's ProvisionedResourceCleanup field is set to
        AUTOMATIC or you specify DeleteLambda in this operation as true, CloudWatch Synthetics also deletes the Lambda
        functions and layers that are used by the canary. Other resources used and created by the canary are not
        automatically deleted. After you delete a canary, you should also delete the following: The CloudWatch alarms
        created for this canary. These alarms have a name of
        Synthetics-Alarm-first-198-characters-of-canary-name-canaryId-alarm number Amazon S3 objects and buckets, such
        as the canary's artifact location. IAM roles created for the canary. If they were created in the console, these
        roles have the name role/service-role/CloudWatchSyntheticsRole-First-21-Characters-of-CanaryName CloudWatch Logs
        log groups created for the canary. These logs groups have the name
        /aws/lambda/cwsyn-First-21-Characters-of-CanaryName Before you delete a canary, you might want to use GetCanary
        to display the information about this canary. Make note of the information returned by this operation so that
        you can delete these resources after you delete the canary.

        Args:
            name: The name of the canary that you want to delete. To find the names of your canaries, use
                DescribeCanaries.
            delete_lambda: Specifies whether to also delete the Lambda functions and layers used by this canary. The
                default is false. Your setting for this parameter is used only if the canary doesn't have AUTOMATIC for
                its ProvisionedResourceCleanup field. If that field is set to AUTOMATIC, then the Lambda functions and
                layers will be deleted when this canary is deleted. Type: Boolean
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/canary/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[bool | None]("deleteLambda", delete_lambda)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_canary_error_mapper,
            request_options=request_options,
        )

    async def describe_canaries(
        self,
        *,
        body: CanariesRequest | CanariesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCanariesResponse, DescribeCanariesErrorBody]:
        """This operation returns a list of the canaries in your account, along with full details about each canary.
        This operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify
        the Names parameter, the operation is successful only if you have authorization to view all the canaries that
        you specify in your request. If you do not have permission to view any of the canaries, the request fails with a
        403 response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canaries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanariesRequest | CanariesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeCanariesResponse],
            error_mapper=describe_canaries_error_mapper,
            request_options=request_options,
        )

    async def describe_canaries_last_run(
        self,
        *,
        body: CanariesLastRunRequest | CanariesLastRunRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCanariesLastRunResponse, DescribeCanariesLastRunErrorBody]:
        """Use this operation to see information from the most recent run of each canary that you have created. This
        operation supports resource-level authorization using an IAM policy and the Names parameter. If you specify the
        Names parameter, the operation is successful only if you have authorization to view all the canaries that you
        specify in your request. If you do not have permission to view any of the canaries, the request fails with a 403
        response. You are required to use the Names parameter if you are logged on to a user or role that has an IAM
        policy that restricts which canaries that you are allowed to view. For more information, see Limiting a user to
        viewing specific canaries.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/canaries/last-run"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanariesLastRunRequest | CanariesLastRunRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeCanariesLastRunResponse],
            error_mapper=describe_canaries_last_run_error_mapper,
            request_options=request_options,
        )

    async def get_canary(
        self, name: str, *, dry_run_id: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCanaryResponse, GetCanaryErrorBody]:
        """Retrieves complete information about one canary. You must specify the name of the canary that you want. To
        get a list of canaries and their names, use DescribeCanaries.

        Args:
            name: The name of the canary that you want details for.
            dry_run_id: The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve
                information about the dry run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/canary/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("dryRunId", dry_run_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCanaryResponse],
            error_mapper=get_canary_error_mapper,
            request_options=request_options,
        )

    async def update_canary(
        self,
        name: str,
        *,
        body: CanaryRequestUpdateCanary | CanaryRequestUpdateCanaryDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCanaryErrorBody]:
        """Updates the configuration of a canary that has already been created. For multibrowser canaries, you can add
        or remove browsers by updating the browserConfig list in the update call. For example: To add Firefox to a
        canary that currently uses Chrome, specify browserConfigs as [CHROME, FIREFOX] To remove Firefox and keep only
        Chrome, specify browserConfigs as [CHROME] You can't use this operation to update the tags of an existing
        canary. To change the tags of an existing canary, use TagResource. When you use the dryRunId field when updating
        a canary, the only other field you can provide is the Schedule. Adding any other field will thrown an exception.

        Args:
            name: The name of the canary that you want to update. To find the names of your canaries, use
                DescribeCanaries. You cannot change the name of a canary that has already been created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/canary/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CanaryRequestUpdateCanary | CanaryRequestUpdateCanaryDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_canary_error_mapper,
            request_options=request_options,
        )
