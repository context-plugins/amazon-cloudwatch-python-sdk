from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListComponentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListComponentsError:
    def map(self, status_code: int, content: bytes) -> ListComponentsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_components_error_mapper: Final[ErrorMapper[ListComponentsErrorBody]] = _ListComponentsError()
