from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDashboardErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDashboardError:
    def map(self, status_code: int, content: bytes) -> GetDashboardErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_dashboard_error_mapper: Final[ErrorMapper[GetDashboardErrorBody]] = _GetDashboardError()
