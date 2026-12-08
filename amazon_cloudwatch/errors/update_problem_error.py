from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateProblemErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateProblemError:
    def map(self, status_code: int, content: bytes) -> UpdateProblemErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_problem_error_mapper: Final[ErrorMapper[UpdateProblemErrorBody]] = _UpdateProblemError()
