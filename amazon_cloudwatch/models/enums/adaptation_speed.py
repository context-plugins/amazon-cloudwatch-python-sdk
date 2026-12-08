from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdaptationSpeed(str, Enum):
    """The speed at which the anomaly detection model adapts to sustained changes in the metric's baseline. Faster
    adaptation lets the model track shifting workloads sooner, but increases the chance that the model treats a real,
    lasting change as normal. Valid values: FAST - The model adapts quickly to sustained changes in the baseline. NORMAL
    - The model adapts at a moderate pace. This is the default value. SLOW - The model adapts slowly, reducing the risk
    of treating a real change as normal."""

    FAST = "FAST"
    NORMAL = "NORMAL"
    SLOW = "SLOW"

    __str__ = str.__str__


AdaptationSpeedOrStr: TypeAlias = Annotated[AdaptationSpeed | str, open_enum_validator(AdaptationSpeed)]
