from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListAlarmMuteRulesInput(str, Enum):
    SCHEDULED = "SCHEDULED"
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


StatusListAlarmMuteRulesInputOrStr: TypeAlias = Annotated[
    StatusListAlarmMuteRulesInput | str, open_enum_validator(StatusListAlarmMuteRulesInput)
]
