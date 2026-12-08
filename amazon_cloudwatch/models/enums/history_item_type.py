from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HistoryItemType(str, Enum):
    """The type of alarm history item."""

    CONFIGURATION_UPDATE = "ConfigurationUpdate"
    STATE_UPDATE = "StateUpdate"
    ACTION = "Action"
    ALARM_CONTRIBUTOR_STATE_UPDATE = "AlarmContributorStateUpdate"
    ALARM_CONTRIBUTOR_ACTION = "AlarmContributorAction"

    __str__ = str.__str__


HistoryItemTypeOrStr: TypeAlias = Annotated[HistoryItemType | str, open_enum_validator(HistoryItemType)]
