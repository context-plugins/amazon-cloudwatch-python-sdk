from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLogPatternRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    pattern_set_name: str = Field(alias="PatternSetName")
    """The name of the log pattern set."""

    pattern_name: str = Field(alias="PatternName")
    """The name of the log pattern."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the resource group owner."""


class DescribeLogPatternRequestDict(TypedDict):
    resource_group_name: str
    pattern_set_name: str
    pattern_name: str
    account_id: NotRequired[str]
