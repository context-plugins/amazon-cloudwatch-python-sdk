from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WallClockWindow(SdkBaseModel):
    timezone: Optional[str] = Field(default=UNSET, alias="Timezone")
    """The time zone to use when the alarm aligns the evaluation window to clock boundaries. You can specify an IANA
    time zone name (for example, America/New_York), a fixed UTC offset (for example, +05:30), or an offset-prefixed
    identifier (for example, UTC+05:30). The offset must be aligned to a multiple of 5 minutes. If you don't specify a
    time zone, CloudWatch uses UTC. The time zone affects window alignment for all periods, including periods of one
    hour or shorter."""


class WallClockWindowDict(TypedDict):
    timezone: NotRequired[str]
