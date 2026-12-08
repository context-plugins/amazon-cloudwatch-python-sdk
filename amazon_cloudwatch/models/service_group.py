from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceGroup(SdkBaseModel):
    group_name: str = Field(alias="GroupName")
    """The name of the grouping attribute, such as BusinessUnit or Environment."""

    group_value: str = Field(alias="GroupValue")
    """The value of the grouping attribute for this service, such as Payments or Production."""

    group_source: str = Field(alias="GroupSource")
    """The source of the grouping attribute, such as TAG, OTEL, or DEFAULT."""

    group_identifier: str = Field(alias="GroupIdentifier")
    """A unique identifier for this grouping attribute value, used for filtering and API operations."""


class ServiceGroupDict(TypedDict):
    group_name: str
    group_value: str
    group_source: str
    group_identifier: str
