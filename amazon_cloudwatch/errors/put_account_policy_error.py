from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutAccountPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutAccountPolicyError:
    def map(self, status_code: int, content: bytes) -> PutAccountPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_account_policy_error_mapper: Final[ErrorMapper[PutAccountPolicyErrorBody]] = _PutAccountPolicyError()
