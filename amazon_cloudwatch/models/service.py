from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_reference import MetricReference, MetricReferenceDict
from .service_group import ServiceGroup, ServiceGroupDict


class Service(SdkBaseModel):
    key_attributes: dict[str, str] = Field(alias="KeyAttributes")
    """This is a string-to-string map. It can include the following fields. Type designates the type of object this is.
    ResourceType specifies the type of the resource. This field is used only when the value of the Type field is
    Resource or AWS::Resource. Name specifies the name of the object. This is used only if the value of the Type field
    is Service, RemoteService, or AWS::Service. Identifier identifies the resource objects of this resource. This is
    used only if the value of the Type field is Resource or AWS::Resource. Environment specifies the location where this
    object is hosted, or what it belo"""

    attribute_maps: Optional[list[str]] = Field(default=UNSET, alias="AttributeMaps")
    """This structure contains one or more string-to-string maps that help identify this service. It can include
    platform attributes, application attributes, and telemetry attributes. Platform attributes contain information the
    service's platform. PlatformType defines the hosted-in platform. EKS.Cluster is the name of the Amazon EKS cluster.
    K8s.Cluster is the name of the self-hosted Kubernetes cluster. K8s.Namespace is the name of the Kubernetes namespace
    in either Amazon EKS or Kubernetes clusters. K8s.Workload is the name of the Kubernetes workload in either Amazon
    EKS or Kubernetes clusters. K8s."""

    service_groups: Optional[list[ServiceGroup]] = Field(default=UNSET, alias="ServiceGroups")
    """An array of service groups that this service belongs to, based on the configured grouping attributes."""

    metric_references: list[MetricReference] = Field(alias="MetricReferences")
    """An array of structures that each contain information about one metric associated with this service."""

    log_group_references: Optional[list[str]] = Field(default=UNSET, alias="LogGroupReferences")
    """An array of string-to-string maps that each contain information about one log group associated with this service.
    Each string-to-string map includes the following fields: "Type": "AWS::Resource" "ResourceType":
    "AWS::Logs::LogGroup" "Identifier": "name-of-log-group"
    """


class ServiceDict(TypedDict):
    key_attributes: dict[str, str]
    attribute_maps: NotRequired[list[str]]
    service_groups: NotRequired[list[ServiceGroupDict]]
    metric_references: list[MetricReferenceDict]
    log_group_references: NotRequired[list[str]]
