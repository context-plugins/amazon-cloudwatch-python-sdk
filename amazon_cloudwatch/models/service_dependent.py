from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_reference import MetricReference, MetricReferenceDict


class ServiceDependent(SdkBaseModel):
    operation_name: Optional[str] = Field(default=UNSET, alias="OperationName")
    """If the invoked entity is an operation on an entity, the name of that dependent operation is displayed here."""

    dependent_key_attributes: dict[str, str] = Field(alias="DependentKeyAttributes")
    """This is a string-to-string map. It can include the following fields. Type designates the type of object this is.
    ResourceType specifies the type of the resource. This field is used only when the value of the Type field is
    Resource or AWS::Resource. Name specifies the name of the object. This is used only if the value of the Type field
    is Service, RemoteService, or AWS::Service. Identifier identifies the resource objects of this resource. This is
    used only if the value of the Type field is Resource or AWS::Resource. Environment specifies the location where this
    object is hosted, or what it belo"""

    dependent_operation_name: Optional[str] = Field(default=UNSET, alias="DependentOperationName")
    """If the dependent invoker was a service that invoked it from an operation, the name of that dependent operation is
    displayed here."""

    metric_references: list[MetricReference] = Field(alias="MetricReferences")
    """An array of structures that each contain information about one metric associated with this service dependent that
    was discovered by Application Signals."""


class ServiceDependentDict(TypedDict):
    operation_name: NotRequired[str]
    dependent_key_attributes: dict[str, str]
    dependent_operation_name: NotRequired[str]
    metric_references: list[MetricReferenceDict]
