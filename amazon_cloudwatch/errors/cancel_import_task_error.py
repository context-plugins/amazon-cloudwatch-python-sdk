from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelImportTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelImportTaskError:
    def map(self, status_code: int, content: bytes) -> CancelImportTaskErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_import_task_error_mapper: Final[ErrorMapper[CancelImportTaskErrorBody]] = _CancelImportTaskError()
