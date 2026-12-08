from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutSubscriptionFilterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutSubscriptionFilterError:
    def map(self, status_code: int, content: bytes) -> PutSubscriptionFilterErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_subscription_filter_error_mapper: Final[ErrorMapper[PutSubscriptionFilterErrorBody]] = _PutSubscriptionFilterError()
