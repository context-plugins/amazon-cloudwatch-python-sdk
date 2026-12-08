from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Range(SdkBaseModel):
    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The start time of the range to exclude. The format is yyyy-MM-dd'T'HH:mm:ss. For example, 2019-07-01T23:59:59."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The end time of the range to exclude. The format is yyyy-MM-dd'T'HH:mm:ss. For example, 2019-07-01T23:59:59."""


class RangeDict(TypedDict):
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
