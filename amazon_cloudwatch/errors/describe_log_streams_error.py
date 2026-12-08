from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLogStreamsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLogStreamsError:
    def map(self, status_code: int, content: bytes) -> DescribeLogStreamsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_log_streams_error_mapper: Final[ErrorMapper[DescribeLogStreamsErrorBody]] = _DescribeLogStreamsError()
