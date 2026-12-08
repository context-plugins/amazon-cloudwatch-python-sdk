from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelExportTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelExportTaskError:
    def map(self, status_code: int, content: bytes) -> CancelExportTaskErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_export_task_error_mapper: Final[ErrorMapper[CancelExportTaskErrorBody]] = _CancelExportTaskError()
