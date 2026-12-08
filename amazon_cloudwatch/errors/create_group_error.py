from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.synthetics_internal_server_exception import SyntheticsInternalServerException
from ..models.synthetics_service_quota_exceeded_exception import SyntheticsServiceQuotaExceededException
from ..models.synthetics_validation_exception import SyntheticsValidationException

CreateGroupErrorBody: TypeAlias = (
    SyntheticsValidationException
    | SyntheticsServiceQuotaExceededException
    | ConflictException
    | SyntheticsInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateGroupError:
    def map(self, status_code: int, content: bytes) -> CreateGroupErrorBody:
        match status_code:
            case 400:
                return decode_json[SyntheticsValidationException](content)
            case 402:
                return decode_json[SyntheticsServiceQuotaExceededException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[SyntheticsInternalServerException](content)
            case _:
                return RawError(status_code, content)


create_group_error_mapper: Final[ErrorMapper[CreateGroupErrorBody]] = _CreateGroupError()
