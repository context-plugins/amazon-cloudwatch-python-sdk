from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RecurrenceRule(SdkBaseModel):
    expression: str = Field(alias="Expression")
    """A cron or rate expression that specifies the schedule for the exclusion window."""


class RecurrenceRuleDict(TypedDict):
    expression: str
