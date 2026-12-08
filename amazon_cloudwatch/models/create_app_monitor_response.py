from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateAppMonitorResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique ID of the new app monitor."""


class CreateAppMonitorResponseDict(TypedDict):
    id: NotRequired[str]
