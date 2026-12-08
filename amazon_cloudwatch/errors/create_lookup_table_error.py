from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLookupTableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLookupTableError:
    def map(self, status_code: int, content: bytes) -> CreateLookupTableErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_lookup_table_error_mapper: Final[ErrorMapper[CreateLookupTableErrorBody]] = _CreateLookupTableError()
