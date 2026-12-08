from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeAlarmContributorsInput(SdkBaseModel):
    alarm_name: str = Field(alias="AlarmName")
    """The name of the alarm for which to retrieve contributor information."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call to indicate that there is more data available."""


class DescribeAlarmContributorsInputDict(TypedDict):
    alarm_name: str
    next_token: NotRequired[str]
