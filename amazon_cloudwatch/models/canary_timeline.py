from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CanaryTimeline(SdkBaseModel):
    created: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Created")
    """The date and time the canary was created."""

    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The date and time the canary was most recently modified."""

    last_started: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastStarted")
    """The date and time that the canary's most recent run started."""

    last_stopped: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastStopped")
    """The date and time that the canary's most recent run ended."""


class CanaryTimelineDict(TypedDict):
    created: NotRequired[RFC3339DateTime]
    last_modified: NotRequired[RFC3339DateTime]
    last_started: NotRequired[RFC3339DateTime]
    last_stopped: NotRequired[RFC3339DateTime]
