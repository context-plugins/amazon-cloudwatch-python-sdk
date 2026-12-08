from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagLogGroupRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""

    tags: list[str]
    """The tag keys. The corresponding tags are removed from the log group."""


class UntagLogGroupRequestDict(TypedDict):
    log_group_name: str
    tags: list[str]
