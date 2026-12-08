from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.synthetics_internal_server_exception import SyntheticsInternalServerException
from ..models.synthetics_resource_not_found_exception import SyntheticsResourceNotFoundException
from ..models.synthetics_validation_exception import SyntheticsValidationException

ListAssociatedGroups2ErrorBody: TypeAlias = (
    SyntheticsValidationException | SyntheticsResourceNotFoundException | SyntheticsInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListAssociatedGroups2Error:
    def map(self, status_code: int, content: bytes) -> ListAssociatedGroups2ErrorBody:
        match status_code:
            case 400:
                return decode_json[SyntheticsValidationException](content)
            case 404:
                return decode_json[SyntheticsResourceNotFoundException](content)
            case 500:
                return decode_json[SyntheticsInternalServerException](content)
            case _:
                return RawError(status_code, content)


list_associated_groups2_error_mapper: Final[ErrorMapper[ListAssociatedGroups2ErrorBody]] = _ListAssociatedGroups2Error()
