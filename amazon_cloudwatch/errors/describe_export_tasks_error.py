from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeExportTasksErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeExportTasksError:
    def map(self, status_code: int, content: bytes) -> DescribeExportTasksErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_export_tasks_error_mapper: Final[ErrorMapper[DescribeExportTasksErrorBody]] = _DescribeExportTasksError()
