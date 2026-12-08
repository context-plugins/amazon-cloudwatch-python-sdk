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
from ..errors.delete_data_protection_policy_error import (
    DeleteDataProtectionPolicyErrorBody,
    delete_data_protection_policy_error_mapper,
)
from ..errors.get_data_protection_policy_error import (
    GetDataProtectionPolicyErrorBody,
    get_data_protection_policy_error_mapper,
)
from ..errors.put_data_protection_policy_error import (
    PutDataProtectionPolicyErrorBody,
    put_data_protection_policy_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cloud_watch_data_protection_policy_api import (
    XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr,
)
from ..models.enums.x_amz_target_get_data_protection_policy import XAmzTargetGetDataProtectionPolicyOrStr
from ..models.enums.x_amz_target_put_data_protection_policy import XAmzTargetPutDataProtectionPolicyOrStr
from ..server.server import Server


class DataProtectionPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataProtectionPolicyWithRawResponse(client, server, auth)

    def delete_data_protection_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the data protection policy from the specified log group. For more information about data protection
        policies, see PutDataProtectionPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_data_protection_policy(x_amz_target, request_options=request_options)
        )

    def get_data_protection_policy(
        self,
        x_amz_target: XAmzTargetGetDataProtectionPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a log group data protection policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_data_protection_policy(x_amz_target, request_options=request_options))

    def put_data_protection_policy(
        self,
        x_amz_target: XAmzTargetPutDataProtectionPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data protection policy for the specified log group. A data protection policy can help safeguard
        sensitive data that's ingested by the log group by auditing and masking the sensitive log data. Sensitive data
        is detected and masked when it is ingested into the log group. When you set a data protection policy, log events
        ingested into the log group before that time are not masked. By default, when a user views a log event that
        includes masked data, the sensitive data is replaced by asterisks. A user who has the logs:Unmask permission can
        use a GetLogEvents or FilterLogEvents operation with the unmask parameter set to true to view the unmasked log
        events. Users with the logs:Unmask can also view unmasked data in the CloudWatch Logs console by running a
        CloudWatch Logs Insights query with the unmask query command. For more information, including a list of types of
        data that can be audited and masked, see Protect sensitive log data with masking. The PutDataProtectionPolicy
        operation applies to only the specified log group. You can also use PutAccountPolicy to create an account-level
        data protection policy that applies to all log groups in the account, including both existing lo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_data_protection_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DataProtectionPolicyWithRawResponse:
        return self._with_raw_response


class AsyncDataProtectionPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataProtectionPolicyWithRawResponse(client, server, auth)

    async def delete_data_protection_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the data protection policy from the specified log group. For more information about data protection
        policies, see PutDataProtectionPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_data_protection_policy(x_amz_target, request_options=request_options)
        )

    async def get_data_protection_policy(
        self,
        x_amz_target: XAmzTargetGetDataProtectionPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a log group data protection policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; OperationAbortedException; ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_protection_policy(x_amz_target, request_options=request_options)
        )

    async def put_data_protection_policy(
        self,
        x_amz_target: XAmzTargetPutDataProtectionPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data protection policy for the specified log group. A data protection policy can help safeguard
        sensitive data that's ingested by the log group by auditing and masking the sensitive log data. Sensitive data
        is detected and masked when it is ingested into the log group. When you set a data protection policy, log events
        ingested into the log group before that time are not masked. By default, when a user views a log event that
        includes masked data, the sensitive data is replaced by asterisks. A user who has the logs:Unmask permission can
        use a GetLogEvents or FilterLogEvents operation with the unmask parameter set to true to view the unmasked log
        events. Users with the logs:Unmask can also view unmasked data in the CloudWatch Logs console by running a
        CloudWatch Logs Insights query with the unmask query command. For more information, including a list of types of
        data that can be audited and masked, see Protect sensitive log data with masking. The PutDataProtectionPolicy
        operation applies to only the specified log group. You can also use PutAccountPolicy to create an account-level
        data protection policy that applies to all log groups in the account, including both existing lo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; OperationAbortedException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_data_protection_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDataProtectionPolicyWithRawResponse:
        return self._with_raw_response


class DataProtectionPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_data_protection_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDataProtectionPolicyErrorBody]:
        """Deletes the data protection policy from the specified log group. For more information about data protection
        policies, see PutDataProtectionPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDataProtectionPolicy"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_data_protection_policy_error_mapper,
            request_options=request_options,
        )

    def get_data_protection_policy(
        self,
        x_amz_target: XAmzTargetGetDataProtectionPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDataProtectionPolicyErrorBody]:
        """Returns information about a log group data protection policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDataProtectionPolicy"),
            headers=[
                param[XAmzTargetGetDataProtectionPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_data_protection_policy_error_mapper,
            request_options=request_options,
        )

    def put_data_protection_policy(
        self,
        x_amz_target: XAmzTargetPutDataProtectionPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutDataProtectionPolicyErrorBody]:
        """Creates a data protection policy for the specified log group. A data protection policy can help safeguard
        sensitive data that's ingested by the log group by auditing and masking the sensitive log data. Sensitive data
        is detected and masked when it is ingested into the log group. When you set a data protection policy, log events
        ingested into the log group before that time are not masked. By default, when a user views a log event that
        includes masked data, the sensitive data is replaced by asterisks. A user who has the logs:Unmask permission can
        use a GetLogEvents or FilterLogEvents operation with the unmask parameter set to true to view the unmasked log
        events. Users with the logs:Unmask can also view unmasked data in the CloudWatch Logs console by running a
        CloudWatch Logs Insights query with the unmask query command. For more information, including a list of types of
        data that can be audited and masked, see Protect sensitive log data with masking. The PutDataProtectionPolicy
        operation applies to only the specified log group. You can also use PutAccountPolicy to create an account-level
        data protection policy that applies to all log groups in the account, including both existing lo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDataProtectionPolicy"),
            headers=[
                param[XAmzTargetPutDataProtectionPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_data_protection_policy_error_mapper,
            request_options=request_options,
        )


class AsyncDataProtectionPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_data_protection_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDataProtectionPolicyErrorBody]:
        """Deletes the data protection policy from the specified log group. For more information about data protection
        policies, see PutDataProtectionPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDataProtectionPolicy"),
            headers=[
                param[XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_data_protection_policy_error_mapper,
            request_options=request_options,
        )

    async def get_data_protection_policy(
        self,
        x_amz_target: XAmzTargetGetDataProtectionPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDataProtectionPolicyErrorBody]:
        """Returns information about a log group data protection policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDataProtectionPolicy"),
            headers=[
                param[XAmzTargetGetDataProtectionPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_data_protection_policy_error_mapper,
            request_options=request_options,
        )

    async def put_data_protection_policy(
        self,
        x_amz_target: XAmzTargetPutDataProtectionPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutDataProtectionPolicyErrorBody]:
        """Creates a data protection policy for the specified log group. A data protection policy can help safeguard
        sensitive data that's ingested by the log group by auditing and masking the sensitive log data. Sensitive data
        is detected and masked when it is ingested into the log group. When you set a data protection policy, log events
        ingested into the log group before that time are not masked. By default, when a user views a log event that
        includes masked data, the sensitive data is replaced by asterisks. A user who has the logs:Unmask permission can
        use a GetLogEvents or FilterLogEvents operation with the unmask parameter set to true to view the unmasked log
        events. Users with the logs:Unmask can also view unmasked data in the CloudWatch Logs console by running a
        CloudWatch Logs Insights query with the unmask query command. For more information, including a list of types of
        data that can be audited and masked, see Protect sensitive log data with masking. The PutDataProtectionPolicy
        operation applies to only the specified log group. You can also use PutAccountPolicy to create an account-level
        data protection policy that applies to all log groups in the account, including both existing lo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDataProtectionPolicy"),
            headers=[
                param[XAmzTargetPutDataProtectionPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_data_protection_policy_error_mapper,
            request_options=request_options,
        )
