from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_metrics_configuration import ResourceMetricsConfiguration, ResourceMetricsConfigurationDict


class CreateResourceMetricsConfigurationOutput(SdkBaseModel):
    resource_metrics_configuration: ResourceMetricsConfiguration = Field(alias="ResourceMetricsConfiguration")


class CreateResourceMetricsConfigurationOutputDict(TypedDict):
    resource_metrics_configuration: ResourceMetricsConfigurationDict
