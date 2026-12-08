from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListWorkloadsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListWorkloadsError:
    def map(self, status_code: int, content: bytes) -> ListWorkloadsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_workloads_error_mapper: Final[ErrorMapper[ListWorkloadsErrorBody]] = _ListWorkloadsError()
