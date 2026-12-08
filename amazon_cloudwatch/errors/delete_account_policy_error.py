from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAccountPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAccountPolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteAccountPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_account_policy_error_mapper: Final[ErrorMapper[DeleteAccountPolicyErrorBody]] = _DeleteAccountPolicyError()
