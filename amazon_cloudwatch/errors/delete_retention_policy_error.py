from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRetentionPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRetentionPolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteRetentionPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_retention_policy_error_mapper: Final[ErrorMapper[DeleteRetentionPolicyErrorBody]] = _DeleteRetentionPolicyError()
