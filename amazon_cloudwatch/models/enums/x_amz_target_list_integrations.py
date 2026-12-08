from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListIntegrations(str, Enum):
    LOGS_20140328_LIST_INTEGRATIONS = "Logs_20140328.ListIntegrations"

    __str__ = str.__str__


XAmzTargetListIntegrationsOrStr: TypeAlias = Annotated[
    XAmzTargetListIntegrations | str, open_enum_validator(XAmzTargetListIntegrations)
]
