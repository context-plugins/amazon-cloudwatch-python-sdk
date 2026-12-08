from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.oam_conflict_exception import OamConflictException
from ..models.oam_internal_service_fault import OamInternalServiceFault
from ..models.oam_invalid_parameter_exception import OamInvalidParameterException
from ..models.oam_service_quota_exceeded_exception import OamServiceQuotaExceededException

CreateLinkErrorBody: TypeAlias = (
    OamInvalidParameterException
    | OamConflictException
    | OamServiceQuotaExceededException
    | OamInternalServiceFault
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateLinkError:
    def map(self, status_code: int, content: bytes) -> CreateLinkErrorBody:
        match status_code:
            case 400:
                return decode_json[OamInvalidParameterException](content)
            case 409:
                return decode_json[OamConflictException](content)
            case 429:
                return decode_json[OamServiceQuotaExceededException](content)
            case 500:
                return decode_json[OamInternalServiceFault](content)
            case _:
                return RawError(status_code, content)


create_link_error_mapper: Final[ErrorMapper[CreateLinkErrorBody]] = _CreateLinkError()
