from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.synthetics_internal_server_exception import SyntheticsInternalServerException
from ..models.synthetics_validation_exception import SyntheticsValidationException

DescribeRuntimeVersionsErrorBody: TypeAlias = (
    SyntheticsValidationException | SyntheticsInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeRuntimeVersionsError:
    def map(self, status_code: int, content: bytes) -> DescribeRuntimeVersionsErrorBody:
        match status_code:
            case 400:
                return decode_json[SyntheticsValidationException](content)
            case 500:
                return decode_json[SyntheticsInternalServerException](content)
            case _:
                return RawError(status_code, content)


describe_runtime_versions_error_mapper: Final[
    ErrorMapper[DescribeRuntimeVersionsErrorBody]
] = _DescribeRuntimeVersionsError()
