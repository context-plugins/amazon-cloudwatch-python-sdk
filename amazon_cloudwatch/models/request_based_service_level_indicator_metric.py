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
from .enums.metric_type import MetricTypeOrStr
from .metric_source import MetricSource, MetricSourceDict
from .monitored_request_count_metric_data_queries import (
    MonitoredRequestCountMetricDataQueries,
    MonitoredRequestCountMetricDataQueriesDict,
)


class RequestBasedServiceLevelIndicatorMetric(SdkBaseModel):
    key_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="KeyAttributes")
    """This is a string-to-string map that contains information about the type of object that this SLO is related to. It
    can include the following fields. Type designates the type of object that this SLO is related to. ResourceType
    specifies the type of the resource. This field is used only when the value of the Type field is Resource or
    AWS::Resource. Name specifies the name of the object. This is used only if the value of the Type field is Service,
    RemoteService, or AWS::Service. Identifier identifies the resource objects of this resource. This is used only if
    the value of the Type field is Resourc"""

    operation_name: Optional[str] = Field(default=UNSET, alias="OperationName")
    """If the SLO monitors a specific operation of the service, this field displays that operation name."""

    metric_type: Optional[MetricTypeOrStr] = Field(default=UNSET, alias="MetricType")
    """If the SLO monitors either the LATENCY or AVAILABILITY metric that Application Signals collects, this field
    displays which of those metrics is used."""

    total_request_count_metric: list[ApplicationSignalsMetricDataQuery] = Field(alias="TotalRequestCountMetric")
    """This structure defines the metric that is used as the "total requests" number for a request-based SLO. The number
    observed for this metric is divided by the number of "good requests" or "bad requests" that is observed for the
    metric defined in MonitoredRequestCountMetric."""

    monitored_request_count_metric: MonitoredRequestCountMetricDataQueries = Field(alias="MonitoredRequestCountMetric")
    """Exactly one member is set."""

    dependency_config: Optional[DependencyConfig] = Field(default=UNSET, alias="DependencyConfig")
    metric_source: Optional[MetricSource] = Field(default=UNSET, alias="MetricSource")
    composite_sli_config: Optional[CompositeSliConfig] = Field(default=UNSET, alias="CompositeSliConfig")


class RequestBasedServiceLevelIndicatorMetricDict(TypedDict):
    key_attributes: NotRequired[dict[str, str]]
    operation_name: NotRequired[str]
    metric_type: NotRequired[MetricTypeOrStr]
    total_request_count_metric: list[ApplicationSignalsMetricDataQueryDict]
    monitored_request_count_metric: MonitoredRequestCountMetricDataQueriesDict
    dependency_config: NotRequired[DependencyConfigDict]
    metric_source: NotRequired[MetricSourceDict]
    composite_sli_config: NotRequired[CompositeSliConfigDict]
