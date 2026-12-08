from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TestMetricFilterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TestMetricFilterError:
    def map(self, status_code: int, content: bytes) -> TestMetricFilterErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


test_metric_filter_error_mapper: Final[ErrorMapper[TestMetricFilterErrorBody]] = _TestMetricFilterError()
