from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDashboardsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDashboardsError:
    def map(self, status_code: int, content: bytes) -> DeleteDashboardsErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_dashboards_error_mapper: Final[ErrorMapper[DeleteDashboardsErrorBody]] = _DeleteDashboardsError()
