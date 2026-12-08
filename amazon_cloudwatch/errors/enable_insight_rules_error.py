from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableInsightRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableInsightRulesError:
    def map(self, status_code: int, content: bytes) -> EnableInsightRulesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_insight_rules_error_mapper: Final[ErrorMapper[EnableInsightRulesErrorBody]] = _EnableInsightRulesError()
