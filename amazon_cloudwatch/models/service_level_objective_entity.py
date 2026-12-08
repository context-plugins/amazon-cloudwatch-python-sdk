from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceLevelObjectiveEntity(SdkBaseModel):
    slo_name: Optional[str] = Field(default=UNSET, alias="SloName")
    """The name of the service level objective."""

    slo_arn: Optional[str] = Field(default=UNSET, alias="SloArn")
    """The ARN of the service level objective. The SLO must be provided with ARN for cross-account access."""


class ServiceLevelObjectiveEntityDict(TypedDict):
    slo_name: NotRequired[str]
    slo_arn: NotRequired[str]
