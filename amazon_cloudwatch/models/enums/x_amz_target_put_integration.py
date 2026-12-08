from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutIntegration(str, Enum):
    LOGS_20140328_PUT_INTEGRATION = "Logs_20140328.PutIntegration"

    __str__ = str.__str__


XAmzTargetPutIntegrationOrStr: TypeAlias = Annotated[
    XAmzTargetPutIntegration | str, open_enum_validator(XAmzTargetPutIntegration)
]
