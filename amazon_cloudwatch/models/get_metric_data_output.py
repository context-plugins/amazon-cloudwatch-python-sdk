from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_data import MessageData, MessageDataDict
from .metric_data_result import MetricDataResult, MetricDataResultDict


class GetMetricDataOutput(SdkBaseModel):
    metric_data_results: Optional[list[MetricDataResult]] = Field(default=UNSET, alias="MetricDataResults")
    """The metrics that are returned, including the metric name, namespace, and dimensions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that marks the next batch of returned results."""

    messages: Optional[list[MessageData]] = Field(default=UNSET, alias="Messages")
    """Contains a message about this GetMetricData operation, if the operation results in such a message. An example of
    a message that might be returned is Maximum number of allowed metrics exceeded. If there is a message, as much of
    the operation as possible is still executed. A message appears here only if it is related to the global
    GetMetricData operation. Any message about a specific metric returned by the operation appears in the
    MetricDataResult object returned for that metric."""


class GetMetricDataOutputDict(TypedDict):
    metric_data_results: NotRequired[list[MetricDataResultDict]]
    next_token: NotRequired[str]
    messages: NotRequired[list[MessageDataDict]]
