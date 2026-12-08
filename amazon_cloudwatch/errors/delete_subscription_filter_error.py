from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSubscriptionFilterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSubscriptionFilterError:
    def map(self, status_code: int, content: bytes) -> DeleteSubscriptionFilterErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_subscription_filter_error_mapper: Final[
    ErrorMapper[DeleteSubscriptionFilterErrorBody]
] = _DeleteSubscriptionFilterError()
