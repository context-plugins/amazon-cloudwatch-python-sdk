from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Group(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique ID of the group."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the group."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the group."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The list of key-value pairs that are associated with the canary."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The date and time that the group was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The date and time that the group was most recently updated."""


class GroupDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    created_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
