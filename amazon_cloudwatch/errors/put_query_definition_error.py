from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutQueryDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutQueryDefinitionError:
    def map(self, status_code: int, content: bytes) -> PutQueryDefinitionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_query_definition_error_mapper: Final[ErrorMapper[PutQueryDefinitionErrorBody]] = _PutQueryDefinitionError()
