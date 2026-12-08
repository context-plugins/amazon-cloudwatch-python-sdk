from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.oam_resource_not_found_exception import OamResourceNotFoundException
from ..models.too_many_tags_exception import TooManyTagsException

TagResource1ErrorBody: TypeAlias = TooManyTagsException | OamResourceNotFoundException | RawError


@dataclass(frozen=True, slots=True)
class _TagResource1Error:
    def map(self, status_code: int, content: bytes) -> TagResource1ErrorBody:
        match status_code:
            case 400:
                return decode_json[TooManyTagsException](content)
            case 404:
                return decode_json[OamResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


tag_resource1_error_mapper: Final[ErrorMapper[TagResource1ErrorBody]] = _TagResource1Error()
