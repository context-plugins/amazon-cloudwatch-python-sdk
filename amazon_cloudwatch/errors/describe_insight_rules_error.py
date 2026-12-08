from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeInsightRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeInsightRulesError:
    def map(self, status_code: int, content: bytes) -> DescribeInsightRulesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_insight_rules_error_mapper: Final[ErrorMapper[DescribeInsightRulesErrorBody]] = _DescribeInsightRulesError()
