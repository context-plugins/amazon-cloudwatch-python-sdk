from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConfigurationTemplatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConfigurationTemplatesError:
    def map(self, status_code: int, content: bytes) -> DescribeConfigurationTemplatesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_configuration_templates_error_mapper: Final[
    ErrorMapper[DescribeConfigurationTemplatesErrorBody]
] = _DescribeConfigurationTemplatesError()
