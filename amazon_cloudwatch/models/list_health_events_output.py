from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .health_event import HealthEvent, HealthEventDict


class ListHealthEventsOutput(SdkBaseModel):
    health_events: list[HealthEvent] = Field(alias="HealthEvents")
    """A list of health events."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. You receive this token from a previous call."""


class ListHealthEventsOutputDict(TypedDict):
    health_events: list[HealthEventDict]
    next_token: NotRequired[str]
