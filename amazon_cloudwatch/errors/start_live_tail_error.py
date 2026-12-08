from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartLiveTailErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartLiveTailError:
    def map(self, status_code: int, content: bytes) -> StartLiveTailErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_live_tail_error_mapper: Final[ErrorMapper[StartLiveTailErrorBody]] = _StartLiveTailError()
