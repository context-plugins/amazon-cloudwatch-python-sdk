from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricFilterMatchRecord(SdkBaseModel):
    event_number: Optional[int] = Field(default=UNSET, alias="eventNumber")
    """The event number."""

    event_message: Optional[str] = Field(default=UNSET, alias="eventMessage")
    """The raw event data."""

    extracted_values: Optional[dict[str, str]] = Field(default=UNSET, alias="extractedValues")
    """The values extracted from the event data by the filter."""


class MetricFilterMatchRecordDict(TypedDict):
    event_number: NotRequired[int]
    event_message: NotRequired[str]
    extracted_values: NotRequired[dict[str, str]]
