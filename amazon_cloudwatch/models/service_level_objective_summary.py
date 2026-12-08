from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .composite_sli_config import CompositeSliConfig, CompositeSliConfigDict
from .dependency_config import DependencyConfig, DependencyConfigDict
from .enums.evaluation_type_service_level_objective_summary import EvaluationTypeServiceLevelObjectiveSummaryOrStr
from .enums.metric_source_type import MetricSourceTypeOrStr
from .metric_source import MetricSource, MetricSourceDict


class ServiceLevelObjectiveSummary(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The ARN of this service level objective."""

    name: str = Field(alias="Name")
    """The name of the service level objective."""

    key_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="KeyAttributes")
    """This is a string-to-string map. It can include the following fields. Type designates the type of object this
    service level objective is for. ResourceType specifies the type of the resource. This field is used only when the
    value of the Type field is Resource or AWS::Resource. Name specifies the name of the object. This is used only if
    the value of the Type field is Service, RemoteService, or AWS::Service. Identifier identifies the resource objects
    of this resource. This is used only if the value of the Type field is Resource or AWS::Resource. Environment
    specifies the location where this objec"""

    operation_name: Optional[str] = Field(default=UNSET, alias="OperationName")
    """If this service level objective is specific to a single operation, this field displays the name of that
    operation."""

    dependency_config: Optional[DependencyConfig] = Field(default=UNSET, alias="DependencyConfig")
    created_time: Optional[str] = Field(default=UNSET, alias="CreatedTime")
    """The date and time that this service level objective was created. It is expressed as the number of milliseconds
    since Jan 1, 1970 00:00:00 UTC."""

    evaluation_type: Optional[EvaluationTypeServiceLevelObjectiveSummaryOrStr] = Field(
        default=UNSET, alias="EvaluationType"
    )
    """Displays whether this is a period-based SLO or a request-based SLO."""

    metric_source_type: Optional[MetricSourceTypeOrStr] = Field(default=UNSET, alias="MetricSourceType")
    """Displays the SLI metric source type for this SLO. Supported types are: Service operation Service dependency
    Service CloudWatch metric AppMonitor Canary"""

    metric_source: Optional[MetricSource] = Field(default=UNSET, alias="MetricSource")
    composite_sli_config: Optional[CompositeSliConfig] = Field(default=UNSET, alias="CompositeSliConfig")


class ServiceLevelObjectiveSummaryDict(TypedDict):
    arn: str
    name: str
    key_attributes: NotRequired[dict[str, str]]
    operation_name: NotRequired[str]
    dependency_config: NotRequired[DependencyConfigDict]
    created_time: NotRequired[str]
    evaluation_type: NotRequired[EvaluationTypeServiceLevelObjectiveSummaryOrStr]
    metric_source_type: NotRequired[MetricSourceTypeOrStr]
    metric_source: NotRequired[MetricSourceDict]
    composite_sli_config: NotRequired[CompositeSliConfigDict]
