from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApplicationSignalsResourceNotFoundException(SdkBaseModel):
    resource_type: str = Field(alias="ResourceType")
    """The resource type is not valid."""

    resource_id: str = Field(alias="ResourceId")
    """Can't find the resource id."""

    message: str = Field(alias="Message")


class ApplicationSignalsResourceNotFoundExceptionDict(TypedDict):
    resource_type: str
    resource_id: str
    message: str
