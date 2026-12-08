from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListApplicationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListApplicationsError:
    def map(self, status_code: int, content: bytes) -> ListApplicationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_applications_error_mapper: Final[ErrorMapper[ListApplicationsErrorBody]] = _ListApplicationsError()
