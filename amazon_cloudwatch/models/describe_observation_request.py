from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeObservationRequest(SdkBaseModel):
    observation_id: str = Field(alias="ObservationId")
    """The ID of the observation."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the resource group owner."""


class DescribeObservationRequestDict(TypedDict):
    observation_id: str
    account_id: NotRequired[str]
