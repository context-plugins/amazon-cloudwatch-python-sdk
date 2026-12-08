from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutIntegrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutIntegrationError:
    def map(self, status_code: int, content: bytes) -> PutIntegrationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_integration_error_mapper: Final[ErrorMapper[PutIntegrationErrorBody]] = _PutIntegrationError()
