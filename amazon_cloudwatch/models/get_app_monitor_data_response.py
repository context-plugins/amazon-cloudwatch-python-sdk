from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAppMonitorDataResponse(SdkBaseModel):
    events: Optional[list[str]] = Field(default=UNSET, alias="Events")
    """The events that RUM collected that match your request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent operation to retrieve the next set of results."""


class GetAppMonitorDataResponseDict(TypedDict):
    events: NotRequired[list[str]]
    next_token: NotRequired[str]
