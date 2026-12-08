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
from .monitored_request_count_metric_data_queries import (
    MonitoredRequestCountMetricDataQueries,
    MonitoredRequestCountMetricDataQueriesDict,
)


class RequestBasedServiceLevelIndicatorMetricConfig(SdkBaseModel):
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

    total_request_count_metric: Optional[list[ApplicationSignalsMetricDataQuery]] = Field(
        default=UNSET, alias="TotalRequestCountMetric"
    )
    """Use this structure to define the metric that you want to use as the "total requests" number for a request-based
    SLO. This result will be divided by the "good request" or "bad request" value defined in
    MonitoredRequestCountMetric."""

    monitored_request_count_metric: Optional[MonitoredRequestCountMetricDataQueries] = Field(
        default=UNSET, alias="MonitoredRequestCountMetric"
    )
    """Exactly one member is set."""

    dependency_config: Optional[DependencyConfig] = Field(default=UNSET, alias="DependencyConfig")
    metric_source: Optional[MetricSource] = Field(default=UNSET, alias="MetricSource")
    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the metric for SLOs on resources other than Application Signals services."""

    composite_sli_config: Optional[CompositeSliConfig] = Field(default=UNSET, alias="CompositeSliConfig")


class RequestBasedServiceLevelIndicatorMetricConfigDict(TypedDict):
    key_attributes: NotRequired[dict[str, str]]
    operation_name: NotRequired[str]
    metric_type: NotRequired[MetricTypeVariantApdjyhOrStr]
    total_request_count_metric: NotRequired[list[ApplicationSignalsMetricDataQueryDict]]
    monitored_request_count_metric: NotRequired[MonitoredRequestCountMetricDataQueriesDict]
    dependency_config: NotRequired[DependencyConfigDict]
    metric_source: NotRequired[MetricSourceDict]
    metric_name: NotRequired[str]
    composite_sli_config: NotRequired[CompositeSliConfigDict]
