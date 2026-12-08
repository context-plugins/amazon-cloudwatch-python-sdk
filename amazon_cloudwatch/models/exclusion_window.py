from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recurrence_rule import RecurrenceRule, RecurrenceRuleDict
from .window import Window, WindowDict


class ExclusionWindow(SdkBaseModel):
    window: Window = Field(alias="Window")
    start_time: Optional[str] = Field(default=UNSET, alias="StartTime")
    """The start of the SLO time window exclusion. Defaults to current time if not specified."""

    recurrence_rule: Optional[RecurrenceRule] = Field(default=UNSET, alias="RecurrenceRule")
    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """A description explaining why this time period should be excluded from SLO calculations."""


class ExclusionWindowDict(TypedDict):
    window: WindowDict
    start_time: NotRequired[str]
    recurrence_rule: NotRequired[RecurrenceRuleDict]
    reason: NotRequired[str]
