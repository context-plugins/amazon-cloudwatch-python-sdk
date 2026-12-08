from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .canary_run import CanaryRun, CanaryRunDict


class GetCanaryRunsResponse(SdkBaseModel):
    canary_runs: Optional[list[CanaryRun]] = Field(default=UNSET, alias="CanaryRuns")
    """An array of structures. Each structure contains the details of one of the retrieved canary runs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates that there is more data available. You can use this token in a subsequent GetCanaryRuns
    operation to retrieve the next set of results."""


class GetCanaryRunsResponseDict(TypedDict):
    canary_runs: NotRequired[list[CanaryRunDict]]
    next_token: NotRequired[str]
