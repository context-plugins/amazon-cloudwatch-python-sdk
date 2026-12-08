from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateApplicationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateApplicationError:
    def map(self, status_code: int, content: bytes) -> UpdateApplicationErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_application_error_mapper: Final[ErrorMapper[UpdateApplicationErrorBody]] = _UpdateApplicationError()
