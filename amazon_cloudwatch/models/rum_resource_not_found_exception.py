from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RumResourceNotFoundException(SdkBaseModel):
    message: str
    resource_name: str = Field(alias="resourceName")
    """The name of the resource that is associated with the error."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type of the resource that is associated with the error."""


class RumResourceNotFoundExceptionDict(TypedDict):
    message: str
    resource_name: str
    resource_type: NotRequired[str]
