from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeInsightRulesInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value, if it was returned by the previous operation, to get the next set of rules."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in one operation. If you omit this parameter, the default of 500 is
    used."""


class DescribeInsightRulesInputDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
