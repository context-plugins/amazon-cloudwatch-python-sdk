from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetInsightRuleReportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetInsightRuleReportError:
    def map(self, status_code: int, content: bytes) -> GetInsightRuleReportErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_insight_rule_report_error_mapper: Final[ErrorMapper[GetInsightRuleReportErrorBody]] = _GetInsightRuleReportError()
