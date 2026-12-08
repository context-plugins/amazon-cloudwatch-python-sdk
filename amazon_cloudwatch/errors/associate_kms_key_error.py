from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateKmsKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateKmsKeyError:
    def map(self, status_code: int, content: bytes) -> AssociateKmsKeyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_kms_key_error_mapper: Final[ErrorMapper[AssociateKmsKeyErrorBody]] = _AssociateKmsKeyError()
