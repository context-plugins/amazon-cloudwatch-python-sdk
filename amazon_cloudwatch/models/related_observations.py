from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .observation import Observation, ObservationDict


class RelatedObservations(SdkBaseModel):
    observation_list: Optional[list[Observation]] = Field(default=UNSET, alias="ObservationList")
    """The list of observations related to the problem."""


class RelatedObservationsDict(TypedDict):
    observation_list: NotRequired[list[ObservationDict]]
