from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAlarmsInput(SdkBaseModel):
    alarm_names: list[str] = Field(alias="AlarmNames")
    """The alarms to be deleted. Do not enclose the alarm names in quote marks."""


class DeleteAlarmsInputDict(TypedDict):
    alarm_names: list[str]
