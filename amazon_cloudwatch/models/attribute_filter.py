from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttributeFilter(SdkBaseModel):
    attribute_filter_name: str = Field(alias="AttributeFilterName")
    """The name of the attribute to filter by, such as Platform, Environment, or BusinessUnit."""

    attribute_filter_values: list[str] = Field(alias="AttributeFilterValues")
    """An array of values to match for the specified attribute. Services that have any of these values for the attribute
    will be included in the results."""


class AttributeFilterDict(TypedDict):
    attribute_filter_name: str
    attribute_filter_values: list[str]
