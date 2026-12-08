from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .grouping_attribute_definition import GroupingAttributeDefinition, GroupingAttributeDefinitionDict


class GroupingConfiguration(SdkBaseModel):
    grouping_attribute_definitions: list[GroupingAttributeDefinition] = Field(alias="GroupingAttributeDefinitions")
    """An array of grouping attribute definitions that specify how services should be grouped based on various
    attributes and source keys."""

    updated_at: str = Field(alias="UpdatedAt")
    """The timestamp when this grouping configuration was last updated. When used in a raw HTTP Query API, it is
    formatted as epoch time in seconds."""


class GroupingConfigurationDict(TypedDict):
    grouping_attribute_definitions: list[GroupingAttributeDefinitionDict]
    updated_at: str
