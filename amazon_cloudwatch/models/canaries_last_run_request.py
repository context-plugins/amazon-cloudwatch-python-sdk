from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.browser_type_canaries_last_run_request import BrowserTypeCanariesLastRunRequestOrStr


class CanariesLastRunRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates that there is more data available. You can use this token in a subsequent
    DescribeCanariesLastRun operation to retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specify this parameter to limit how many runs are returned each time you use the DescribeLastRun operation. If
    you omit this parameter, the default of 100 is used."""

    names: Optional[list[str]] = Field(default=UNSET, alias="Names")
    """Use this parameter to return only canaries that match the names that you specify here. You can specify as many as
    five canary names. If you specify this parameter, the operation is successful only if you have authorization to view
    all the canaries that you specify in your request. If you do not have permission to view any of the canaries, the
    request fails with a 403 response. You are required to use the Names parameter if you are logged on to a user or
    role that has an IAM policy that restricts which canaries that you are allowed to view. For more information, see
    Limiting a user to viewing s"""

    browser_type: Optional[BrowserTypeCanariesLastRunRequestOrStr] = Field(default=UNSET, alias="BrowserType")
    """The type of browser to use for the canary run."""


class CanariesLastRunRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    names: NotRequired[list[str]]
    browser_type: NotRequired[BrowserTypeCanariesLastRunRequestOrStr]
