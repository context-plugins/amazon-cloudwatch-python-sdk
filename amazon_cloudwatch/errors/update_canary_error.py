from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.request_entity_too_large_exception import RequestEntityTooLargeException
from ..models.synthetics_access_denied_exception import SyntheticsAccessDeniedException
from ..models.synthetics_internal_server_exception import SyntheticsInternalServerException
from ..models.synthetics_resource_not_found_exception import SyntheticsResourceNotFoundException
from ..models.synthetics_validation_exception import SyntheticsValidationException

UpdateCanaryErrorBody: TypeAlias = (
    SyntheticsValidationException
    | SyntheticsAccessDeniedException
    | SyntheticsResourceNotFoundException
    | ConflictException
    | RequestEntityTooLargeException
    | SyntheticsInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateCanaryError:
    def map(self, status_code: int, content: bytes) -> UpdateCanaryErrorBody:
        match status_code:
            case 400:
                return decode_json[SyntheticsValidationException](content)
            case 403:
                return decode_json[SyntheticsAccessDeniedException](content)
            case 404:
                return decode_json[SyntheticsResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 413:
                return decode_json[RequestEntityTooLargeException](content)
            case 500:
                return decode_json[SyntheticsInternalServerException](content)
            case _:
                return RawError(status_code, content)


update_canary_error_mapper: Final[ErrorMapper[UpdateCanaryErrorBody]] = _UpdateCanaryError()
