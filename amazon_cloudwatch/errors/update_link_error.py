from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.oam_internal_service_fault import OamInternalServiceFault
from ..models.oam_invalid_parameter_exception import OamInvalidParameterException
from ..models.oam_resource_not_found_exception import OamResourceNotFoundException

UpdateLinkErrorBody: TypeAlias = (
    OamInvalidParameterException | OamResourceNotFoundException | OamInternalServiceFault | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateLinkError:
    def map(self, status_code: int, content: bytes) -> UpdateLinkErrorBody:
        match status_code:
            case 400:
                return decode_json[OamInvalidParameterException](content)
            case 404:
                return decode_json[OamResourceNotFoundException](content)
            case 500:
                return decode_json[OamInternalServiceFault](content)
            case _:
                return RawError(status_code, content)


update_link_error_mapper: Final[ErrorMapper[UpdateLinkErrorBody]] = _UpdateLinkError()
