from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .grouping_attribute_definition import GroupingAttributeDefinition, GroupingAttributeDefinitionDict


class ListGroupingAttributeDefinitionsOutput(SdkBaseModel):
    grouping_attribute_definitions: list[GroupingAttributeDefinition] = Field(alias="GroupingAttributeDefinitions")
    """An array of structures, where each structure contains information about one grouping attribute definition,
    including the grouping name, source keys, and default values."""

    updated_at: Optional[str] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp when the grouping configuration was last updated. When used in a raw HTTP Query API, it is
    formatted as epoch time in seconds."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value in your next use of this API to get the next set of grouping attribute definitions."""


class ListGroupingAttributeDefinitionsOutputDict(TypedDict):
    grouping_attribute_definitions: list[GroupingAttributeDefinitionDict]
    updated_at: NotRequired[str]
    next_token: NotRequired[str]
