from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputFormatMetricStreamEntry(str, Enum):
    """The output format of this metric stream. Valid values are json, opentelemetry1.0, and opentelemetry0.7."""

    JSON = "json"
    OPENTELEMETRY0_7 = "opentelemetry0.7"
    OPENTELEMETRY1_0 = "opentelemetry1.0"

    __str__ = str.__str__


OutputFormatMetricStreamEntryOrStr: TypeAlias = Annotated[
    OutputFormatMetricStreamEntry | str, open_enum_validator(OutputFormatMetricStreamEntry)
]
