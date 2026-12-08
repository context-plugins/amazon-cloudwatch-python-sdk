from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.request_entity_too_large_exception import RequestEntityTooLargeException
from ..models.synthetics_internal_server_exception import SyntheticsInternalServerException
from ..models.synthetics_validation_exception import SyntheticsValidationException

CreateCanaryErrorBody: TypeAlias = (
    SyntheticsValidationException | RequestEntityTooLargeException | SyntheticsInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateCanaryError:
    def map(self, status_code: int, content: bytes) -> CreateCanaryErrorBody:
        match status_code:
            case 400:
                return decode_json[SyntheticsValidationException](content)
            case 413:
                return decode_json[RequestEntityTooLargeException](content)
            case 500:
                return decode_json[SyntheticsInternalServerException](content)
            case _:
                return RawError(status_code, content)


create_canary_error_mapper: Final[ErrorMapper[CreateCanaryErrorBody]] = _CreateCanaryError()
