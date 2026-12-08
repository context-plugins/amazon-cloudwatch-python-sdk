from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableInsightRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableInsightRulesError:
    def map(self, status_code: int, content: bytes) -> DisableInsightRulesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_insight_rules_error_mapper: Final[ErrorMapper[DisableInsightRulesErrorBody]] = _DisableInsightRulesError()
