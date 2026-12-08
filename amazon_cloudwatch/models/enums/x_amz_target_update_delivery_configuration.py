from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDeliveryConfiguration(str, Enum):
    LOGS_20140328_UPDATE_DELIVERY_CONFIGURATION = "Logs_20140328.UpdateDeliveryConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateDeliveryConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDeliveryConfiguration | str, open_enum_validator(XAmzTargetUpdateDeliveryConfiguration)
]
