from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_location import ClientLocation, ClientLocationDict


class GetInternetEventOutput(SdkBaseModel):
    event_id: str = Field(alias="EventId")
    """The internally-generated identifier of an internet event."""

    event_arn: str = Field(alias="EventArn")
    """The Amazon Resource Name (ARN) of the internet event."""

    started_at: str = Field(alias="StartedAt")
    """The time when the internet event started."""

    ended_at: Optional[str] = Field(default=UNSET, alias="EndedAt")
    """The time when the internet event ended. If the event hasn't ended yet, this value is empty."""

    client_location: ClientLocation = Field(alias="ClientLocation")
    event_type: str = Field(alias="EventType")
    """The type of network impairment."""

    event_status: str = Field(alias="EventStatus")
    """The status of the internet event."""


class GetInternetEventOutputDict(TypedDict):
    event_id: str
    event_arn: str
    started_at: str
    ended_at: NotRequired[str]
    client_location: ClientLocationDict
    event_type: str
    event_status: str
