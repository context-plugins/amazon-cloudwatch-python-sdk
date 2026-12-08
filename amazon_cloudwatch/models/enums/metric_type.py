from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricType(str, Enum):
    """If the SLO monitors either the LATENCY or AVAILABILITY metric that Application Signals collects, this field
    displays which of those metrics is used."""

    LATENCY = "LATENCY"
    AVAILABILITY = "AVAILABILITY"

    __str__ = str.__str__


MetricTypeOrStr: TypeAlias = Annotated[MetricType | str, open_enum_validator(MetricType)]
