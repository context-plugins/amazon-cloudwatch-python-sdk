from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateApplicationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateApplicationError:
    def map(self, status_code: int, content: bytes) -> CreateApplicationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_application_error_mapper: Final[ErrorMapper[CreateApplicationErrorBody]] = _CreateApplicationError()
