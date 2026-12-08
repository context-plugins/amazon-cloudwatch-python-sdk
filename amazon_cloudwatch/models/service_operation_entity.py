from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_entity import ServiceEntity, ServiceEntityDict


class ServiceOperationEntity(SdkBaseModel):
    service: Optional[ServiceEntity] = Field(default=UNSET, alias="Service")
    operation: Optional[str] = Field(default=UNSET, alias="Operation")
    """The name of the operation."""

    metric_type: Optional[str] = Field(default=UNSET, alias="MetricType")
    """The type of metric associated with this service operation."""


class ServiceOperationEntityDict(TypedDict):
    service: NotRequired[ServiceEntityDict]
    operation: NotRequired[str]
    metric_type: NotRequired[str]
