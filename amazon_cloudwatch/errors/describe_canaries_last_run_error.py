from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.synthetics_internal_server_exception import SyntheticsInternalServerException
from ..models.synthetics_validation_exception import SyntheticsValidationException

DescribeCanariesLastRunErrorBody: TypeAlias = (
    SyntheticsValidationException | SyntheticsInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeCanariesLastRunError:
    def map(self, status_code: int, content: bytes) -> DescribeCanariesLastRunErrorBody:
        match status_code:
            case 400:
                return decode_json[SyntheticsValidationException](content)
            case 500:
                return decode_json[SyntheticsInternalServerException](content)
            case _:
                return RawError(status_code, content)


describe_canaries_last_run_error_mapper: Final[
    ErrorMapper[DescribeCanariesLastRunErrorBody]
] = _DescribeCanariesLastRunError()
