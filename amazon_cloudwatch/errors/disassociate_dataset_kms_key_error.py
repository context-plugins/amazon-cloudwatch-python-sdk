from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateDatasetKmsKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateDatasetKmsKeyError:
    def map(self, status_code: int, content: bytes) -> DisassociateDatasetKmsKeyErrorBody:
        match status_code:
            case 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_dataset_kms_key_error_mapper: Final[
    ErrorMapper[DisassociateDatasetKmsKeyErrorBody]
] = _DisassociateDatasetKmsKeyError()
