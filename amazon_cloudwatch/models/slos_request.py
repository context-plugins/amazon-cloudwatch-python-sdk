from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dependency_config import DependencyConfig, DependencyConfigDict
from .enums.metric_source_type_slos_request import MetricSourceTypeSlosRequestOrStr
from .metric_source import MetricSource, MetricSourceDict


class SlosRequest(SdkBaseModel):
    key_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="KeyAttributes")
    """You can use this optional field to specify which services you want to retrieve SLO information for. This is a
    string-to-string map. It can include the following fields. Type designates the type of object this is. ResourceType
    specifies the type of the resource. This field is used only when the value of the Type field is Resource or
    AWS::Resource. Name specifies the name of the object. This is used only if the value of the Type field is Service,
    RemoteService, or AWS::Service. Identifier identifies the resource objects of this resource. This is used only if
    the value of the Type field is Resour"""

    dependency_config: Optional[DependencyConfig] = Field(default=UNSET, alias="DependencyConfig")
    metric_source_types: Optional[list[MetricSourceTypeSlosRequestOrStr]] = Field(
        default=UNSET, alias="MetricSourceTypes"
    )
    """Use this optional field to only include SLOs with the specified metric source types in the output. Supported
    types are: Service operation Service dependency Service CloudWatch metric AppMonitor Canary"""

    metric_source: Optional[MetricSource] = Field(default=UNSET, alias="MetricSource")


class SlosRequestDict(TypedDict):
    key_attributes: NotRequired[dict[str, str]]
    dependency_config: NotRequired[DependencyConfigDict]
    metric_source_types: NotRequired[list[MetricSourceTypeSlosRequestOrStr]]
    metric_source: NotRequired[MetricSourceDict]
