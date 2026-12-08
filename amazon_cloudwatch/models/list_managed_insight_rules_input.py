from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListManagedInsightRulesInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The ARN of an Amazon Web Services resource that has managed Contributor Insights rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value to get the next set of rules if the value was returned by the previous operation."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in one operation. If you omit this parameter, the default number is used.
    The default number is 100."""


class ListManagedInsightRulesInputDict(TypedDict):
    resource_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
