from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .grouping_configuration import GroupingConfiguration, GroupingConfigurationDict


class PutGroupingConfigurationOutput(SdkBaseModel):
    grouping_configuration: GroupingConfiguration = Field(alias="GroupingConfiguration")


class PutGroupingConfigurationOutputDict(TypedDict):
    grouping_configuration: GroupingConfigurationDict
