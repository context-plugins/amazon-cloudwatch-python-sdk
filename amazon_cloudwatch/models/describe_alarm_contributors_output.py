from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm_contributor import AlarmContributor, AlarmContributorDict


class DescribeAlarmContributorsOutput(SdkBaseModel):
    alarm_contributors: list[AlarmContributor] = Field(alias="AlarmContributors")
    """A list of alarm contributors that provide details about the individual time series contributing to the alarm's
    state."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token that marks the start of the next batch of returned results."""


class DescribeAlarmContributorsOutputDict(TypedDict):
    alarm_contributors: list[AlarmContributorDict]
    next_token: NotRequired[str]
