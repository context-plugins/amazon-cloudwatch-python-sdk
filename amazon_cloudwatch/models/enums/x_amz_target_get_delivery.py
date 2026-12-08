from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDelivery(str, Enum):
    LOGS_20140328_GET_DELIVERY = "Logs_20140328.GetDelivery"

    __str__ = str.__str__


XAmzTargetGetDeliveryOrStr: TypeAlias = Annotated[
    XAmzTargetGetDelivery | str, open_enum_validator(XAmzTargetGetDelivery)
]
