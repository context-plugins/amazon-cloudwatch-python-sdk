from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonCloudWatchOperationsApi(str, Enum):
    """Indicates the current state of this anomaly. If it is still being treated as an anomaly, the value is Active. If
    you have suppressed this anomaly by using the UpdateAnomaly operation, the value is Suppressed. If this behavior is
    now considered to be normal, the value is Baseline."""

    ACTIVE = "Active"
    SUPPRESSED = "Suppressed"
    BASELINE = "Baseline"

    __str__ = str.__str__


StateAmazonCloudWatchOperationsApiOrStr: TypeAlias = Annotated[
    StateAmazonCloudWatchOperationsApi | str, open_enum_validator(StateAmazonCloudWatchOperationsApi)
]
