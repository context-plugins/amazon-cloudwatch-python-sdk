from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .observation import Observation, ObservationDict


class DescribeObservationResponse(SdkBaseModel):
    observation: Optional[Observation] = Field(default=UNSET, alias="Observation")


class DescribeObservationResponseDict(TypedDict):
    observation: NotRequired[ObservationDict]
