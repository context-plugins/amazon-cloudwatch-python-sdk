from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteApplicationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteApplicationError:
    def map(self, status_code: int, content: bytes) -> DeleteApplicationErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_application_error_mapper: Final[ErrorMapper[DeleteApplicationErrorBody]] = _DeleteApplicationError()
