from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeRange(SdkBaseModel):
    after: int = Field(alias="After")
    """The beginning of the time range to retrieve performance events from."""

    before: Optional[int] = Field(default=UNSET, alias="Before")
    """The end of the time range to retrieve performance events from. If you omit this, the time range extends to the
    time that this operation is performed."""


class TimeRangeDict(TypedDict):
    after: int
    before: NotRequired[int]
