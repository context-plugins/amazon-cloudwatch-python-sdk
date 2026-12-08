from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutManagedInsightRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutManagedInsightRulesError:
    def map(self, status_code: int, content: bytes) -> PutManagedInsightRulesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_managed_insight_rules_error_mapper: Final[
    ErrorMapper[PutManagedInsightRulesErrorBody]
] = _PutManagedInsightRulesError()
