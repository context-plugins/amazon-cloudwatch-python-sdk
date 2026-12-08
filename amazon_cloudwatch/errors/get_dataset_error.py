from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDatasetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDatasetError:
    def map(self, status_code: int, content: bytes) -> GetDatasetErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_dataset_error_mapper: Final[ErrorMapper[GetDatasetErrorBody]] = _GetDatasetError()
