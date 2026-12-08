from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveWorkloadErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveWorkloadError:
    def map(self, status_code: int, content: bytes) -> RemoveWorkloadErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_workload_error_mapper: Final[ErrorMapper[RemoveWorkloadErrorBody]] = _RemoveWorkloadError()
