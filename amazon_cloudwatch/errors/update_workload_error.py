from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateWorkloadErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateWorkloadError:
    def map(self, status_code: int, content: bytes) -> UpdateWorkloadErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_workload_error_mapper: Final[ErrorMapper[UpdateWorkloadErrorBody]] = _UpdateWorkloadError()
