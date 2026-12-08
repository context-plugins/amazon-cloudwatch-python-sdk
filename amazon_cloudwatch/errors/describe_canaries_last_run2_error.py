from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.synthetics_internal_server_exception import SyntheticsInternalServerException
from ..models.synthetics_validation_exception import SyntheticsValidationException

DescribeCanariesLastRun2ErrorBody: TypeAlias = (
    SyntheticsValidationException | SyntheticsInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeCanariesLastRun2Error:
    def map(self, status_code: int, content: bytes) -> DescribeCanariesLastRun2ErrorBody:
        match status_code:
            case 400:
                return decode_json[SyntheticsValidationException](content)
            case 500:
                return decode_json[SyntheticsInternalServerException](content)
            case _:
                return RawError(status_code, content)


describe_canaries_last_run2_error_mapper: Final[
    ErrorMapper[DescribeCanariesLastRun2ErrorBody]
] = _DescribeCanariesLastRun2Error()
