from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetIntegration(str, Enum):
    LOGS_20140328_GET_INTEGRATION = "Logs_20140328.GetIntegration"

    __str__ = str.__str__


XAmzTargetGetIntegrationOrStr: TypeAlias = Annotated[
    XAmzTargetGetIntegration | str, open_enum_validator(XAmzTargetGetIntegration)
]
