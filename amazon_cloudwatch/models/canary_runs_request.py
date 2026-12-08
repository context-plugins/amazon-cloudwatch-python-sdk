from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.run_type import RunTypeOrStr


class CanaryRunsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates that there is more data available. You can use this token in a subsequent GetCanaryRuns
    operation to retrieve the next set of results. When auto retry is enabled for the canary, the first subsequent retry
    is suffixed with *1 indicating its the first retry and the next subsequent try is suffixed with *2."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specify this parameter to limit how many runs are returned each time you use the GetCanaryRuns operation. If you
    omit this parameter, the default of 100 is used."""

    dry_run_id: Optional[str] = Field(default=UNSET, alias="DryRunId")
    """The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve information
    about the dry run."""

    run_type: Optional[RunTypeOrStr] = Field(default=UNSET, alias="RunType")
    """When you provide RunType=CANARY_RUN and dryRunId, you will get an exception When a value is not provided for
    RunType, the default value is CANARY_RUN When CANARY_RUN is provided, all canary runs excluding dry runs are
    returned When DRY_RUN is provided, all dry runs excluding canary runs are returned"""


class CanaryRunsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run_id: NotRequired[str]
    run_type: NotRequired[RunTypeOrStr]
