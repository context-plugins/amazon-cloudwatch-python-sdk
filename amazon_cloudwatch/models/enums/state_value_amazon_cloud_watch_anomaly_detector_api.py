from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateValueAmazonCloudWatchAnomalyDetectorApi(str, Enum):
    """The current status of the anomaly detector's training."""

    PENDING_TRAINING = "PENDING_TRAINING"
    TRAINED_INSUFFICIENT_DATA = "TRAINED_INSUFFICIENT_DATA"
    TRAINED = "TRAINED"

    __str__ = str.__str__


StateValueAmazonCloudWatchAnomalyDetectorApiOrStr: TypeAlias = Annotated[
    StateValueAmazonCloudWatchAnomalyDetectorApi | str,
    open_enum_validator(StateValueAmazonCloudWatchAnomalyDetectorApi),
]
