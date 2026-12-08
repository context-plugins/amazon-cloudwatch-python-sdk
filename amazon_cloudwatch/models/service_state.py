from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_filter import AttributeFilter, AttributeFilterDict
from .change_event import ChangeEvent, ChangeEventDict


class ServiceState(SdkBaseModel):
    attribute_filters: Optional[list[AttributeFilter]] = Field(default=UNSET, alias="AttributeFilters")
    """The attribute filters that were applied when retrieving this service state information."""

    service: dict[str, str] = Field(alias="Service")
    """The key attributes that identify this service, including Type, Name, and Environment information."""

    latest_change_events: list[ChangeEvent] = Field(alias="LatestChangeEvents")
    """An array containing the most recent change events for this service, such as deployments, with information about
    when they occurred and who initiated them."""


class ServiceStateDict(TypedDict):
    attribute_filters: NotRequired[list[AttributeFilterDict]]
    service: dict[str, str]
    latest_change_events: list[ChangeEventDict]
