from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutlierFilteringStrength(str, Enum):
    """The aggressiveness with which CloudWatch filters outliers from the metric data that the anomaly detection model
    uses. Stronger filtering excludes more extreme values, which can produce a tighter band of expected values but may
    also suppress legitimate spikes. Valid values: MINIMAL - Excludes only the most extreme outliers. MODERATE -
    Excludes a moderate range of outliers. This is the default value. STRICT - Excludes a wider range of outliers, which
    can suppress legitimate spikes."""

    MINIMAL = "MINIMAL"
    MODERATE = "MODERATE"
    STRICT = "STRICT"

    __str__ = str.__str__


OutlierFilteringStrengthOrStr: TypeAlias = Annotated[
    OutlierFilteringStrength | str, open_enum_validator(OutlierFilteringStrength)
]
