from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTransformerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTransformerError:
    def map(self, status_code: int, content: bytes) -> GetTransformerErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_transformer_error_mapper: Final[ErrorMapper[GetTransformerErrorBody]] = _GetTransformerError()
