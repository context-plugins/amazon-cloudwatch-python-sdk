from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetStorageTierPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetStorageTierPolicyError:
    def map(self, status_code: int, content: bytes) -> GetStorageTierPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_storage_tier_policy_error_mapper: Final[ErrorMapper[GetStorageTierPolicyErrorBody]] = _GetStorageTierPolicyError()
