from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAttachedLinksItem(SdkBaseModel):
    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The label that was assigned to this link at creation, with the variables resolved to their actual values."""

    link_arn: Optional[str] = Field(default=UNSET, alias="LinkArn")
    """The ARN of the link."""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """The resource types supported by this link."""


class ListAttachedLinksItemDict(TypedDict):
    label: NotRequired[str]
    link_arn: NotRequired[str]
    resource_types: NotRequired[list[str]]
