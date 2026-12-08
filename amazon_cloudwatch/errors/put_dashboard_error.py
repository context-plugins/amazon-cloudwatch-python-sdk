from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutDashboardErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutDashboardError:
    def map(self, status_code: int, content: bytes) -> PutDashboardErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_dashboard_error_mapper: Final[ErrorMapper[PutDashboardErrorBody]] = _PutDashboardError()
