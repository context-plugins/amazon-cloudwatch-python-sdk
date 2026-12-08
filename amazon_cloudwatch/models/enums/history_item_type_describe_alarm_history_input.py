from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HistoryItemTypeDescribeAlarmHistoryInput(str, Enum):
    """The type of alarm histories to retrieve."""

    CONFIGURATION_UPDATE = "ConfigurationUpdate"
    STATE_UPDATE = "StateUpdate"
    ACTION = "Action"
    ALARM_CONTRIBUTOR_STATE_UPDATE = "AlarmContributorStateUpdate"
    ALARM_CONTRIBUTOR_ACTION = "AlarmContributorAction"

    __str__ = str.__str__


HistoryItemTypeDescribeAlarmHistoryInputOrStr: TypeAlias = Annotated[
    HistoryItemTypeDescribeAlarmHistoryInput | str, open_enum_validator(HistoryItemTypeDescribeAlarmHistoryInput)
]
