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
from ..errors.create_service_level_objective_error import (
    CreateServiceLevelObjectiveErrorBody,
    create_service_level_objective_error_mapper,
)
from ..errors.delete_service_level_objective_error import (
    DeleteServiceLevelObjectiveErrorBody,
    delete_service_level_objective_error_mapper,
)
from ..errors.get_service_level_objective_error import (
    GetServiceLevelObjectiveErrorBody,
    get_service_level_objective_error_mapper,
)
from ..errors.list_service_level_objectives2_error import (
    ListServiceLevelObjectives2ErrorBody,
    list_service_level_objectives2_error_mapper,
)
from ..errors.update_service_level_objective_error import (
    UpdateServiceLevelObjectiveErrorBody,
    update_service_level_objective_error_mapper,
)
from ..models.create_service_level_objective_output import CreateServiceLevelObjectiveOutput
from ..models.get_service_level_objective_output import GetServiceLevelObjectiveOutput
from ..models.list_service_level_objectives_output import ListServiceLevelObjectivesOutput
from ..models.slo_request import SloRequest, SloRequestDict
from ..models.slo_request_update_service_level_objective import (
    SloRequestUpdateServiceLevelObjective,
    SloRequestUpdateServiceLevelObjectiveDict,
)
from ..models.slos_request import SlosRequest, SlosRequestDict
from ..models.update_service_level_objective_output import UpdateServiceLevelObjectiveOutput
from ..server.server import Server


class Slo:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SloWithRawResponse(client, server, auth)

    def create_service_level_objective(
        self, *, body: SloRequest | SloRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> CreateServiceLevelObjectiveOutput:
        """Creates a service level objective (SLO), which can help you ensure that your critical business operations are
        meeting customer expectations. Use SLOs to set and track specific target levels for the reliability and
        availability of your applications and services. SLOs use service level indicators (SLIs) to calculate whether
        the application is performing at the level that you want. Create an SLO to set a target for a service or
        operation’s availability or latency. CloudWatch measures this target frequently you can find whether it has been
        breached. The target performance quality that is defined for an SLO is the attainment goal. You can set SLO
        targets for your applications that are discovered by Application Signals, using critical metrics such as latency
        and availability. You can also set SLOs against any CloudWatch metric or math expression that produces a time
        series. You can't create an SLO for a service operation that was discovered by Application Signals until after
        that operation has reported standard metrics to Application Signals. When you create an SLO, you specify whether
        it is a period-based SLO or a request-based SLO. Each type of SLO has a different way of evaluating you

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ApplicationSignalsServiceQuotaExceededException
                | ApplicationSignalsAccessDeniedException | ApplicationSignalsConflictException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.create_service_level_objective(body=body, request_options=request_options)
        )

    def delete_service_level_objective(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified service level objective.

        Args:
            id_: The ARN or name of the service level objective to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.delete_service_level_objective(id_, request_options=request_options))

    def get_service_level_objective(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetServiceLevelObjectiveOutput:
        """Returns information about one SLO created in the account.

        Args:
            id_: The ARN or name of the SLO that you want to retrieve information about. You can find the ARNs of SLOs
                by using the ListServiceLevelObjectives operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.get_service_level_objective(id_, request_options=request_options))

    def list_service_level_objectives2(
        self,
        *,
        operation_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        slo_owner_aws_account_id: str | None = None,
        body: SlosRequest | SlosRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListServiceLevelObjectivesOutput:
        """Returns a list of SLOs created in this account.

        Args:
            operation_name: The name of the operation that this SLO is associated with.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                SLO from source accounts in the returned data. When you are monitoring an account, you can use Amazon
                Web Services account ID in KeyAttribute filter for service source account and SloOwnerawsaccountID for
                SLO source account with IncludeLinkedAccounts to filter the returned data to only a single source
                account.
            slo_owner_aws_account_id: SLO's Amazon Web Services account ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.list_service_level_objectives2(
                operation_name=operation_name,
                max_results=max_results,
                next_token=next_token,
                include_linked_accounts=include_linked_accounts,
                slo_owner_aws_account_id=slo_owner_aws_account_id,
                body=body,
                request_options=request_options,
            ),
        )

    def update_service_level_objective(
        self,
        id_: str,
        *,
        body: SloRequestUpdateServiceLevelObjective | SloRequestUpdateServiceLevelObjectiveDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateServiceLevelObjectiveOutput:
        """Updates an existing service level objective (SLO). If you omit parameters, the previous values of those
        parameters are retained. You cannot change from a period-based SLO to a request-based SLO, or change from a
        request-based SLO to a period-based SLO.

        Args:
            id_: The Amazon Resource Name (ARN) or name of the service level objective that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.update_service_level_objective(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SloWithRawResponse:
        return self._with_raw_response


class AsyncSlo:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSloWithRawResponse(client, server, auth)

    async def create_service_level_objective(
        self,
        *,
        body: SloRequest | SloRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateServiceLevelObjectiveOutput:
        """Creates a service level objective (SLO), which can help you ensure that your critical business operations are
        meeting customer expectations. Use SLOs to set and track specific target levels for the reliability and
        availability of your applications and services. SLOs use service level indicators (SLIs) to calculate whether
        the application is performing at the level that you want. Create an SLO to set a target for a service or
        operation’s availability or latency. CloudWatch measures this target frequently you can find whether it has been
        breached. The target performance quality that is defined for an SLO is the attainment goal. You can set SLO
        targets for your applications that are discovered by Application Signals, using critical metrics such as latency
        and availability. You can also set SLOs against any CloudWatch metric or math expression that produces a time
        series. You can't create an SLO for a service operation that was discovered by Application Signals until after
        that operation has reported standard metrics to Application Signals. When you create an SLO, you specify whether
        it is a period-based SLO or a request-based SLO. Each type of SLO has a different way of evaluating you

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ApplicationSignalsServiceQuotaExceededException
                | ApplicationSignalsAccessDeniedException | ApplicationSignalsConflictException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_service_level_objective(body=body, request_options=request_options)
        )

    async def delete_service_level_objective(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified service level objective.

        Args:
            id_: The ARN or name of the service level objective to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_service_level_objective(id_, request_options=request_options)
        )

    async def get_service_level_objective(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetServiceLevelObjectiveOutput:
        """Returns information about one SLO created in the account.

        Args:
            id_: The ARN or name of the SLO that you want to retrieve information about. You can find the ARNs of SLOs
                by using the ListServiceLevelObjectives operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.get_service_level_objective(id_, request_options=request_options))

    async def list_service_level_objectives2(
        self,
        *,
        operation_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        slo_owner_aws_account_id: str | None = None,
        body: SlosRequest | SlosRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListServiceLevelObjectivesOutput:
        """Returns a list of SLOs created in this account.

        Args:
            operation_name: The name of the operation that this SLO is associated with.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                SLO from source accounts in the returned data. When you are monitoring an account, you can use Amazon
                Web Services account ID in KeyAttribute filter for service source account and SloOwnerawsaccountID for
                SLO source account with IncludeLinkedAccounts to filter the returned data to only a single source
                account.
            slo_owner_aws_account_id: SLO's Amazon Web Services account ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ThrottlingException ValidationException ``error`` is ``ValidationException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_service_level_objectives2(
                operation_name=operation_name,
                max_results=max_results,
                next_token=next_token,
                include_linked_accounts=include_linked_accounts,
                slo_owner_aws_account_id=slo_owner_aws_account_id,
                body=body,
                request_options=request_options,
            ),
        )

    async def update_service_level_objective(
        self,
        id_: str,
        *,
        body: SloRequestUpdateServiceLevelObjective | SloRequestUpdateServiceLevelObjectiveDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateServiceLevelObjectiveOutput:
        """Updates an existing service level objective (SLO). If you omit parameters, the previous values of those
        parameters are retained. You cannot change from a period-based SLO to a request-based SLO, or change from a
        request-based SLO to a period-based SLO.

        Args:
            id_: The Amazon Resource Name (ARN) or name of the service level objective that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | ApplicationSignalsResourceNotFoundException |
                ApplicationSignalsThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_service_level_objective(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSloWithRawResponse:
        return self._with_raw_response


class SloWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_service_level_objective(
        self, *, body: SloRequest | SloRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CreateServiceLevelObjectiveOutput, CreateServiceLevelObjectiveErrorBody]:
        """Creates a service level objective (SLO), which can help you ensure that your critical business operations are
        meeting customer expectations. Use SLOs to set and track specific target levels for the reliability and
        availability of your applications and services. SLOs use service level indicators (SLIs) to calculate whether
        the application is performing at the level that you want. Create an SLO to set a target for a service or
        operation’s availability or latency. CloudWatch measures this target frequently you can find whether it has been
        breached. The target performance quality that is defined for an SLO is the attainment goal. You can set SLO
        targets for your applications that are discovered by Application Signals, using critical metrics such as latency
        and availability. You can also set SLOs against any CloudWatch metric or math expression that produces a time
        series. You can't create an SLO for a service operation that was discovered by Application Signals until after
        that operation has reported standard metrics to Application Signals. When you create an SLO, you specify whether
        it is a period-based SLO or a request-based SLO. Each type of SLO has a different way of evaluating you

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/slo"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SloRequest | SloRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateServiceLevelObjectiveOutput],
            error_mapper=create_service_level_objective_error_mapper,
            request_options=request_options,
        )

    def delete_service_level_objective(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteServiceLevelObjectiveErrorBody]:
        """Deletes the specified service level objective.

        Args:
            id_: The ARN or name of the service level objective to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.quaternary("/slo/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_service_level_objective_error_mapper,
            request_options=request_options,
        )

    def get_service_level_objective(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetServiceLevelObjectiveOutput, GetServiceLevelObjectiveErrorBody]:
        """Returns information about one SLO created in the account.

        Args:
            id_: The ARN or name of the SLO that you want to retrieve information about. You can find the ARNs of SLOs
                by using the ListServiceLevelObjectives operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/slo/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetServiceLevelObjectiveOutput],
            error_mapper=get_service_level_objective_error_mapper,
            request_options=request_options,
        )

    def list_service_level_objectives2(
        self,
        *,
        operation_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        slo_owner_aws_account_id: str | None = None,
        body: SlosRequest | SlosRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceLevelObjectivesOutput, ListServiceLevelObjectives2ErrorBody]:
        """Returns a list of SLOs created in this account.

        Args:
            operation_name: The name of the operation that this SLO is associated with.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                SLO from source accounts in the returned data. When you are monitoring an account, you can use Amazon
                Web Services account ID in KeyAttribute filter for service source account and SloOwnerawsaccountID for
                SLO source account with IncludeLinkedAccounts to filter the returned data to only a single source
                account.
            slo_owner_aws_account_id: SLO's Amazon Web Services account ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/slos"),
            query_params=[
                param[str | None]("OperationName", operation_name),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
                param[bool | None]("IncludeLinkedAccounts", include_linked_accounts),
                param[str | None]("SloOwnerAwsAccountId", slo_owner_aws_account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SlosRequest | SlosRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListServiceLevelObjectivesOutput],
            error_mapper=list_service_level_objectives2_error_mapper,
            request_options=request_options,
        )

    def update_service_level_objective(
        self,
        id_: str,
        *,
        body: SloRequestUpdateServiceLevelObjective | SloRequestUpdateServiceLevelObjectiveDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateServiceLevelObjectiveOutput, UpdateServiceLevelObjectiveErrorBody]:
        """Updates an existing service level objective (SLO). If you omit parameters, the previous values of those
        parameters are retained. You cannot change from a period-based SLO to a request-based SLO, or change from a
        request-based SLO to a period-based SLO.

        Args:
            id_: The Amazon Resource Name (ARN) or name of the service level objective that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.quaternary("/slo/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SloRequestUpdateServiceLevelObjective | SloRequestUpdateServiceLevelObjectiveDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateServiceLevelObjectiveOutput],
            error_mapper=update_service_level_objective_error_mapper,
            request_options=request_options,
        )


class AsyncSloWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_service_level_objective(
        self,
        *,
        body: SloRequest | SloRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateServiceLevelObjectiveOutput, CreateServiceLevelObjectiveErrorBody]:
        """Creates a service level objective (SLO), which can help you ensure that your critical business operations are
        meeting customer expectations. Use SLOs to set and track specific target levels for the reliability and
        availability of your applications and services. SLOs use service level indicators (SLIs) to calculate whether
        the application is performing at the level that you want. Create an SLO to set a target for a service or
        operation’s availability or latency. CloudWatch measures this target frequently you can find whether it has been
        breached. The target performance quality that is defined for an SLO is the attainment goal. You can set SLO
        targets for your applications that are discovered by Application Signals, using critical metrics such as latency
        and availability. You can also set SLOs against any CloudWatch metric or math expression that produces a time
        series. You can't create an SLO for a service operation that was discovered by Application Signals until after
        that operation has reported standard metrics to Application Signals. When you create an SLO, you specify whether
        it is a period-based SLO or a request-based SLO. Each type of SLO has a different way of evaluating you

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/slo"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SloRequest | SloRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateServiceLevelObjectiveOutput],
            error_mapper=create_service_level_objective_error_mapper,
            request_options=request_options,
        )

    async def delete_service_level_objective(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteServiceLevelObjectiveErrorBody]:
        """Deletes the specified service level objective.

        Args:
            id_: The ARN or name of the service level objective to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.quaternary("/slo/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_service_level_objective_error_mapper,
            request_options=request_options,
        )

    async def get_service_level_objective(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetServiceLevelObjectiveOutput, GetServiceLevelObjectiveErrorBody]:
        """Returns information about one SLO created in the account.

        Args:
            id_: The ARN or name of the SLO that you want to retrieve information about. You can find the ARNs of SLOs
                by using the ListServiceLevelObjectives operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/slo/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetServiceLevelObjectiveOutput],
            error_mapper=get_service_level_objective_error_mapper,
            request_options=request_options,
        )

    async def list_service_level_objectives2(
        self,
        *,
        operation_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        include_linked_accounts: bool | None = None,
        slo_owner_aws_account_id: str | None = None,
        body: SlosRequest | SlosRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListServiceLevelObjectivesOutput, ListServiceLevelObjectives2ErrorBody]:
        """Returns a list of SLOs created in this account.

        Args:
            operation_name: The name of the operation that this SLO is associated with.
            max_results: The maximum number of results to return in one operation. If you omit this parameter, the
                default of 50 is used.
            next_token: Include this value, if it was returned by the previous operation, to get the next set of service
                level objectives.
            include_linked_accounts: If you are using this operation in a monitoring account, specify true to include
                SLO from source accounts in the returned data. When you are monitoring an account, you can use Amazon
                Web Services account ID in KeyAttribute filter for service source account and SloOwnerawsaccountID for
                SLO source account with IncludeLinkedAccounts to filter the returned data to only a single source
                account.
            slo_owner_aws_account_id: SLO's Amazon Web Services account ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/slos"),
            query_params=[
                param[str | None]("OperationName", operation_name),
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
                param[bool | None]("IncludeLinkedAccounts", include_linked_accounts),
                param[str | None]("SloOwnerAwsAccountId", slo_owner_aws_account_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SlosRequest | SlosRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListServiceLevelObjectivesOutput],
            error_mapper=list_service_level_objectives2_error_mapper,
            request_options=request_options,
        )

    async def update_service_level_objective(
        self,
        id_: str,
        *,
        body: SloRequestUpdateServiceLevelObjective | SloRequestUpdateServiceLevelObjectiveDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateServiceLevelObjectiveOutput, UpdateServiceLevelObjectiveErrorBody]:
        """Updates an existing service level objective (SLO). If you omit parameters, the previous values of those
        parameters are retained. You cannot change from a period-based SLO to a request-based SLO, or change from a
        request-based SLO to a period-based SLO.

        Args:
            id_: The Amazon Resource Name (ARN) or name of the service level objective that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.quaternary("/slo/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SloRequestUpdateServiceLevelObjective | SloRequestUpdateServiceLevelObjectiveDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateServiceLevelObjectiveOutput],
            error_mapper=update_service_level_objective_error_mapper,
            request_options=request_options,
        )
