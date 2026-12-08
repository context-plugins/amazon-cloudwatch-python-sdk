from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .canary_last_run import CanaryLastRun, CanaryLastRunDict


class DescribeCanariesLastRunResponse(SdkBaseModel):
    canaries_last_run: Optional[list[CanaryLastRun]] = Field(default=UNSET, alias="CanariesLastRun")
    """An array that contains the information from the most recent run of each canary."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates that there is more data available. You can use this token in a subsequent
    DescribeCanariesLastRun operation to retrieve the next set of results."""


class DescribeCanariesLastRunResponseDict(TypedDict):
    canaries_last_run: NotRequired[list[CanaryLastRunDict]]
    next_token: NotRequired[str]
