from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnomalyDetectorType(str, Enum):
    SINGLE_METRIC = "SINGLE_METRIC"
    METRIC_MATH = "METRIC_MATH"

    __str__ = str.__str__


AnomalyDetectorTypeOrStr: TypeAlias = Annotated[AnomalyDetectorType | str, open_enum_validator(AnomalyDetectorType)]
