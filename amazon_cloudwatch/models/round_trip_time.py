from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoundTripTime(SdkBaseModel):
    p50: Optional[float] = Field(default=UNSET, alias="P50")
    """RTT at the 50th percentile (p50)."""

    p90: Optional[float] = Field(default=UNSET, alias="P90")
    """RTT at the 90th percentile (p90)."""

    p95: Optional[float] = Field(default=UNSET, alias="P95")
    """RTT at the 95th percentile (p95)."""


class RoundTripTimeDict(TypedDict):
    p50: NotRequired[float]
    p90: NotRequired[float]
    p95: NotRequired[float]
