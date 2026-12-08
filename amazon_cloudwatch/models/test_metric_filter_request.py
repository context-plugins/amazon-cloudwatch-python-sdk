from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TestMetricFilterRequest(SdkBaseModel):
    filter_pattern: str = Field(alias="filterPattern")
    log_event_messages: list[str] = Field(alias="logEventMessages")
    """The log event messages to test."""


class TestMetricFilterRequestDict(TypedDict):
    filter_pattern: str
    log_event_messages: list[str]
