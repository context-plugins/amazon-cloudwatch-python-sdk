from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteInsightRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteInsightRulesError:
    def map(self, status_code: int, content: bytes) -> DeleteInsightRulesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_insight_rules_error_mapper: Final[ErrorMapper[DeleteInsightRulesErrorBody]] = _DeleteInsightRulesError()
