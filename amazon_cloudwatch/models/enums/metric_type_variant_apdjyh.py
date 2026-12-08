from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricTypeVariantApdjyh(str, Enum):
    """If the SLO is to monitor either the LATENCY or AVAILABILITY metric that Application Signals collects, use this
    field to specify which of those metrics is used."""

    LATENCY = "LATENCY"
    AVAILABILITY = "AVAILABILITY"

    __str__ = str.__str__


MetricTypeVariantApdjyhOrStr: TypeAlias = Annotated[
    MetricTypeVariantApdjyh | str, open_enum_validator(MetricTypeVariantApdjyh)
]
