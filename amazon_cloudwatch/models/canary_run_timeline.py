from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CanaryRunTimeline(SdkBaseModel):
    started: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Started")
    """The start time of the run."""

    completed: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Completed")
    """The end time of the run."""

    metric_timestamp_for_run_and_retries: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="MetricTimestampForRunAndRetries"
    )
    """The time at which the metrics will be generated for this run or retries."""


class CanaryRunTimelineDict(TypedDict):
    started: NotRequired[RFC3339DateTime]
    completed: NotRequired[RFC3339DateTime]
    metric_timestamp_for_run_and_retries: NotRequired[RFC3339DateTime]
