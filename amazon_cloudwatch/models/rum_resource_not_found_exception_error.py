from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RumResourceNotFoundExceptionError(SdkBaseModel):
    message: str
    resource_name: str = Field(alias="resourceName")
    """The name of the resource that is associated with the error."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type of the resource that is associated with the error."""


class RumResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    resource_name: str
    resource_type: NotRequired[str]
