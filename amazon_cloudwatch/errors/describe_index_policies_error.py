from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeIndexPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeIndexPoliciesError:
    def map(self, status_code: int, content: bytes) -> DescribeIndexPoliciesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_index_policies_error_mapper: Final[ErrorMapper[DescribeIndexPoliciesErrorBody]] = _DescribeIndexPoliciesError()
