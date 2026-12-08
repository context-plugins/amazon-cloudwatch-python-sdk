from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique ID of the group."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the group."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the group."""


class GroupSummaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
