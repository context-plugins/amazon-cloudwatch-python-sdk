from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationinsightsInternalServerException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class ApplicationinsightsInternalServerExceptionDict(TypedDict):
    message: NotRequired[str]
