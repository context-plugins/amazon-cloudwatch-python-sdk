from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_group_configuration import LogGroupConfiguration, LogGroupConfigurationDict
from .metric_configuration import MetricConfiguration, MetricConfigurationDict


class LinkConfiguration(SdkBaseModel):
    log_group_configuration: Optional[LogGroupConfiguration] = Field(default=UNSET, alias="LogGroupConfiguration")
    metric_configuration: Optional[MetricConfiguration] = Field(default=UNSET, alias="MetricConfiguration")


class LinkConfigurationDict(TypedDict):
    log_group_configuration: NotRequired[LogGroupConfigurationDict]
    metric_configuration: NotRequired[MetricConfigurationDict]
