from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLogPatternRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    pattern_set_name: str = Field(alias="PatternSetName")
    """The name of the log pattern set."""

    pattern_name: str = Field(alias="PatternName")
    """The name of the log pattern."""


class DeleteLogPatternRequestDict(TypedDict):
    resource_group_name: str
    pattern_set_name: str
    pattern_name: str
