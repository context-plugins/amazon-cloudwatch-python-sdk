from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name for the group. It can include any Unicode characters. The names for all groups in your account, across
    all Regions, must be unique."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the group. You can associate as many as 50 tags with a group. Tags
    can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a
    user permission to access or change only the resources that have certain tag values."""


class GroupRequestDict(TypedDict):
    name: str
    tags: NotRequired[dict[str, str]]
