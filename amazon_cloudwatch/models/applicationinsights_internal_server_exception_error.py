from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationinsightsInternalServerExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class ApplicationinsightsInternalServerExceptionErrorDict(TypedDict):
    message: NotRequired[str]
