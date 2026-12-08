from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_variant_cuirjm import StateVariantCuirjmOrStr


class CreateScheduledQueryResponse(SdkBaseModel):
    scheduled_query_arn: Optional[str] = Field(default=UNSET, alias="scheduledQueryArn")
    """The ARN of the created scheduled query."""

    state: Optional[StateVariantCuirjmOrStr] = UNSET
    """The current state of the scheduled query."""


class CreateScheduledQueryResponseDict(TypedDict):
    scheduled_query_arn: NotRequired[str]
    state: NotRequired[StateVariantCuirjmOrStr]
