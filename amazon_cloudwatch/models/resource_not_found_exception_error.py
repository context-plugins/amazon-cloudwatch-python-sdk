from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    message: Optional[str] = Field(default=UNSET, alias="Message")


class ResourceNotFoundExceptionErrorDict(TypedDict):
    resource_type: NotRequired[str]
    resource_id: NotRequired[str]
    message: NotRequired[str]
