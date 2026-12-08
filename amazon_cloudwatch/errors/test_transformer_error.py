from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TestTransformerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TestTransformerError:
    def map(self, status_code: int, content: bytes) -> TestTransformerErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


test_transformer_error_mapper: Final[ErrorMapper[TestTransformerErrorBody]] = _TestTransformerError()
