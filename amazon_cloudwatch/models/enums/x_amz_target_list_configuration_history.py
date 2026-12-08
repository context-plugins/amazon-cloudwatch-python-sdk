from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListConfigurationHistory(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_LIST_CONFIGURATION_HISTORY = "EC2WindowsBarleyService.ListConfigurationHistory"

    __str__ = str.__str__


XAmzTargetListConfigurationHistoryOrStr: TypeAlias = Annotated[
    XAmzTargetListConfigurationHistory | str, open_enum_validator(XAmzTargetListConfigurationHistory)
]
