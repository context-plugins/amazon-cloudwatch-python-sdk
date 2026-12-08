from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutSubscriptionFilter(str, Enum):
    LOGS_20140328_PUT_SUBSCRIPTION_FILTER = "Logs_20140328.PutSubscriptionFilter"

    __str__ = str.__str__


XAmzTargetPutSubscriptionFilterOrStr: TypeAlias = Annotated[
    XAmzTargetPutSubscriptionFilter | str, open_enum_validator(XAmzTargetPutSubscriptionFilter)
]
