from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagLogGroupRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""

    tags: dict[str, str]
    """The key-value pairs to use for the tags."""


class TagLogGroupRequestDict(TypedDict):
    log_group_name: str
    tags: dict[str, str]
