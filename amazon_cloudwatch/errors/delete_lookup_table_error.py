from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLookupTableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLookupTableError:
    def map(self, status_code: int, content: bytes) -> DeleteLookupTableErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_lookup_table_error_mapper: Final[ErrorMapper[DeleteLookupTableErrorBody]] = _DeleteLookupTableError()
