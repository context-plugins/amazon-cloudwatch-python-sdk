from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeImportTasksErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeImportTasksError:
    def map(self, status_code: int, content: bytes) -> DescribeImportTasksErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_import_tasks_error_mapper: Final[ErrorMapper[DescribeImportTasksErrorBody]] = _DescribeImportTasksError()
