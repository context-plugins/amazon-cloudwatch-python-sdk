from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutStorageTierPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutStorageTierPolicyError:
    def map(self, status_code: int, content: bytes) -> PutStorageTierPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_storage_tier_policy_error_mapper: Final[ErrorMapper[PutStorageTierPolicyErrorBody]] = _PutStorageTierPolicyError()
