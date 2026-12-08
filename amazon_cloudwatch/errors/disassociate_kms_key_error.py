from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateKmsKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateKmsKeyError:
    def map(self, status_code: int, content: bytes) -> DisassociateKmsKeyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_kms_key_error_mapper: Final[ErrorMapper[DisassociateKmsKeyErrorBody]] = _DisassociateKmsKeyError()
