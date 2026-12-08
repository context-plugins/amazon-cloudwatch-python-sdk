from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListManagedInsightRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListManagedInsightRulesError:
    def map(self, status_code: int, content: bytes) -> ListManagedInsightRulesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_managed_insight_rules_error_mapper: Final[
    ErrorMapper[ListManagedInsightRulesErrorBody]
] = _ListManagedInsightRulesError()
