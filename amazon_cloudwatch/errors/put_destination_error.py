from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutDestinationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutDestinationError:
    def map(self, status_code: int, content: bytes) -> PutDestinationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_destination_error_mapper: Final[ErrorMapper[PutDestinationErrorBody]] = _PutDestinationError()
