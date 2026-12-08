from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AlarmContributor(SdkBaseModel):
    contributor_id: str = Field(alias="ContributorId")
    """The unique identifier for this alarm contributor."""

    contributor_attributes: dict[str, str] = Field(alias="ContributorAttributes")
    """A map of attributes that describe the contributor, such as metric dimensions and other identifying
    characteristics."""

    state_reason: str = Field(alias="StateReason")
    """An explanation for the contributor's current state, providing context about why it is in its current
    condition."""

    state_transitioned_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateTransitionedTimestamp")
    """The timestamp when the contributor last transitioned to its current state."""


class AlarmContributorDict(TypedDict):
    contributor_id: str
    contributor_attributes: dict[str, str]
    state_reason: str
    state_transitioned_timestamp: NotRequired[RFC3339DateTime]
