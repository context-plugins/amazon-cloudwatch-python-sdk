from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLogAnomalyDetectorsRequest(SdkBaseModel):
    filter_log_group_arn: Optional[str] = Field(default=UNSET, alias="filterLogGroupArn")
    """Use this to optionally filter the results to only include anomaly detectors that are associated with the
    specified log group."""

    limit: Optional[int] = UNSET
    """The maximum number of items to return. If you don't specify a value, the default maximum value of 50 items is
    used."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListLogAnomalyDetectorsRequestDict(TypedDict):
    filter_log_group_arn: NotRequired[str]
    limit: NotRequired[int]
    next_token: NotRequired[str]
