from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionsSuppressedBy(str, Enum):
    """When the value is ALARM, it means that the actions are suppressed because the suppressor alarm is in ALARM When
    the value is WaitPeriod, it means that the actions are suppressed because the composite alarm is waiting for the
    suppressor alarm to go into into the ALARM state. The maximum waiting time is as specified in
    ActionsSuppressorWaitPeriod. After this time, the composite alarm performs its actions. When the value is
    ExtensionPeriod, it means that the actions are suppressed because the composite alarm is waiting after the
    suppressor alarm went out of the ALARM state. The maximum waiting ti"""

    WAIT_PERIOD = "WaitPeriod"
    EXTENSION_PERIOD = "ExtensionPeriod"
    ALARM = "Alarm"

    __str__ = str.__str__


ActionsSuppressedByOrStr: TypeAlias = Annotated[ActionsSuppressedBy | str, open_enum_validator(ActionsSuppressedBy)]
