from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateDatasetKmsKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateDatasetKmsKeyError:
    def map(self, status_code: int, content: bytes) -> AssociateDatasetKmsKeyErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_dataset_kms_key_error_mapper: Final[
    ErrorMapper[AssociateDatasetKmsKeyErrorBody]
] = _AssociateDatasetKmsKeyError()
