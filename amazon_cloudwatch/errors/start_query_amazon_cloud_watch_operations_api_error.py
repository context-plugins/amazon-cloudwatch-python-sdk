from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.internetmonitor_throttling_exception import InternetmonitorThrottlingException
from ..models.validation_exception import ValidationException

StartQueryAmazonCloudWatchOperationsApiErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | InternetmonitorThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StartQueryAmazonCloudWatchOperationsApiError:
    def map(self, status_code: int, content: bytes) -> StartQueryAmazonCloudWatchOperationsApiErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[InternetmonitorThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


start_query_amazon_cloud_watch_operations_api_error_mapper: Final[
    ErrorMapper[StartQueryAmazonCloudWatchOperationsApiErrorBody]
] = _StartQueryAmazonCloudWatchOperationsApiError()
