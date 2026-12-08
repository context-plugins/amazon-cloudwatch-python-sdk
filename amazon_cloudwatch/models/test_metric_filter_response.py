from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_filter_match_record import MetricFilterMatchRecord, MetricFilterMatchRecordDict


class TestMetricFilterResponse(SdkBaseModel):
    matches: Optional[list[MetricFilterMatchRecord]] = UNSET
    """The matched events."""


class TestMetricFilterResponseDict(TypedDict):
    matches: NotRequired[list[MetricFilterMatchRecordDict]]
