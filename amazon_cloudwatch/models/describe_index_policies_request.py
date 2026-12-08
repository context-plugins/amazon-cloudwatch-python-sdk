from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeIndexPoliciesRequest(SdkBaseModel):
    log_group_identifiers: list[str] = Field(alias="logGroupIdentifiers")
    """An array containing the name or ARN of the log group that you want to retrieve field index policies for."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeIndexPoliciesRequestDict(TypedDict):
    log_group_identifiers: list[str]
    next_token: NotRequired[str]
