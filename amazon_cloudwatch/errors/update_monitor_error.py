from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.internetmonitor_resource_not_found_exception import InternetmonitorResourceNotFoundException
from ..models.internetmonitor_throttling_exception import InternetmonitorThrottlingException
from ..models.validation_exception import ValidationException

UpdateMonitorErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | InternetmonitorResourceNotFoundException
    | InternetmonitorThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateMonitorError:
    def map(self, status_code: int, content: bytes) -> UpdateMonitorErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[InternetmonitorResourceNotFoundException](content)
            case 429:
                return decode_json[InternetmonitorThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


update_monitor_error_mapper: Final[ErrorMapper[UpdateMonitorErrorBody]] = _UpdateMonitorError()
