from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .audit_target_entity import AuditTargetEntity, AuditTargetEntityDict


class AuditTarget(SdkBaseModel):
    type_: str = Field(alias="Type")
    """The type of entity being audited, such as service, SLO, service_operation, or canary."""

    data: AuditTargetEntity = Field(alias="Data")
    """Exactly one member is set."""


class AuditTargetDict(TypedDict):
    type_: str
    data: AuditTargetEntityDict
