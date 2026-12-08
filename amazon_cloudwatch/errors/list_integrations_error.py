from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListIntegrationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListIntegrationsError:
    def map(self, status_code: int, content: bytes) -> ListIntegrationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_integrations_error_mapper: Final[ErrorMapper[ListIntegrationsErrorBody]] = _ListIntegrationsError()
