from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupingAttributeDefinition(SdkBaseModel):
    grouping_name: str = Field(alias="GroupingName")
    """The friendly name for this grouping attribute, such as BusinessUnit or Environment. This name is used to identify
    the grouping in the console and APIs."""

    grouping_source_keys: Optional[list[str]] = Field(default=UNSET, alias="GroupingSourceKeys")
    """An array of source keys used to derive the grouping attribute value from telemetry data, Amazon Web Services
    tags, or other sources. For example, ["business_unit", "team"] would look for values in those fields."""

    default_grouping_value: Optional[str] = Field(default=UNSET, alias="DefaultGroupingValue")
    """The default value to use for this grouping attribute when no value can be derived from the source keys. This
    ensures all services have a grouping value even if the source data is missing."""


class GroupingAttributeDefinitionDict(TypedDict):
    grouping_name: str
    grouping_source_keys: NotRequired[list[str]]
    default_grouping_value: NotRequired[str]
