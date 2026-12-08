from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .service_level_objective import ServiceLevelObjective, ServiceLevelObjectiveDict


class UpdateServiceLevelObjectiveOutput(SdkBaseModel):
    slo: ServiceLevelObjective = Field(alias="Slo")


class UpdateServiceLevelObjectiveOutputDict(TypedDict):
    slo: ServiceLevelObjectiveDict
