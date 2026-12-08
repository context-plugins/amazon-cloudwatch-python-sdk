from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAccountPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAccountPoliciesError:
    def map(self, status_code: int, content: bytes) -> DescribeAccountPoliciesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_account_policies_error_mapper: Final[
    ErrorMapper[DescribeAccountPoliciesErrorBody]
] = _DescribeAccountPoliciesError()
