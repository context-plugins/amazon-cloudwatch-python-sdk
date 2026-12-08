from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLookupTableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLookupTableError:
    def map(self, status_code: int, content: bytes) -> UpdateLookupTableErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_lookup_table_error_mapper: Final[ErrorMapper[UpdateLookupTableErrorBody]] = _UpdateLookupTableError()
