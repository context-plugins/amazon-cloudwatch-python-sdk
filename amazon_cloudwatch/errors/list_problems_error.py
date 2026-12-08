from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListProblemsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListProblemsError:
    def map(self, status_code: int, content: bytes) -> ListProblemsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_problems_error_mapper: Final[ErrorMapper[ListProblemsErrorBody]] = _ListProblemsError()
