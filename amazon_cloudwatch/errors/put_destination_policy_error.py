from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutDestinationPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutDestinationPolicyError:
    def map(self, status_code: int, content: bytes) -> PutDestinationPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_destination_policy_error_mapper: Final[ErrorMapper[PutDestinationPolicyErrorBody]] = _PutDestinationPolicyError()
