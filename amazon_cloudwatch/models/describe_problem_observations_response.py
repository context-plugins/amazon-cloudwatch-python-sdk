from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .related_observations import RelatedObservations, RelatedObservationsDict


class DescribeProblemObservationsResponse(SdkBaseModel):
    related_observations: Optional[RelatedObservations] = Field(default=UNSET, alias="RelatedObservations")


class DescribeProblemObservationsResponseDict(TypedDict):
    related_observations: NotRequired[RelatedObservationsDict]
