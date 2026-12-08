from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .canary_entity import CanaryEntity, CanaryEntityDict
from .service_entity import ServiceEntity, ServiceEntityDict
from .service_level_objective_entity import ServiceLevelObjectiveEntity, ServiceLevelObjectiveEntityDict
from .service_operation_entity import ServiceOperationEntity, ServiceOperationEntityDict


class AuditTargetEntity(SdkBaseModel):
    """Exactly one member is set."""

    service: Optional[ServiceEntity] = Field(default=UNSET, alias="Service")
    slo: Optional[ServiceLevelObjectiveEntity] = Field(default=UNSET, alias="Slo")
    service_operation: Optional[ServiceOperationEntity] = Field(default=UNSET, alias="ServiceOperation")
    canary: Optional[CanaryEntity] = Field(default=UNSET, alias="Canary")


class AuditTargetEntityDict(TypedDict):
    service: NotRequired[ServiceEntityDict]
    slo: NotRequired[ServiceLevelObjectiveEntityDict]
    service_operation: NotRequired[ServiceOperationEntityDict]
    canary: NotRequired[CanaryEntityDict]
