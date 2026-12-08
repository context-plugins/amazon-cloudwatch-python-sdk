from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RumEvent(SdkBaseModel):
    id: str
    """A unique ID for this event."""

    timestamp: str
    """The exact time that this event occurred."""

    type_: str = Field(alias="type")
    """The JSON schema that denotes the type of event this is, such as a page load or a new session."""

    metadata: Optional[str] = UNSET
    """Metadata about this event, which contains a JSON serialization of the identity of the user for this session. The
    user information comes from information such as the HTTP user-agent request header and document interface."""

    details: str
    """A string containing details about the event."""


class RumEventDict(TypedDict):
    id: str
    timestamp: str
    type_: str
    metadata: NotRequired[str]
    details: str
