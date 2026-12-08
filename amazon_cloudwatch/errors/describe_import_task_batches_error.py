from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeImportTaskBatchesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeImportTaskBatchesError:
    def map(self, status_code: int, content: bytes) -> DescribeImportTaskBatchesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_import_task_batches_error_mapper: Final[
    ErrorMapper[DescribeImportTaskBatchesErrorBody]
] = _DescribeImportTaskBatchesError()
