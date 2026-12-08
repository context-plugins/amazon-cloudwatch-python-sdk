from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDelivery(str, Enum):
    LOGS_20140328_DELETE_DELIVERY = "Logs_20140328.DeleteDelivery"

    __str__ = str.__str__


XAmzTargetDeleteDeliveryOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDelivery | str, open_enum_validator(XAmzTargetDeleteDelivery)
]
