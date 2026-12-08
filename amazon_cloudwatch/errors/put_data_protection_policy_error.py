from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutDataProtectionPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutDataProtectionPolicyError:
    def map(self, status_code: int, content: bytes) -> PutDataProtectionPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_data_protection_policy_error_mapper: Final[
    ErrorMapper[PutDataProtectionPolicyErrorBody]
] = _PutDataProtectionPolicyError()
