from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutResourcePolicy2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutResourcePolicy2Error:
    def map(self, status_code: int, content: bytes) -> PutResourcePolicy2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_resource_policy2_error_mapper: Final[ErrorMapper[PutResourcePolicy2ErrorBody]] = _PutResourcePolicy2Error()
