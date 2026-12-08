from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TestResult(str, Enum):
    """Specifies the status of canary script for this run. When Synthetics tries to determine the status but fails, the
    result is marked as UNKNOWN. For the overall status of canary run, see State."""

    PASSED = "PASSED"
    FAILED = "FAILED"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


TestResultOrStr: TypeAlias = Annotated[TestResult | str, open_enum_validator(TestResult)]
