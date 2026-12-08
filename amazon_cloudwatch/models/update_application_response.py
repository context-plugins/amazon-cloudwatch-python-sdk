from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_info import ApplicationInfo, ApplicationInfoDict


class UpdateApplicationResponse(SdkBaseModel):
    application_info: Optional[ApplicationInfo] = Field(default=UNSET, alias="ApplicationInfo")


class UpdateApplicationResponseDict(TypedDict):
    application_info: NotRequired[ApplicationInfoDict]
