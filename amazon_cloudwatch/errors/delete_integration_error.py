from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteIntegrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteIntegrationError:
    def map(self, status_code: int, content: bytes) -> DeleteIntegrationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_integration_error_mapper: Final[ErrorMapper[DeleteIntegrationErrorBody]] = _DeleteIntegrationError()
