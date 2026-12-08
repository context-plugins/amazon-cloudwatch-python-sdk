from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LabelOptions(SdkBaseModel):
    timezone: Optional[str] = Field(default=UNSET, alias="Timezone")
    """The time zone to use for metric data return in this operation. The format is + or - followed by four digits. The
    first two digits indicate the number of hours ahead or behind of UTC, and the final two digits are the number of
    minutes. For example, +0130 indicates a time zone that is 1 hour and 30 minutes ahead of UTC. The default is
    +0000."""


class LabelOptionsDict(TypedDict):
    timezone: NotRequired[str]
