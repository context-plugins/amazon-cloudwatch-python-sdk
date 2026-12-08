from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .schedule import Schedule, ScheduleDict


class Rule(SdkBaseModel):
    schedule: Schedule = Field(alias="Schedule")


class RuleDict(TypedDict):
    schedule: ScheduleDict
