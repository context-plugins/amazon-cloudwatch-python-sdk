from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSinkRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """A name for the sink."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Assigns one or more tags (key-value pairs) to the link. Tags can help you organize and categorize your resources.
    You can also use them to scope user permissions by granting a user permission to access or change only resources
    with certain tag values. For more information about using tags to control access, see Controlling access to Amazon
    Web Services resources using tags."""


class CreateSinkRequestDict(TypedDict):
    name: str
    tags: NotRequired[dict[str, str]]
