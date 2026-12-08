from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.change_event_type import ChangeEventTypeOrStr


class ChangeEvent(SdkBaseModel):
    timestamp: str = Field(alias="Timestamp")
    """The timestamp when this change event occurred. When used in a raw HTTP Query API, it is formatted as epoch time
    in seconds."""

    account_id: str = Field(alias="AccountId")
    """The Amazon Web Services account ID where this change event occurred."""

    region: str = Field(alias="Region")
    """The Amazon Web Services region where this change event occurred."""

    entity: dict[str, str] = Field(alias="Entity")
    """The entity (service or resource) that was affected by this change event, including its key attributes. This is a
    string-to-string map. It can include the following fields. Type designates the type of object this is. ResourceType
    specifies the type of the resource. This field is used only when the value of the Type field is Resource or
    AWS::Resource. Name specifies the name of the object. This is used only if the value of the Type field is Service,
    RemoteService, or AWS::Service. Identifier identifies the resource objects of this resource. This is used only if
    the value of the Type field is Res"""

    change_event_type: ChangeEventTypeOrStr = Field(alias="ChangeEventType")
    """The type of change event that occurred, such as DEPLOYMENT."""

    event_id: str = Field(alias="EventId")
    """A unique identifier for this change event. For CloudTrail-based events, this is the CloudTrail event id. For
    other events, this will be Unknown."""

    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user who initiated this change event, if available."""

    event_name: Optional[str] = Field(default=UNSET, alias="EventName")
    """The name or description of this change event."""


class ChangeEventDict(TypedDict):
    timestamp: str
    account_id: str
    region: str
    entity: dict[str, str]
    change_event_type: ChangeEventTypeOrStr
    event_id: str
    user_name: NotRequired[str]
    event_name: NotRequired[str]
