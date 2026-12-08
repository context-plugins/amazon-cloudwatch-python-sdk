from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_signals_metric_data_query import (
    ApplicationSignalsMetricDataQuery,
    ApplicationSignalsMetricDataQueryDict,
)
from .composite_sli_config import CompositeSliConfig, CompositeSliConfigDict
from .dependency_config import DependencyConfig, DependencyConfigDict
from .enums.metric_type_variant_apdjyh import MetricTypeVariantApdjyhOrStr
from .metric_source import MetricSource, MetricSourceDict


class ServiceLevelIndicatorMetricConfig(SdkBaseModel):
    key_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="KeyAttributes")
    """If this SLO is related to a metric collected by Application Signals, you must use this field to specify which
    service the SLO metric is related to. To do so, you must specify at least the Type, Name, and Environment
    attributes. This is a string-to-string map. It can include the following fields. Type designates the type of object
    this is. ResourceType specifies the type of the resource. This field is used only when the value of the Type field
    is Resource or AWS::Resource. Name specifies the name of the object. This is used only if the value of the Type
    field is Service, RemoteService, or AWS::"""

    operation_name: Optional[str] = Field(default=UNSET, alias="OperationName")
    """If the SLO is to monitor a specific operation of the service, use this field to specify the name of that
    operation."""

    metric_type: Optional[MetricTypeVariantApdjyhOrStr] = Field(default=UNSET, alias="MetricType")
    """If the SLO is to monitor either the LATENCY or AVAILABILITY metric that Application Signals collects, use this
    field to specify which of those metrics is used."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the CloudWatch metric to use for the SLO, when using a custom metric rather than Application Signals
    standard metrics."""

    statistic: Optional[str] = Field(default=UNSET, alias="Statistic")
    """The statistic to use for comparison to the threshold. It can be any CloudWatch statistic or extended statistic.
    For more information about statistics, see CloudWatch statistics definitions."""

    period_seconds: Optional[int] = Field(default=UNSET, alias="PeriodSeconds")
    """The number of seconds to use as the period for SLO evaluation. Your application's performance is compared to the
    SLI during each period. For each period, the application is determined to have either achieved or not achieved the
    necessary performance."""

    metric_source: Optional[MetricSource] = Field(default=UNSET, alias="MetricSource")
    metric_data_queries: Optional[list[ApplicationSignalsMetricDataQuery]] = Field(
        default=UNSET, alias="MetricDataQueries"
    )
    """If this SLO monitors a CloudWatch metric or the result of a CloudWatch metric math expression, use this structure
    to specify that metric or expression."""

    dependency_config: Optional[DependencyConfig] = Field(default=UNSET, alias="DependencyConfig")
    composite_sli_config: Optional[CompositeSliConfig] = Field(default=UNSET, alias="CompositeSliConfig")


class ServiceLevelIndicatorMetricConfigDict(TypedDict):
    key_attributes: NotRequired[dict[str, str]]
    operation_name: NotRequired[str]
    metric_type: NotRequired[MetricTypeVariantApdjyhOrStr]
    metric_name: NotRequired[str]
    statistic: NotRequired[str]
    period_seconds: NotRequired[int]
    metric_source: NotRequired[MetricSourceDict]
    metric_data_queries: NotRequired[list[ApplicationSignalsMetricDataQueryDict]]
    dependency_config: NotRequired[DependencyConfigDict]
    composite_sli_config: NotRequired[CompositeSliConfigDict]
