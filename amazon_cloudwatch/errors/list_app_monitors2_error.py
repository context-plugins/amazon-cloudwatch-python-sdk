from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.rum_access_denied_exception import RumAccessDeniedException
from ..models.rum_internal_server_exception import RumInternalServerException
from ..models.rum_validation_exception import RumValidationException
from ..models.throttling_exception import ThrottlingException

ListAppMonitors2ErrorBody: TypeAlias = (
    RumValidationException | RumAccessDeniedException | ThrottlingException | RumInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListAppMonitors2Error:
    def map(self, status_code: int, content: bytes) -> ListAppMonitors2ErrorBody:
        match status_code:
            case 400:
                return decode_json[RumValidationException](content)
            case 403:
                return decode_json[RumAccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[RumInternalServerException](content)
            case _:
                return RawError(status_code, content)


list_app_monitors2_error_mapper: Final[ErrorMapper[ListAppMonitors2ErrorBody]] = _ListAppMonitors2Error()
