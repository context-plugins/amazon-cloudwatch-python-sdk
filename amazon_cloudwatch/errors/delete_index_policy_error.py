from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteIndexPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteIndexPolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteIndexPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_index_policy_error_mapper: Final[ErrorMapper[DeleteIndexPolicyErrorBody]] = _DeleteIndexPolicyError()
