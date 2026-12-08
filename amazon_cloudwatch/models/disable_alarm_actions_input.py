from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisableAlarmActionsInput(SdkBaseModel):
    alarm_names: list[str] = Field(alias="AlarmNames")
    """The names of the alarms."""


class DisableAlarmActionsInputDict(TypedDict):
    alarm_names: list[str]
