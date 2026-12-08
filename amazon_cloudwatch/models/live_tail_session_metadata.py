from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LiveTailSessionMetadata(SdkBaseModel):
    sampled: Optional[bool] = UNSET
    """If this is true, then more than 500 log events matched the request for this update, and the sessionResults
    includes a sample of 500 of those events. If this is false, then 500 or fewer log events matched the request for
    this update, so no sampling was necessary. In this case, the sessionResults array includes all log events that
    matched your request during this time."""


class LiveTailSessionMetadataDict(TypedDict):
    sampled: NotRequired[bool]
