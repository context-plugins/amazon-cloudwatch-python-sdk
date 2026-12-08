from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMetricFiltersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMetricFiltersError:
    def map(self, status_code: int, content: bytes) -> DescribeMetricFiltersErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_metric_filters_error_mapper: Final[ErrorMapper[DescribeMetricFiltersErrorBody]] = _DescribeMetricFiltersError()
