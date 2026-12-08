from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddWorkloadErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddWorkloadError:
    def map(self, status_code: int, content: bytes) -> AddWorkloadErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_workload_error_mapper: Final[ErrorMapper[AddWorkloadErrorBody]] = _AddWorkloadError()
