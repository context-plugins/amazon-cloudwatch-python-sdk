from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListMetricStreamsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListMetricStreamsError:
    def map(self, status_code: int, content: bytes) -> ListMetricStreamsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_metric_streams_error_mapper: Final[ErrorMapper[ListMetricStreamsErrorBody]] = _ListMetricStreamsError()
