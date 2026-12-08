from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteQueryDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteQueryDefinitionError:
    def map(self, status_code: int, content: bytes) -> DeleteQueryDefinitionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_query_definition_error_mapper: Final[ErrorMapper[DeleteQueryDefinitionErrorBody]] = _DeleteQueryDefinitionError()
