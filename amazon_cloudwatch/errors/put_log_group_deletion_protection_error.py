from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutLogGroupDeletionProtectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutLogGroupDeletionProtectionError:
    def map(self, status_code: int, content: bytes) -> PutLogGroupDeletionProtectionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_log_group_deletion_protection_error_mapper: Final[
    ErrorMapper[PutLogGroupDeletionProtectionErrorBody]
] = _PutLogGroupDeletionProtectionError()
