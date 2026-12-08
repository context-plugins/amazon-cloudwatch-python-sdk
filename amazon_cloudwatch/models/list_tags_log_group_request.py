from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsLogGroupRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""


class ListTagsLogGroupRequestDict(TypedDict):
    log_group_name: str
