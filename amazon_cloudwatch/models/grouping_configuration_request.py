from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .grouping_attribute_definition import GroupingAttributeDefinition, GroupingAttributeDefinitionDict


class GroupingConfigurationRequest(SdkBaseModel):
    grouping_attribute_definitions: list[GroupingAttributeDefinition] = Field(alias="GroupingAttributeDefinitions")
    """An array of grouping attribute definitions that specify how services should be grouped. Each definition includes
    a friendly name, source keys to derive the grouping value from, and an optional default value."""


class GroupingConfigurationRequestDict(TypedDict):
    grouping_attribute_definitions: list[GroupingAttributeDefinitionDict]
