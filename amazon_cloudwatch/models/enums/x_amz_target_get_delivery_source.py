from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDeliverySource(str, Enum):
    LOGS_20140328_GET_DELIVERY_SOURCE = "Logs_20140328.GetDeliverySource"

    __str__ = str.__str__


XAmzTargetGetDeliverySourceOrStr: TypeAlias = Annotated[
    XAmzTargetGetDeliverySource | str, open_enum_validator(XAmzTargetGetDeliverySource)
]
