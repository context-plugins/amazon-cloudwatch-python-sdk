from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLookupTablesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLookupTablesError:
    def map(self, status_code: int, content: bytes) -> DescribeLookupTablesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_lookup_tables_error_mapper: Final[ErrorMapper[DescribeLookupTablesErrorBody]] = _DescribeLookupTablesError()
